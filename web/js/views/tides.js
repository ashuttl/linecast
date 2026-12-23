// The tide at the nearest gauge: tides/view.py, tides/month.py. Every gauge is
// predicted here from its harmonic constants, for any date asked.
import { stage, c3, texture, fill, gl, ramp } from "../gl.js";
import { table } from "../shaders.js";
import { want } from "../data.js";
import { Tide } from "../tide.js";
import { lerp, mix, stops } from "../theme.js";
import * as A from "../astro.js";
import * as T from "../time.js";

const { clamp } = A;
const heat = { ink: texture(), data: texture({ nearest: true }), name: "", key: "" };

export class Tides {
  id = "tides"; title = "Tides"; month = false;
  keys = [["v", "month"]];
  tick() { return false; }
  /** The nearest gauge and its tide, kept while the place stays. */
  station(s) {
    const { lat, lng } = s.place, key = `${lat},${lng}`;
    if (this.kept?.key === key) return this.kept;
    const all = want("tides.json");
    if (!all) return null;
    let best = null, d = Infinity;
    for (const g of all.stations) { const x = (g[2] - lng + 540) % 360 - 180, q = (g[1] - lat) ** 2 + (x * Math.cos(lat * Math.PI / 180)) ** 2; if (q < d) { d = q; best = g; } }
    const [name, la, ln, tz, datum, z0, source, c, rough] = best, parts = [];
    for (let i = 0; i < c.length; i += 3) parts.push([all.constituents[c[i]], c[i + 1] / 1000, c[i + 2] / 10]);
    const tide = new Tide(parts, z0 / 1000), km = A.haversineKm(lat, lng, la, ln);
    return (this.kept = { key, name, lat: la, lng: ln, tz, datum, source, rough, tide, km });
  }
  window(g, s) { const hours = clamp(g.w / 20, 13, 30); return [s.t - hours * 0.24 * T.HOUR, s.t + hours * 0.76 * T.HOUR]; }
  scale(st, from, to) {
    const day = Math.floor(from / A.DAY), key = `${st.key}${day}`;
    if (this.span?.key === key) return this.span;
    const turns = st.tide.turns(from - 12 * T.HOUR, to + 36 * T.HOUR), ys = turns.map((q) => q.y), lo = Math.min(...ys), hi = Math.max(...ys);
    return (this.span = { key, lo, hi, turns });
  }
  draw(g, s) {
    const { I } = g, st = this.station(s);
    stage.wipe(g.r, I.bg);
    if (!st) { g.text("Reading the gauges", g.w / 2, g.h / 2 - 8, I.muted, { centre: true }); return; }
    if (this.month && g.full) return this.drawMonth(g, s, st);
    const [from, to] = this.window(g, s), full = g.full, tz = st.tz, pads = full ? [96, 88] : [g.h > 150 ? 62 : 30, g.h > 110 ? 34 : 22], { lo, hi } = this.scale(st, from, to), room = Math.max(hi - lo, 0.2);
    const y = (m) => pads[0] + (g.h - pads[0] - pads[1]) * (hi - m) / room, x = (t) => (t - from) / (to - from) * g.w, at = (px) => from + px / g.w * (to - from), top = full ? 52 : 0, foot = g.h - (full ? 52 : 0);
    // night behind the day, as the weather's chart has it
    const w = g.coarse ? 8 : 4, sun = (t) => A.sunAltAz(t, st.lat, st.lng)[0];
    for (let px = 0; px < g.w; px += w) { const k = clamp((sun(at(px + w / 2)) + 6) / 9), c = mix(I.chartNight, I.chartDay, k); g.box(px, top, w, foot - top, c); }
    // the water under the curve, on the fine picture
    const curve = (px) => y(st.tide.height(at(px)));
    if (g.fine) {
      const c = g.c, q = c.createLinearGradient(0, y(hi), 0, foot); q.addColorStop(0, `rgb(${I.blue.join(" ")} / .34)`); q.addColorStop(1, `rgb(${I.blue.join(" ")} / .06)`);
      c.fillStyle = q; c.beginPath(); c.moveTo(0, foot); for (let px = 0; px <= g.w; px += 3) c.lineTo(px, curve(px)); c.lineTo(g.w, foot); c.fill();
    } else for (let px = 0; px < g.w; px += w) { const u = Math.round(curve(px + w / 2) / w) * w; g.box(px, u, w, foot - u, I.blue, 0.13); }
    const nowX = x(s.t), here = st.tide.height(s.t);
    // midnights and hours
    for (let t = T.nextDay(tz, from); t < to; t = T.nextDay(tz, t)) { const px = x(t); g.rule(px, top, foot, I.dim, 0.8, curve(px)); const n = full || g.w > 420 ? T.DAYS[T.local(tz, t).dow] : T.day3(tz, t), ny = full ? 32 : g.h - (g.h > 110 ? 18 : 16); if ((full || Math.abs(px - nowX) > 60) && g.claim(px + 6, ny, n.length * 8, 14)) g.text(n, px + 6, ny, I.muted); }
    if (full) for (let t = T.midnight(tz, from); t < to; t += 3 * T.HOUR) { const px = x(t), h = Math.round(T.local(tz, t).h); if (px > 4 && px < g.w - 30) { g.box(px, foot, 1, 8, I.dim); g.text(T.hourLabel(h % 24), px + 5, foot + 4, I.muted); } }
    const tone = (px) => { const q = curve(px), k = clamp((sun(at(px)) + 6) / 9); return lerp(I.neutral(0.62), I.text, 0.35 + 0.65 * k); };
    g.curve(curve, 0, g.w, tone, { width: 2 });
    // the turns, their time and height
    g.hold(nowX - 4, 0, 74, full ? 92 : 40);
    const title = st.name.length * 8 > g.w - nowX - 100 ? st.name.split(",")[0] : st.name;
    if (!full && g.w > 330) g.hold(g.w - 14 - title.length * 8, 0, title.length * 8 + 14, 24);
    for (const q of st.tide.turns(from, to)) {
      const px = x(q.t), hgt = s.height(q.y), label = T.time(tz, q.t), wd = Math.max(hgt.length, label.length) * 8, left = clamp(px - wd / 2, 4, g.w - wd - 4), py = y(q.y), up = q.high;
      const a = up ? py - 40 : py + 8;
      if (g.w < 170 || !g.claim(left, a, wd, 32)) continue;
      g.text(up ? label : hgt, left + wd / 2, a, up ? I.muted : I.text, { centre: true }); g.text(up ? hgt : label, left + wd / 2, a + 16, up ? I.text : I.muted, { centre: true });
    }
    // the hour, and the water then
    g.rule(nowX, top, foot, I.now, 1, y(here));
    g.c.fillStyle = `rgb(${I.text.join(" ")})`; g.c.beginPath(); g.c.arc(nowX + 0.5, y(here), 3.2, 0, 7); g.c.fill();
    const rate = st.tide.height(s.t + 6e4) - here, way = rate > 0 ? "rising" : "falling";
    const far = st.km > 60 ? `, ${st.km > 100 ? `${Math.round(st.km / 1.609 * (s.metric ? 1.609 : 1)).toLocaleString("en-US")} ${s.metric ? "km" : "mi"}` : s.metric ? `${Math.round(st.km)} km` : `${Math.round(st.km / 1.609)} mi`} away` : "";
    if (!full) {
      g.box(nowX + 5, 4, 7.5 * 8, 34, I.chip, 0.86); g.text(s.height(here), nowX + 9, 5, I.chipText); g.text(way, nowX + 9, 21, I.chipDim);
      if (g.w > 330) g.text(title, g.w - 8, 5, I.muted, { right: true });
      return;
    }
    g.parts([[st.name, I.text], [far, I.amber]], 12, 8);
    g.text(`${A.phaseName(s.t)} · ${way}`, g.w - 12, 8, I.muted, { right: true });
    for (const e of A.moonEvents(from, to, st.lat, st.lng)) { const px = x(e.t), str = `${e.rise ? "☾↑" : "☾↓"}${T.time(tz, e.t)}`; if (g.claim(px - 32, 32, str.length * 8, 16)) g.text(str, px - 32, 32, e.rise ? I.purple : I.blue); }
    g.box(nowX + 6, 56, 62, 36, I.chip, 0.9); g.text(T.time(tz, s.t), nowX + 11, 58, I.chipText); g.text(s.height(here), nowX + 11, 74, I.chipText);
    const step = room > (s.metric ? 6 : 3) ? (s.metric ? 2 : 1.524) : room > 1 ? (s.metric ? 1 : 0.6096) : 0.25;
    for (let m = Math.ceil(lo / step) * step; m <= hi; m += step) if (g.claim(g.w - 52, y(m) - 8, 44)) g.text(s.height(m, true), g.w - 10, y(m) - 8, I.muted, { right: true });
    g.parts([[`Above ${st.datum} · constants from ${st.source}`, I.muted], [st.rough ? " · a shallow inlet, so approximate" : "", I.amber]], 12, g.h - 22);
    if (g.hover && !s.dragging && g.hover.y > top && g.hover.y < foot) { const t = at(g.hover.x), h = st.tide.height(t); g.rule(g.hover.x, top, foot, I.hover, 1, y(h)); g.chip([[`${T.time(tz, t)} ${T.day3(tz, t)}`], [s.height(h), true]], g.hover.x, g.hover.y); }
  }
  drawMonth(g, s, st) {
    const { I } = g, tz = st.tz, l = T.local(tz, s.t), first = T.instant(tz, l.y, l.m, 1), days = new Date(Date.UTC(l.y, l.m + 1, 0)).getUTCDate(), N = 144, left = 56, right = g.w > 620 ? 118 : 12, top = 52, h = g.h - top - 34;
    const { lo, hi } = this.scale(st, first, first + 30 * A.DAY), key = `${st.key}${first}`;
    if (heat.name !== I.name) { heat.name = I.name; const sea = lerp(I.bg, I.blue, 0.1); ramp(heat.ink, [[0, sea], [0.45, lerp(I.bg, I.blue, 0.34)], [0.75, I.blue], [1, lerp(I.blue, I.light ? [0, 0, 40] : [255, 255, 255], 0.55)]], 0, 1, stops); }
    if (heat.key !== key) {
      heat.key = key; const d = new Float32Array(N * days * 4); heat.low = [];
      let a = Infinity, b = -Infinity; const v = new Float32Array(N * days);
      for (let i = 0; i < days; i++) { const t0 = T.instant(tz, l.y, l.m, 1 + i); for (let k = 0; k < N; k++) { const y = st.tide.height(t0 + (k + 0.5) / N * A.DAY); v[i * N + k] = y; a = Math.min(a, y); b = Math.max(b, y); } }
      for (let i = 0; i < v.length; i++) { d[i * 4] = (v[i] - a) / (b - a || 1); d[i * 4 + 1] = 1; }
      fill(heat.data, N, days, gl.RGBA, gl.FLOAT, gl.RGBA32F, d);
      for (let i = 0; i < days; i++) { const t0 = T.instant(tz, l.y, l.m, 1 + i), sun = A.sunDay(T.noonOf(tz, t0), st.lat, st.lng), low = st.tide.turns(t0, t0 + A.DAY).filter((q) => !q.high && (sun.polar === "day" || (sun.rise && q.t > sun.rise && q.t < sun.set))).sort((x, y) => x.y - y.y)[0]; heat.low.push({ sun, low, t0 }); }
    }
    const r = { x: g.x + left, y: g.y + top, w: g.w - left - right, h };
    stage.field(r); stage.shade(table, { uData: heat.data, uInk: heat.ink, uN: [N, days], uBg: c3(I.bg), uGap: g.fine ? 1.5 * g.dpr : 0 });
    const rh = h / days, X = (t, t0) => left + (t - t0) / A.DAY * r.w, sunny = (e, k) => e.sun[k] ? X(e.sun[k], e.t0) : null;
    g.text(`${T.MONTHS[l.m]} ${l.y} · ${st.name}`, 12, 8, I.text);
    for (let k = 0; k < 24; k += g.w > 700 ? 3 : 6) g.text(T.hourLabel(k), left + k / 24 * r.w + 2, 32, I.muted);
    if (right > 60) g.text("daylight low", g.w - 10, 32, I.muted, { right: true });
    let best = heat.low.filter((q) => q.low).sort((a, b) => a.low.y - b.low.y)[0];
    heat.low.forEach((e, i) => {
      const y = top + i * rh, today = i + 1 === l.d;
      for (const k of ["rise", "set"]) { const px = sunny(e, k); if (px) g.box(Math.round(px), y + rh * 0.25, 2, Math.max(2, rh * 0.5), I.amber, 0.85); }
      if (rh >= 14 || i % 2 === 0) { g.text(`${T.DAYS[(T.local(tz, first).dow + i) % 7].slice(0, 2)} ${String(i + 1).padStart(2)}`, 8, y + rh / 2 - 8, today ? I.text : I.muted, { bold: today }); if (right > 60 && e.low) g.text(`${T.time(tz, e.low.t)} ${s.height(e.low.y)}`, g.w - 10, y + rh / 2 - 8, e === best ? I.amber : I.muted, { right: true }); }
    });
    const px = left + l.h / 24 * r.w, py = top + (l.d - 0.5) * rh; g.c.strokeStyle = `rgb(${I.text.join(" ")})`; g.c.lineWidth = 1.5; g.c.beginPath(); g.c.arc(px, py, 5, 0, 7); g.c.stroke();
    g.text("Brighter is higher water · amber marks sunrise and sunset", 12, g.h - 22, I.muted);
    this.map = { left, w: r.w, top, rh, days, l };
    if (g.hover && g.hover.x > left && g.hover.x < left + r.w && g.hover.y > top && g.hover.y < top + h) { const t = this.when(g, s, g.hover.x, g.hover.y); g.chip([[`${T.day3(tz, t)} ${T.monthDay(tz, t)}, ${T.time(tz, t)}`], [s.height(st.tide.height(t)), true]], g.hover.x, g.hover.y); }
  }
  when(g, s, x, y) { const m = this.map, tz = this.kept.tz; return T.instant(tz, m.l.y, m.l.m, 1 + clamp(Math.floor((y - m.top) / m.rh), 0, m.days - 1), clamp((x - m.left) / m.w, 0, 0.9999) * 24); }
  drag(g, s, e) { if (this.month && g.full) { if (this.map) s.setTime(this.when(g, s, e.x, e.y)); return; } const [a, b] = this.window(g, s); s.setTime(s.t - e.dx / g.w * (b - a)); }
  click(g, s, x, y) { if (this.month && this.map) return s.setTime(this.when(g, s, x, y)); const [a, b] = this.window(g, s); s.setTime(a + x / g.w * (b - a)); }
  key(k) { if (k !== "v") return false; this.month = !this.month; return true; }
  states() { return { v: this.month }; }
  summary(s) { const st = this.station(s); if (!st) return "Tides."; const h = st.tide.height(s.t), n = st.tide.turns(s.t, s.t + 14 * T.HOUR)[0]; return `${st.name}: ${s.height(h)} and ${st.tide.height(s.t + 6e4) > h ? "rising" : "falling"}${n ? `, ${n.high ? "high" : "low"} at ${T.time(st.tz, n.t)}` : ""}.`; }
}
