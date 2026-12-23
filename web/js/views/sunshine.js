// The Sun's day and its year: sunshine/view.py and sunshine/year.py. Drag
// the Sun along its arc, or press anywhere in the year, to set the clock.
import { stage, c3, texture, fill, gl, ramp } from "../gl.js";
import { day as dayField, year as yearField } from "../shaders.js";
import { stops, mix, lighten, darken } from "../theme.js";
import * as A from "../astro.js";
import * as T from "../time.js";
import { phaseOfSky } from "./sky.js";

const R = Math.PI / 180, { clamp } = A;
const dial = { tex: texture(), name: "" }, table = { tex: texture({ nearest: true }), key: "" };
const smooth = (d) => { const h = Math.floor(d), m = Math.round((d - h) * 60); return m === 60 ? `${h + 1}h 00m` : `${h}h ${String(m).padStart(2, "0")}m`; };

export class Sunshine {
  id = "sunshine"; title = "Sunshine"; year = true; quiet = false; owns = true;
  keys = [["v", "year"], ["t", "text"]];
  tick() { return false; }
  day(s, t = s.t) {
    const noon = T.noonOf(s.place.tz, t), key = `${noon}${s.place.lat}`;
    if (this.kept?.key === key) return this.kept;
    const { lat, lng, tz } = s.place, d = A.sunDay(noon, lat, lng), y = A.sunDay(T.nextDay(tz, noon, -1), lat, lng), start = T.midnight(tz, t), alts = [];
    for (let i = 0; i <= 288; i++) alts.push(A.sunAltAz(start + i * 3e5, lat, lng)[0]);
    const top = 90 - Math.abs(lat) + 23.44, low = -(90 - Math.abs(lat) + 23.44);
    return (this.kept = { ...d, key, start, alts, change: (d.length - y.length) * 3600, max: Math.max(5, Math.min(90, top), ...alts), min: Math.min(-5, Math.max(-90, low), ...alts) });
  }
  geometry(g, d) {
    const foot = g.full && !this.quiet ? 34 : 0, h = g.h - foot, span = d.max - d.min, u = g.coarse ? 16 : 1;
    return { h, foot, hy: Math.round(h * d.max / span / u) * u, y: (alt) => alt >= 0 ? h * d.max / span * (1 - alt / d.max) : h * d.max / span + (alt / d.min) * (h - h * d.max / span) };
  }
  draw(g, s) {
    if (this.year && (g.full || true)) return this.drawYear(g, s);
    const { I } = g, d = this.day(s), G = this.geometry(g, d), l = T.local(s.place.tz, s.t), dp = g.dpr;
    const alt = A.sunAltAz(s.t, s.place.lat, s.place.lng)[0], x = clamp((s.t - d.start) / A.DAY) * g.w, y = clamp(G.y(alt), 0, G.h - 1);
    const up = clamp((alt + 6) / 36), wide = clamp((alt + 6) / 30), warm = alt > -2 ? I.sunGlow : I.sunGlowDusk;
    const zen = stops(I.zenith, alt), near = stops(I.near, alt), far = stops(I.far, alt), sr = g.coarse ? 8 : g.full ? 8 : 6;
    stage.field(g.r);
    stage.shade(dayField, { uHy: G.hy * dp, uFocal: Math.min(y, G.hy) * dp, uBright: alt > -18 ? clamp((alt + 18) / 20) : 0, uSigX: g.w * (0.12 + 0.3 * wide) * dp, uSigY: Math.max(4, G.hy * (0.25 + 0.95 * up)) * dp,
      uAmb: 0.15 * clamp(alt / 25), uSunXY: [x * dp, y * dp], uZenith: c3(zen), uNear: c3(near), uFar: c3(far), uNightInk: c3(I.night), uSunInk: c3(warm), uSunR: sr * dp });
    // the picture's colour at a point, for inks that must read over it
    const cell = (px, py) => {
      if (py >= G.hy || alt <= -18) return I.night;
      const h = Math.exp(-0.5 * ((px - x) / (g.w * (0.12 + 0.3 * wide))) ** 2), v = (G.hy - py) / G.hy, k = mix(mix(far, near, h), zen, v ** 0.65);
      return mix(I.night, k, clamp(clamp((alt + 18) / 20) * Math.max(0.15 * clamp(alt / 25), h) * Math.exp(-0.5 * ((py - Math.min(y, G.hy)) / Math.max(4, G.hy * (0.25 + 0.95 * up))) ** 2)));
    };
    if (alt < 4) for (let q = 0; q < g.w; q += 6) g.box(q, G.hy - 1, 2, 1, I.horizon, 1 - clamp((alt + 6) / 10));
    const at = (px) => { const i = clamp(px / g.w) * 288, a = Math.floor(i), b = Math.min(288, a + 1); return G.y(d.alts[a] + (d.alts[b] - d.alts[a]) * (i - a)); };
    // the arc is the data: a braille line, inked to read over day or night
    const inkAt = (px) => { const c = cell(px, at(px)), q = 0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]; return q < 120 ? I.curve : darken(c, 0.42); };
    const c = g.c; c.save(); c.beginPath(); c.rect(0, 0, g.w, g.h); c.moveTo(x + sr * 1.3, y); c.arc(x, y, sr * 1.3, 0, 2 * Math.PI, true); c.clip("evenodd");
    g.curve(at, 0, g.w, inkAt, { width: 1.6 }); c.restore();
    if (g.hover && (g.full || g.h > 150) && !s.dragging) {
      const t = d.start + g.hover.x / g.w * A.DAY, a = A.sunAltAz(t, s.place.lat, s.place.lng)[0];
      g.rule(g.hover.x, 0, G.h, g.over(cell(g.hover.x, 8)), 0.5, at(g.hover.x));
      g.chip([[T.time(s.place.tz, t)], [`${a.toFixed(0)}° · ${phaseOfSky(a)}`, true]], g.hover.x, g.hover.y);
    }
    if (this.quiet && g.full) return;
    const { tz } = s.place;
    if (!g.full) {
      const y0 = g.h - 22;
      if (d.polar) { g.text(d.polar === "day" ? "midnight sun" : "polar night", g.w / 2, y0, I.skyMuted, { centre: true }); return; }
      g.parts([["↑", I.skyAmber], [T.time(tz, d.rise), I.skyText]], 8, y0); g.parts([["↓", I.skyPurple], [T.time(tz, d.set), I.skyText]], g.w - 8, y0, { right: true });
      if (g.w > 230) g.text(smooth(d.length), g.w / 2, y0, I.skyMuted, { centre: true });
      return;
    }
    const y0 = g.h - 25, sign = d.change >= 0.5 ? "+" : d.change <= -0.5 ? "−" : "+", c2 = Math.abs(Math.trunc(d.change)), dl = c2 >= 60 ? `${Math.floor(c2 / 60)}m ${String(c2 % 60).padStart(2, "0")}s` : c2 ? `${c2}s` : "0m";
    g.parts([["↑ ", I.amber], [d.polar ? "—" : T.time(tz, d.rise), I.skyText]], 12, y0);
    g.parts([[d.polar ? "—" : T.time(tz, d.set), I.skyText], [" ↓", I.purple]], g.w - 12, y0, { right: true });
    const mid = d.polar ? [[smooth(d.length), I.skyText], [` · ${d.polar === "day" ? "midnight sun" : "polar night"}`, I.skyMuted]] : [[smooth(d.length), I.skyText], [` (${sign}${dl})`, I.skyMuted]];
    if (g.w > 460) mid.push([` · ${Math.abs(s.t - d.noon) < 3e5 ? "solar noon" : phaseOfSky(alt)}`, I.skyMuted]);
    g.parts(mid, g.w / 2, y0, { centre: true });
  }
  table(s) {
    const { lat, lng, tz } = s.place, y = T.local(tz, s.t).y, key = `${y}${lat}${lng}${T.offset(tz, s.t)}`;
    const n = new Date(Date.UTC(y, 1, 29)).getUTCMonth() === 1 ? 366 : 365;
    if (table.key !== key) {
      table.key = key; table.n = n;
      // one offset for the year, the present one, so the band has no steps
      const off = T.offset(tz, s.t) / A.HOUR, d = new Float32Array(n * 4);
      for (let i = 0; i < n; i++) {
        const t = Date.UTC(y, 0, 1 + i) + (12 - off) * A.HOUR, noon = A.sunTransit(t, lng);
        d[i * 4] = A.sunRaDec(t)[1] * R; d[i * 4 + 1] = (noon - Date.UTC(y, 0, 1 + i)) / A.HOUR + off;
      }
      fill(table.tex, n, 1, gl.RGBA, gl.FLOAT, gl.RGBA32F, d); table.d = d;
    }
    return table;
  }
  drawYear(g, s) {
    const { I } = g, { tz, lat } = s.place, q = this.table(s), l = T.local(tz, s.t), n = q.n, d = g.dpr;
    if (dial.name !== I.name) { dial.name = I.name; ramp(dial.tex, I.dial, -18, 90, stops); }
    const x = (T.dayOfYear(l) - 0.5) / n * g.w, y = l.h / 24 * g.h, sr = g.coarse ? 8 : 7;
    stage.field(g.r);
    stage.shade(yearField, { uDays: q.tex, uDial: dial.tex, uN: n, uLat: lat * R, uSunInk: c3(I.sunGlow), uSunXY: [x * d, y * d, sr * d] });
    const cell = (px, py) => { const i = clamp(Math.floor(px / g.w * n), 0, n - 1), H = (py / g.h * 24 - q.d[i * 4 + 1]) * 15 * R, a = Math.asin(clamp(Math.sin(lat * R) * Math.sin(q.d[i * 4]) + Math.cos(lat * R) * Math.cos(q.d[i * 4]) * Math.cos(H), -1, 1)) / R; return stops(I.dial, a); };
    g.rule(x, 0, g.h, g.over(cell(x, g.h * 0.2)), 0.7, y);
    if (this.quiet && g.full) return;
    for (let m = 0; m < 12; m++) {
      const px = (T.dayOfYear({ y: l.y, m, d: 1 }) - 1) / n * g.w + (g.full ? 8 : 4), name = g.w > 520 ? T.MONTHS[m].slice(0, 3) : g.w > 150 ? T.MONTHS[m][0] : "";
      if (name) g.text(name, px, g.h - 20, g.over(cell(px + 8, g.h - 12), m === l.m));
    }
    if (g.full && g.hover && !s.dragging) {
      const i = clamp(Math.floor(g.hover.x / g.w * n), 0, n - 1), t = this.when(g, s, g.hover.x, g.hover.y), e = A.sunDay(T.noonOf(tz, t), lat, s.place.lng), a = A.sunAltAz(t, lat, s.place.lng)[0], away = i + 1 - T.dayOfYear(l), today = this.day(s);
      g.rule(g.hover.x, 0, g.h, g.over(cell(g.hover.x, 6)), 0.6);
      const gain = Math.round((e.length - today.length) * 60), by = `${gain < 0 ? "−" : "+"}${Math.abs(gain) >= 60 ? `${Math.floor(Math.abs(gain) / 60)}h ${String(Math.abs(gain) % 60).padStart(2, "0")}m` : `${Math.abs(gain)}m`}`;
      g.chip([[`${T.monthDay(tz, t)}${away ? ` · ${away > 0 ? `in ${away} days` : `${-away} days ago`}` : " · today"}`], [`${T.time(tz, t)} · ${phaseOfSky(a)}`, true], [e.polar ? (e.polar === "day" ? "midnight sun" : "polar night") : `↑${T.time(tz, e.rise)}  ↓${T.time(tz, e.set)}`, true], [`${smooth(e.length)} (${by})`, true]], g.hover.x, g.hover.y);
    }
  }
  when(g, s, x, y) {
    const { tz } = s.place, l = T.local(tz, s.t);
    if (this.year) return T.instant(tz, l.y, 0, 1 + clamp(Math.floor(x / g.w * table.n), 0, table.n - 1), clamp(y / g.h, 0, 0.9999) * 24);
    return this.day(s).start + clamp(x / g.w, 0, 0.9999) * A.DAY;
  }
  drag(g, s, e) { s.setTime(this.when(g, s, e.x, e.y)); }
  click(g, s, x, y) { s.setTime(this.when(g, s, x, y)); }
  key(k) { if (k === "v") this.year = !this.year; else if (k === "t") this.quiet = !this.quiet; else return false; return true; }
  states() { return { v: this.year, t: !this.quiet }; }
  summary(s) { const d = this.day(s), { tz } = s.place; return d.polar ? (d.polar === "day" ? "Midnight sun." : "Polar night.") : `Sunrise ${T.time(tz, d.rise)}, sunset ${T.time(tz, d.set)}, ${smooth(d.length)} of daylight.`; }
}
