// The Moon as you see it: moon/view.py and moon/disc.py, over the real
// stars, with the libration and the size the terminal leaves out.
import { stage, c3 } from "../gl.js";
import { moon as disc } from "../shaders.js";
import { picture } from "../data.js";
import * as A from "../astro.js";
import * as T from "../time.js";
import { basis } from "./planet.js";
import { scene, lensFor, drawStars, compass } from "./sky.js";

const R = Math.PI / 180, D = 180 / Math.PI, { clamp, matMul, matT, matVec } = A;
const I3 = [1, 0, 0, 0, 1, 0, 0, 0, 1];
const spin = (a) => { const c = Math.cos(a * R), s = Math.sin(a * R); return [c, -s, 0, s, c, 0, 0, 0, 1]; };
function rotation([x, y, z], a) {
  const c = Math.cos(a), s = Math.sin(a), t = 1 - c;
  return [t * x * x + c, t * x * y - s * z, t * x * z + s * y, t * x * y + s * z, t * y * y + c, t * y * z - s * x, t * x * z - s * y, t * y * z + s * x, t * z * z + c];
}
function axisAngle(m) {
  const a = Math.acos(clamp((m[0] + m[4] + m[8] - 1) / 2, -1, 1)), s = Math.sin(a);
  if (s > 1e-6) return [[(m[7] - m[5]) / (2 * s), (m[2] - m[6]) / (2 * s), (m[3] - m[1]) / (2 * s)], a];
  return [[0, 1, 0], a];
}
/** What the shader needs to light the Moon for an observer. `up` is the
 *  screen's bearing of straight up; `turn` a rotation the hand has put on it. */
export function moonUniforms(t, place, I, up = 0, turn = I3) {
  const lib = A.moonLibration(t), par = place ? A.moonParallactic(t, place.lat, place.lng) : 0, lit = A.moonLit(t);
  const limb = (up + par - A.moonLimb(t)) * R, axis = up + par - lib.axis, z = 2 * lit - 1, r = Math.sqrt(Math.max(0, 1 - z * z));
  return { uFace: picture("moon.webp", { mip: true, repeat: true, grey: true, first: [178, 178, 178, 255] }), uGround: picture("moon-relief.webp", { mip: true, repeat: true, grey: true, first: [128, 128, 128, 255] }),
    uMoonMap: matMul(matMul(basis(lib.lat, lib.lng), spin(axis)), matT(turn)), uMoonSun: matVec(turn, [r * Math.sin(limb), r * Math.cos(limb), z]), uMoonEarth: matVec(turn, [0, 0, 1]),
    uMoonLit: c3(I.moonLit), uMoonNight: c3(I.moonNight), uContrast: 1, uShine: 0.2 * (1 - lit), uMoonDusk: 0, uMoonRough: 1 };
}

