// One tile's drawing surface: text and curves on the 2D canvas, in the
// tile's own css pixels. Text sits on an 8×16 cell, IBM Plex Mono's at
// 13⅓ px, so a terminal block is half a cell and a braille dot a quarter.
import { css, lighten, darken, contrast } from "./theme.js";
import { stage } from "./gl.js";

export const CW = 8, CH = 16;
export const FONT = '13.333px "IBM Plex Mono", ui-monospace, Menlo, Consolas, monospace';

export class Pane {
  constructor(ctx) { this.c = ctx; }
  open(rect, full, px, inks, hover) {
    Object.assign(this, { r: rect, x: rect.x, y: rect.y, w: rect.w, h: rect.h, full, px, I: inks, hover,
      coarse: px >= 4, fine: px < 1.5, taken: [], cols: Math.floor(rect.w / CW), rows: Math.floor(rect.h / CH) });
    const c = this.c;
    c.save(); c.beginPath(); c.rect(rect.x, rect.y, rect.w, rect.h); c.clip(); c.clearRect(rect.x, rect.y, rect.w, rect.h);
    c.translate(rect.x, rect.y);
    c.font = FONT; c.textBaseline = "alphabetic";
    return this;
  }
  close() { this.c.restore(); }
  /** Text with its cell's top left at x, y; right or centre moves the anchor. */
  text(s, x, y, ink, { right, centre, bold, alpha = 1, halo } = {}) {
    const c = this.c, w = this.width(s);
    if (right) x -= w; else if (centre) x -= w / 2;
    x = Math.round(x); y = Math.round(y);
    c.font = bold ? `600 ${FONT}` : FONT;
    c.globalAlpha = alpha;
    if (halo) { c.strokeStyle = css(halo, 0.72); c.lineWidth = 3.5; c.lineJoin = "round"; c.strokeText(s, x, y + 12); }
    c.fillStyle = css(ink);
    c.fillText(s, x, y + 12);
    c.globalAlpha = 1;
    return w;
  }
  /** Parts in a row: [text, ink, bold]. Returns the width. */
  parts(list, x, y, opts = {}) {
    const total = list.reduce((a, [s]) => a + this.width(s), 0);
    if (opts.right) x -= total; else if (opts.centre) x -= total / 2;
    for (const [s, ink, bold] of list) x += this.text(s, x, y, ink, { ...opts, right: false, centre: false, bold });
    return total;
  }
  width(s) { let n = 0; for (const ch of s) n += /[\u1100-\u115f\u2e80-\ua4cf\uac00-\ud7a3\uf900-\ufaff\uff00-\uff60]/.test(ch) ? 2 : /[\u0300-\u036f]/.test(ch) ? 0 : 1; return n * CW; }
  /** An ink that reads over a colour of the picture: view.corner_label_ink. */
  over(cell, strong) {
    const l = 0.3 * cell[0] + 0.59 * cell[1] + 0.11 * cell[2];
    let ink = l < 130 ? lighten(cell, strong ? 0.75 : 0.5) : darken(cell, strong ? 0.75 : 0.6);
    if (contrast(ink, cell) < (strong ? 4.5 : 3)) ink = l < 130 ? lighten(cell, 0.85) : darken(cell, 0.8);
    return ink;
  }
  box(x, y, w, h, ink, alpha = 1) { this.c.fillStyle = css(ink, alpha); this.c.fillRect(x, y, w, h); }
  /** Claim room for a label; false when something is already there. */
  claim(x, y, w, h = CH, pad = 4) {
    if (x < 0 || y < 0 || x + w > this.w || y + h > this.h) return false;
    for (const t of this.taken) if (x < t[2] + pad && x + w + pad > t[0] && y < t[3] && y + h > t[1]) return false;
    this.taken.push([x, y, x + w, y + h]);
    return true;
  }
  hold(x, y, w, h) { this.taken.push([x, y, x + w, y + h]); }
  /** A curve through fn(x), x0 to x1. Dots on the coarse grid, a line on the fine. */
  curve(fn, x0, x1, inkAt, { width = 1.75, alpha = 1, step } = {}) {
    const c = this.c;
    if (!this.fine) {
      const d = this.px / 2, s = Math.max(1, d * 0.55), off = (d - s) / 2;
      let last = null;
      for (let i = Math.ceil(x0 / d); i * d < x1; i++) {
        const y = fn((i + 0.5) * d);
        if (y === null) { last = null; continue; }
        const j = Math.floor(y / d);
        c.fillStyle = css(typeof inkAt === "function" ? inkAt((i + 0.5) * d) : inkAt, alpha);
        const from = last === null || Math.abs(j - last) < 2 ? j : j > last ? last + 1 : last - 1;
        for (let k = Math.min(from, j); k <= Math.max(from, j); k++) c.fillRect(i * d + off, k * d + off, s, s);
        last = j;
      }
      return;
    }
    c.lineWidth = width; c.lineJoin = c.lineCap = "round";
    step ??= Math.max(1, (x1 - x0) / 400);
    if (typeof inkAt === "function") {
      const g = c.createLinearGradient(x0, 0, x1, 0), n = 48;
      for (let i = 0; i <= n; i++) g.addColorStop(i / n, css(inkAt(x0 + (x1 - x0) * i / n), alpha));
      c.strokeStyle = g;
    } else c.strokeStyle = css(inkAt, alpha);
    c.beginPath();
    let pen = false;
    for (let x = x0; x <= x1 + 0.01; x += step) {
      const y = fn(x);
      if (y === null) { pen = false; continue; }
      pen ? c.lineTo(x, y) : c.moveTo(x, y);
      pen = true;
    }
    c.stroke();
  }
  /** A hairline down the tile; broken where a curve passes, as the terminal breaks it. */
  rule(x, y0, y1, ink, alpha = 1, gap = null) {
    const put = (a, b) => { if (b > a) this.box(Math.round(x), a, 1, b - a, ink, alpha); };
    if (gap === null) put(y0, y1); else { put(y0, Math.min(y1, gap - 10)); put(Math.max(y0, gap + 10), y1); }
  }
  /** The pointer's chip: lines of [text, dim?] in a shaded box beside x, y. */
  chip(lines, x, y) {
    const w = Math.max(...lines.map(([s]) => this.width(s))) + 16, h = lines.length * CH + 8;
    x = x + 14 + w > this.w ? Math.max(2, x - 14 - w) : x + 14;
    y = Math.max(2, Math.min(this.h - h - 2, y - h / 2));
    this.box(x - 5, y + 6, w, h, [0, 0, 0], 0.28);
    this.box(x, y, w, h, this.I.chip);
    lines.forEach(([s, dim], i) => this.text(s, x + 8, y + 4 + i * CH, dim ? this.I.chipDim : this.I.chipText));
  }
  get box4() { return [this.w, this.h, 0, 0]; }
  get dpr() { return stage.dpr; }
}