export class Moon {
  id = "moon"; title = "Moon"; month = false; quiet = false; turn = I3; base = null; settle = null;
  keys = [["v", "month"], ["t", "text"]];
  tick(s, dt) {
    if (!this.settle) return false;
    const f = this.settle; f.k = Math.min(1, f.k + dt / 760);
    const k = f.k - 1, e = 1 + 2.2 * k ** 3 + 1.2 * k ** 2; // ease_out_back
    this.turn = f.k >= 1 ? I3 : rotation(f.axis, f.angle * (1 - e));
    if (f.k >= 1) this.settle = null;
    return true;
  }
  drag(g, s, e) {
    if (this.month && g.full) return;
    if (e.phase === "start") { this.base = this.turn; this.settle = null; this.gone = [0, 0]; }
    this.gone[0] += e.dx; this.gone[1] += e.dy;
    const [x, y] = this.gone, d = Math.hypot(x, y);
    this.turn = d ? matMul(rotation([y / d, x / d, 0], d / (this.r || 100)), this.base) : this.base;
    if (e.phase === "end") { const [axis, angle] = axisAngle(this.turn); if (angle > 1e-3) this.settle = { axis, angle, k: 0 }; }
  }
  facts(s) {
    const key = Math.floor(s.t / 6e4) + s.place.name;
    if (this.kept?.key === key) return this.kept;
    const { lat, lng, tz } = s.place, t = s.t, last = A.nextPhase(t, 0, true), nw = A.nextPhase(t, 0), full = A.nextPhase(t, 0.5), before = A.nextPhase(full - A.DAY, 0.5, true);
    const l = T.local(tz, full), b = T.local(tz, before), ev = A.moonEvents(t, t + 50 * T.HOUR, lat, lng);
    return (this.kept = { key, age: (t - last) / A.DAY, long: (nw - last) / A.DAY, nw, full, name: A.fullMoonName(full, l.m + 1, b.m === l.m, lat < 0),
      rise: ev.find((e) => e.rise)?.t ?? null, set: ev.find((e) => !e.rise)?.t ?? null, now: A.moonAltAz(t, lat, lng), lit: A.moonLit(t), phase: A.phaseName(t), km: A.moonEcliptic(t)[3] * 6378.14, season: A.nextSeason(t) });
  }
  draw(g, s) {
    if (this.month && g.full) return this.grid(g, s);
    const { I } = g, d = g.dpr, S = scene(s.t, s.place.lat, s.place.lng), f = this.facts(s);
    const tall = g.full && !this.quiet && g.w < 620, cy = g.h / 2 - (tall ? 8 : 0), cx = g.w / 2;
    // the disc grows and shrinks with the distance, by the seventh it does
    const r = (this.r = Math.min(g.w * 0.42, (g.h - (tall ? 230 : 0)) * (g.full ? 0.4 : 0.38)) * (384400 / f.km));
    const lens = lensFor(g.w, g.h, S.moon.az, clamp(S.moon.alt, -89, 89), 62, cx, cy);
    stage.field(g.r);
    stage.shade(disc, { ...moonUniforms(s.t, s.place, I, 0, this.turn), uC: [cx * d, cy * d], uR: r * d, uBg: c3(I.moonSky), uGlow: c3(I.moonGlow), uHalo: 0.03 + 0.17 * f.lit, uClear: 0 });
    // the real stars about it, up or not, as the terminal has them
    const dots = drawStars(g, S, lens, g.coarse ? 4.9 : 5.6, { key: `moon${g.full}`, all: true, dim: 0.85, clear: (x, y) => Math.hypot(x - cx, y - cy) < r + 3 || (g.full && !this.quiet && (y < (tall ? 96 : 58) || y > g.h - (tall ? 128 : 62)) && (x < 330 || x > g.w - 350)) });
    for (const p of dots) if (p.glyph) g.text(p.glyph[0], ...p.cell, p.glyph[1], { bold: p.glyph[2] });
    if (this.quiet && g.full) return;
    const { tz } = s.place, day = (t) => `${T.time(tz, t)} ${T.day3(tz, t)}`;
    if (!g.full) {
      g.text(f.phase, 8, 6, I.skyText, { bold: true });
      if (g.h > 120) g.text(`${Math.round(f.lit * 100)}% lit`, 8, 22, I.skyMuted);
      const next = f.now.up ? f.set : f.rise;
      if (g.w > 150) g.text(`${f.now.up ? "sets" : "rises"} ${next ? T.time(tz, next) : "—"}`, g.w - 8, g.h - 22, I.skyMuted, { right: true });
      return;
    }
    const top = 8, left = 12, right = g.w - 12;
    g.text(f.phase, left, top, I.skyText, { bold: true });
    g.text(`${Math.round(f.lit * 100)}% illuminated`, left, top + 16, I.skyMuted);
    const bottom = g.h - 24 - (tall ? 64 : 0);
    const rows = [[f.now.up ? [["Up now", I.skyAmber], [` · ${Math.max(0, f.now.alt).toFixed(0)}° · ${compass(f.now.az)}`, I.skyText]] : [["Below the horizon", I.skyMuted]]],
      ...[["Moonrise", f.rise, I.skyAmber, "↑"], ["Moonset", f.set, I.skyPurple, "↓"]].filter((x) => x[1]).sort((a, b) => a[1] - b[1]).map(([n, t, c, a]) => [[[`${n.padEnd(9)}`, I.skyText], [a, c], [`${day(t).padEnd(11)}`, I.skyText], [T.until(s.t, t), I.skyMuted]]])];
    const w = Math.max(...rows.map(([p]) => p.reduce((q, [x]) => q + x.length * 8, 0)));
    rows.forEach(([p], i) => g.parts(p, tall ? left : right - w, top + (tall ? 36 : 0) + i * 16, {}));
    const pad = Math.max(8, f.name.length + 10), low = [[`Day ${f.age.toFixed(1)} of ${f.long.toFixed(1)}`]];
    for (const [n, t] of [[f.name ? `Full ${f.name} Moon` : "Full Moon", f.full], ["New Moon", f.nw]].sort((a, b) => a[1] - b[1])) low.push([`${n.padEnd(pad + 1)} ${T.monthDay(tz, t).padEnd(7)} ${T.until(s.t, t)}`]);
    low.forEach(([x], i) => g.text(x, left, bottom - (2 - i) * 16, I.skyMuted));
    const l = T.local(tz, s.t), leap = T.dayOfYear({ y: l.y, m: 11, d: 31 }), more = [`${Math.round(f.km / 100) * 100} km away`.replace(/(\d)(\d{3}) km/, "$1,$2 km"), `Day ${T.dayOfYear(l)} of ${leap}`, `${A.SEASONS[f.season.i]}  ${T.monthDay(tz, f.season.t)}  ${T.until(s.t, f.season.t)}`];
    more.forEach((x, i) => g.text(x, tall ? left : right, (tall ? bottom + 16 : bottom - 32) + i * 16, I.skyMuted, { right: !tall }));
  }
  grid(g, s) {
    const { I } = g, { tz } = s.place, l = T.local(tz, s.t), first = T.instant(tz, l.y, l.m, 1), lead = T.local(tz, first).dow, days = new Date(Date.UTC(l.y, l.m + 1, 0)).getUTCDate();
    const top = 52, rows = Math.ceil((lead + days) / 7), cw = g.w / 7, ch = (g.h - top - 30) / rows, r = Math.min(cw * 0.36, (ch - 22) * 0.44), d = g.dpr;
    stage.wipe(g.r, I.moonSky);
    g.text(`${T.MONTHS[l.m]} ${l.y}`, 12, 8, I.skyText, { bold: true });
    T.DAYS.forEach((n, i) => g.text(cw > 90 ? n : n.slice(0, 3), (i + 0.5) * cw, 32, I.skyMuted, { centre: true }));
    const marks = {};
    for (const [q, n] of [[0, "New"], [0.25, "First quarter"], [0.5, "Full"], [0.75, "Last quarter"]]) for (let t = A.nextPhase(first, q); t && t < first + days * A.DAY; t = A.nextPhase(t + A.DAY, q)) {
      const k = T.local(tz, t); if (k.m !== l.m) break;
      marks[k.d] = q === 0.5 ? `Full ${A.fullMoonName(t, l.m + 1, T.local(tz, A.nextPhase(t - A.DAY, 0.5, true)).m === l.m, s.place.lat < 0)}`.trim() : n;
    }
    this.cells = [];
    for (let i = 1; i <= days; i++) {
      const k = lead + i - 1, x = (k % 7) * cw, y = top + Math.floor(k / 7) * ch, t = T.instant(tz, l.y, l.m, i, 21), today = i === l.d;
      const over = g.hover && g.hover.x >= x && g.hover.x < x + cw && g.hover.y >= y && g.hover.y < y + ch, cx = x + cw / 2, cy = y + 18 + (ch - 20) / 2;
      if (today || over) g.box(x + 2, y + 1, cw - 4, ch - 3, I.moonGlow, today ? 0.16 : 0.08);
      stage.field({ x: g.x + Math.round(cx - r - 3), y: g.y + Math.round(cy - r - 3), w: Math.ceil(r * 2 + 6), h: Math.ceil(r * 2 + 6) });
      stage.shade(disc, { ...moonUniforms(t, null, I), uC: [(cx - Math.round(cx - r - 3)) * d, (cy - Math.round(cy - r - 3)) * d], uR: r * d, uBg: c3(I.moonSky), uGlow: c3(I.moonGlow), uHalo: 0, uClear: 0 });
      g.text(String(i), x + 8, y + 3, today ? I.skyText : I.skyMuted, { bold: today });
      if (marks[i]) { const m = [`${marks[i]} Moon`, marks[i], marks[i].split(" ")[0]].slice(marks[i].startsWith("Full ") ? 0 : 1).find((q) => g.width(q) + 36 < cw) ?? ""; g.text(m, x + cw - 8, y + 3, marks[i].startsWith("Full") ? I.skyAmber : I.skyPurple, { right: true }); }
      this.cells.push([x, y, cw, ch, t]);
      if (over) this.tip = [t, i];
    }
    g.text("Each night at 9, north up", 12, g.h - 22, I.skyMuted);
    if (g.hover) { const c = this.cells.find(([x, y, w, h]) => g.hover.x >= x && g.hover.x < x + w && g.hover.y >= y && g.hover.y < y + h); if (c) g.chip([[`${T.day3(tz, c[4])} ${T.monthDay(tz, c[4])}`], [A.phaseName(c[4]), true], [`${Math.round(A.moonLit(c[4]) * 100)}% lit`, true]], g.hover.x, g.hover.y); }
  }
  click(g, s, x, y) { if (this.month) { const c = this.cells?.find(([a, b, w, h]) => x >= a && x < a + w && y >= b && y < b + h); if (c) s.setTime(c[4]); } }
  key(k) { if (k === "v") this.month = !this.month; else if (k === "t") this.quiet = !this.quiet; else return false; return true; }
  states() { return { v: this.month, t: !this.quiet }; }
  summary(s) { const f = this.facts(s); return `${f.phase}, ${Math.round(f.lit * 100)}% lit, ${f.now.up ? "up now" : "below the horizon"}.`; }
}
