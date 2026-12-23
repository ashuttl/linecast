// The forecast: weather/view.py, hourly.py, daily.py and a short form of
// narrative.py. In an artifact it reads the GFS run the page carries; on a
// host that may reach Open-Meteo it reads that, as the terminal does.
import { stage } from "../gl.js";
import { wx, sample } from "../data.js";
import { live } from "../live.js";
import { stops, lerp, mix, contrast, css } from "../theme.js";
import * as A from "../astro.js";
import * as T from "../time.js";
import { compass } from "./sky.js";

const { clamp } = A, F = (c) => c * 1.8 + 32;
/** An hour of weather: temp °C, rh and cloud %, wind and gust km/h, water mm
 *  an hour, whether it is snow, and the snow's depth in cm. */
export function forecast(s) {
  const { lat, lng } = s.place, own = live.get(lat, lng), key = `${lat},${lng},${own ? own.at : wx.run},${Object.keys(wx.grids).length}`;
  if (forecast.kept?.key === key) return forecast.kept;
  if (own) return (forecast.kept = { key, hours: own.hours, source: "Open-Meteo", run: own.at });
  const g = wx.grids;
  if (!g.t || !g.cloud) return null;
  const n = wx.index.gfs.hours.length, col = (k) => Array.from({ length: n }, (_, i) => sample(k, i, lat, lng)), t = col("t"), c = col("cloud"), r = col("rain"), u = col("u"), v = col("v"), h = col("rh"), w = col("snow"), hours = [];
  const at = (a, x) => { const i = Math.min(n - 2, Math.floor(x)), f = x - i, p = a[Math.max(0, i - 1)], q = a[i], w = a[i + 1], z = a[Math.min(n - 1, i + 2)]; return q + 0.5 * f * (w - p + f * (2 * p - 5 * q + 4 * w - z + f * (3 * (q - w) + z - p))); };
  for (let k = 0; k <= (n - 1) * 3; k++) {
    const x = k / 3, j = Math.min(n - 1, Math.ceil(x) || 1), mm = r[j] ?? 0, wu = at(u, x), wv = at(v, x);
    hours.push({ t: wx.run + k * T.HOUR, temp: at(t, x), cloud: clamp(at(c, x), 0, 100), rh: h[0] === null ? null : clamp(at(h, x), 0, 100), wind: Math.hypot(wu, wv) * 3.6, from: A.mod(Math.atan2(-wu, -wv) * 180 / Math.PI, 360), gust: null, rain: mm, snow: (w[j] ?? 0) > 0.5, depth: mm * 0.7 * clamp(w[j] ?? 0) });
  }
  return (forecast.kept = { key, hours, source: "NOAA GFS", run: wx.run });
}
export function sky(h, night) {
  if (h.rain > 0.12) { const n = h.snow ? "snow" : "rain"; return h.rain > 5 ? `Heavy ${n}` : h.rain > 1.6 ? h.snow ? "Snow" : "Rain" : h.rain > 0.4 || h.snow ? `Light ${n}` : "Drizzle"; }
  return h.cloud > 88 ? "Overcast" : h.cloud > 60 ? "Mostly cloudy" : h.cloud > 28 ? "Partly cloudy" : night ? "Clear" : h.cloud > 10 ? "Mostly sunny" : "Sunny";
}
export function feels(h) {
  const t = h.temp, w = h.wind;
  if (t <= 10 && w > 4.8) return 13.12 + 0.6215 * t - 11.37 * w ** 0.16 + 0.3965 * t * w ** 0.16;
  if (t >= 26.7 && h.rh > 40) { const f = F(t), r = h.rh; return ((-42.379 + 2.04901523 * f + 10.14333127 * r - 0.22475541 * f * r - 0.00683783 * f * f - 0.05481717 * r * r + 0.00122874 * f * f * r + 0.00085282 * f * r * r - 0.00000199 * f * f * r * r) - 32) / 1.8; }
  return t;
}
/** A mark for the weather, drawn, since a page has no icon font. */
export function icon(g, h, x, y, ink, night) {
  const c = g.c; c.save(); c.translate(x, y); c.strokeStyle = c.fillStyle = css(ink); c.lineWidth = 1.3; c.lineCap = "round";
  const sun = (a, b, r) => { if (night) { c.beginPath(); c.arc(a, b, r, 0.6, 4.6); c.arc(a + r * 0.75, b - r * 0.5, r * 0.95, 3.9, 1.35, true); c.closePath(); c.stroke(); return; } c.beginPath(); c.arc(a, b, r * 0.72, 0, 7); c.stroke(); for (let i = 0; i < 8; i++) { const q = i * Math.PI / 4; c.beginPath(); c.moveTo(a + Math.cos(q) * r * 1.15, b + Math.sin(q) * r * 1.15); c.lineTo(a + Math.cos(q) * r * 1.55, b + Math.sin(q) * r * 1.55); c.stroke(); } };
  const cloud = (dy) => { c.beginPath(); c.moveTo(3, 10 + dy); c.arc(4.2, 7.6 + dy, 2.5, 2.2, 4.8); c.arc(8, 5.6 + dy, 3.5, 3.5, 5.9); c.arc(11.4, 7.9 + dy, 2.2, 4.9, 1.4); c.closePath(); c.stroke(); };
  if (h.rain > 0.12) { cloud(-1); for (let i = 0; i < 3; i++) { if (h.snow) { c.beginPath(); c.arc(4.5 + i * 3.2, 12.4 + (i % 2) * 1.4, 0.8, 0, 7); c.fill(); } else { c.beginPath(); c.moveTo(5 + i * 3, 11.4); c.lineTo(4 + i * 3, 14); c.stroke(); } } }
  else if (h.cloud > 60) cloud(2); else if (h.cloud > 28) { sun(10.5, 5, 2.6); c.save(); c.globalCompositeOperation = "destination-out"; c.beginPath(); c.arc(4.4, 9.8, 3, 0, 7); c.arc(8, 8, 4, 0, 7); c.arc(11.4, 10, 2.6, 0, 7); c.fill(); c.restore(); cloud(2); } else sun(8, 8, 4);
  c.restore();
}

export class Weather {
  id = "weather"; title = "Weather"; owns = true; keys = [["u", "°F or °C"]];
  tick() { return false; }
  /** The days of the forecast, from the shown one: high, low, what falls. */
  days(s, f) {
    const { tz } = s.place, key = `${f.key}${T.midnight(tz, s.t)}`;
    if (this.kept?.key === key) return this.kept.days;
    const by = new Map();
    for (const h of f.hours) { const m = T.midnight(tz, h.t); if (!by.has(m)) by.set(m, []); by.get(m).push(h); }
    const today = T.midnight(tz, s.t), days = [...by].filter(([m, l]) => m >= today && (l.length >= 14 || m === today)).slice(0, 7).map(([m, l]) => {
      const lit = l.filter((h) => { const q = T.local(tz, h.t).h; return q >= 7 && q <= 19; }), wet = l.filter((h) => h.rain > 0.12), water = l.reduce((a, h) => a + h.rain, 0), depth = l.reduce((a, h) => a + h.depth, 0), rain = Math.max(0, water - depth / 0.7), snow = depth / 0.7 > water / 2;
      const most = Math.max(0, ...l.map((h) => h.rain)), c = (lit.length ? lit : l).reduce((a, h) => a + h.cloud, 0) / (lit.length || l.length);
      return { t: m, hi: Math.max(...l.map((h) => h.temp)), lo: Math.min(...l.map((h) => h.temp)), rain, depth, snow, cloud: c, wind: Math.max(...l.map((h) => h.wind)), like: { rain: wet.length >= 2 ? Math.max(0.2, most * 0.7) : 0, snow, cloud: c } };
    });
    this.kept = { key, days };
    return days;
  }
  draw(g, s) {
    const { I } = g, f = forecast(s), { tz, lat, lng } = s.place;
    stage.wipe(g.r, I.bg);
    if (!f) { g.text(wx.index === null || !wx.grids.t ? "Reading the forecast" : "", g.w / 2, g.h / 2 - 8, I.muted, { centre: true }); return; }
    const first = f.hours[0].t, last = f.hours.at(-1).t, pad = g.full ? 16 : 8, W = g.w - pad * 2;
    if (s.t < first - T.HOUR || s.t > last - T.HOUR) {
      const past = s.t < first;
      g.text(past ? "Before the forecast begins" : "Past the end of the forecast", g.w / 2, g.h / 2 - 24, I.text, { centre: true });
      g.text(`${f.source} covers ${T.monthDay(tz, first)} to ${T.monthDay(tz, last)}`, g.w / 2, g.h / 2, I.muted, { centre: true });
      return;
    }
    const inkT = (c) => stops(I.temp, F(c)), at = (t) => { const x = clamp((t - first) / T.HOUR, 0, f.hours.length - 1.001), i = Math.floor(x), a = f.hours[i], b = f.hours[i + 1], q = x - i; return { ...a, temp: a.temp + (b.temp - a.temp) * q, cloud: a.cloud + (b.cloud - a.cloud) * q, wind: a.wind + (b.wind - a.wind) * q, rh: a.rh === null ? null : a.rh + (b.rh - a.rh) * q, rain: (q < 0.5 ? a : b).rain, snow: (q < 0.5 ? a : b).snow }; };
    const now = at(s.t), night = A.sunAltAz(s.t, lat, lng)[0] < -0.8, fl = feels(now);
    // what there is room for, the week giving way first
    const small = g.h < 170, days = this.days(s, f), prose = this.prose(s, f, days), most = g.full ? 4 : 2;
    // whole sentences only, as many as the lines will hold
    let words = [];
    if (g.h > 250) for (let n = prose.length; n && !words.length; n--) { const w = wrap(prose.slice(0, n).join(" "), Math.floor(W / 8)); if (w.length <= most || n === 1) words = w.slice(0, most); }
    const week = g.h > 330 && W > 260 ? days : g.h > 270 && W > 260 ? days.slice(0, 3) : [];
    const rowH = g.full ? Math.min(26, 16 + Math.max(0, g.h - 560) / 24) : 16, top = 28, tick = small ? 0 : 36, low = words.length * 16 + (words.length ? 12 : 0) + week.length * rowH + (week.length ? 8 : 0) + (g.full ? 26 : 6), fall = small ? 20 : g.full ? Math.min(64, g.h * 0.09) : 30, strip = 6;
    const y0 = top + tick, y1 = Math.max(y0 + 30, g.h - low - fall - strip - 6);
    // --- the line at the top
    const head = [[sky(now, night), I.text, true], [` ${s.temp(now.temp)}`, inkT(now.temp), true]];
    if (Math.abs(fl - now.temp) > 1.4 && W > 330) head.push([" feels ", I.muted], [s.temp(fl), inkT(fl)]);
    if (W > 470 && now.wind > 12) head.push([`  Wind ${s.speed_(now.wind)} ${compass(now.from)}`, I.muted]);
    if (W > 560 && now.rh !== null) head.push([`  Humidity ${Math.round(now.rh)}%`, I.muted]);
    icon(g, now, pad, 7, I.text, night);
    g.parts(head, pad + 22, 7);
    if (g.full) g.text(`${s.place.name}${s.place.region ? `, ${s.place.region}` : ""}`, g.w - pad, 7, I.text, { right: true });
    // --- the hours
    const hrs = clamp(W / (g.full ? 17 : 12.5), 12, 72), from = Math.max(first, s.t - hrs * 0.04 * T.HOUR), to = Math.min(last, from + hrs * T.HOUR), X = (t) => pad + (t - from) / (to - from) * W, at_ = (x) => from + (x - pad) / W * (to - from);
    const span = f.hours.filter((h) => h.t >= from - T.HOUR && h.t <= to + T.HOUR), ts = span.map((h) => h.temp), hi = Math.max(...ts) + 2, lo = Math.min(...ts) - 2, Y = (c) => y0 + 10 + (y1 - y0 - 20) * (hi - c) / (hi - lo);
    const step = g.coarse ? 8 : 4;
    for (let x = pad; x < pad + W; x += step) { const k = clamp((A.sunAltAz(at_(x + step / 2), lat, lng)[0] + 5) / 8); g.box(x, y0, Math.min(step, pad + W - x), y1 - y0, mix(I.chartNight, I.chartDay, k)); }
    if (g.fine) { const c = g.c; c.beginPath(); c.moveTo(pad, y1); for (let x = pad; x <= pad + W; x += 3) c.lineTo(x, Y(at(at_(x)).temp)); c.lineTo(pad + W, y1); c.closePath(); const q = c.createLinearGradient(0, y0, 0, y1), m = inkT((hi + lo) / 2); q.addColorStop(0, css(m, 0.16)); q.addColorStop(1, css(m, 0)); c.fillStyle = q; c.fill(); }
    const nx = X(s.t);
    for (let t = T.nextDay(tz, from); t < to; t = T.nextDay(tz, t)) { g.rule(X(t), y0 - (small ? 0 : 8), y1, I.neutral(0.4), 1, Y(at(t).temp)); const n = W > 420 ? T.DAYS[T.local(tz, t).dow] : T.day3(tz, t); if (!small && g.claim(X(t), top, n.length * 8, 16, 8)) g.text(n, X(t), top, I.text); }
    if (!small) {
      g.text(T.monthDay(tz, s.t) === T.monthDay(tz, Date.now()) ? "Today" : T.day3(tz, s.t), pad, top, X(T.nextDay(tz, from)) - pad > 56 ? I.text : I.bg, { alpha: X(T.nextDay(tz, from)) - pad > 56 ? 1 : 0 });
      for (let d = T.noonOf(tz, from); d < to + T.DAY; d = T.noonOf(tz, T.nextDay(tz, d))) { const q = A.sunDay(d, lat, lng); for (const [k, a, ink] of [["rise", "↑", I.sunrise], ["set", "↓", I.sunset]]) if (q[k] && q[k] > from + 5 * T.HOUR && q[k] < to - 3 * T.HOUR && W > 500) { const x = X(q[k]), n = `${a}${T.time(tz, q[k])}`; if (g.claim(x - 28, top, n.length * 8, 16, 8)) g.text(n, x - 28, top, ink); } }
      const every = W / hrs > 15 ? 3 : 3;
      for (let t = T.midnight(tz, from); t < to; t += every * T.HOUR) { const x = X(t); if (x < pad - 1 || x > pad + W - 24) continue; const h = Math.round(T.local(tz, t).h) % 24; g.box(x, top + 20, 1, 8, I.dim); g.text(T.hourLabel(h), x + 4, top + 18, I.muted); }
    }
    g.curve((x) => Y(at(at_(x)).temp), pad, pad + W, (x) => inkT(at(at_(x)).temp), { width: 2.25 });
    g.rule(nx, y0, y1, I.now, 1, Y(now.temp));
    // the turns of the curve, labelled where there is room
    g.taken.length = 0; g.hold(nx - 2, y0, 3, y1 - y0);
    if (!small) for (let i = 2; i < span.length - 2; i++) { const w = span.slice(Math.max(0, i - 5), i + 6).map((h) => h.temp), h = span[i], up = h.temp === Math.max(...w), dn = h.temp === Math.min(...w); if (!up && !dn) continue; const x = X(h.t), y = Y(h.temp) + (up ? -20 : 5), str = s.deg(h.temp), wd = str.length * 8; if (x - wd / 2 > pad && y > y0 && y + 16 < y1 && g.claim(x - wd / 2, y, wd, 16, 20)) g.text(str, x, y, inkT(h.temp), { centre: true }); }
    // --- cloud, then what falls
    const sy = y1 + 3;
    for (let x = pad; x < pad + W; x += step) g.box(x, sy, Math.min(step, pad + W - x), strip, lerp(I.bg, I.cloud, 0.06 + 0.8 * (at(at_(x + step / 2)).cloud / 100) ** 1.3));
    const by = sy + strip + 2, bh = fall - 2, bw = Math.max(1, W / hrs);
    for (const h of span) { if (h.rain < 0.05) continue; const x = X(h.t) - bw / 2, k = Math.min(1, Math.sqrt(h.rain / 5)), q = g.coarse ? Math.max(4, Math.round(k * bh / 4) * 4) : Math.max(1.5, k * bh), a = Math.max(pad, x), b = Math.min(pad + W, x + bw - (g.fine ? 1 : 0)); if (b > a) g.box(a, by + bh - q, b - a, q, h.snow ? I.snow : I.blue, 0.45 + 0.5 * k); }
    // --- the words and the week
    let y = by + bh + (words.length ? 10 : 6);
    words.forEach((l) => { g.text(l, pad, y, I.text); y += 16; });
    if (week.length) this.week(g, s, week, pad, y + 6, W, rowH, inkT);
    if (g.full) g.text(`${f.source}${f.source === "NOAA GFS" ? `, the ${T.time(tz, f.run)} ${T.day3(tz, f.run)} run` : ""}`, pad, g.h - 22, I.muted);
    this.map = { from, to, pad, W, first, last };
    if (g.hover && g.hover.y > top && g.hover.y < by + bh && !s.dragging && (g.full || !small)) {
      const t = clamp(at_(g.hover.x), from, to), h = at(t), out = [[`${T.time(tz, t)} ${T.day3(tz, t)}`], [`${s.temp(h.temp)} · ${sky(h, A.sunAltAz(t, lat, lng)[0] < -0.8)}`, true]];
      if (h.rain > 0.05) out.push([`${s.fall(h.snow ? h.depth : h.rain, h.snow)} an hour`, true]);
      out.push([`Wind ${s.speed_(h.wind)} ${compass(h.from)}`, true]);
      g.rule(g.hover.x, y0, y1, I.hover, 1, Y(h.temp)); g.chip(out, g.hover.x, g.hover.y);
    }
  }
  week(g, s, days, x0, y0, W, rowH, inkT) {
    const { I } = g, { tz } = s.place, wide = W > 520, name = wide ? 208 : W > 380 ? 80 : 52, right = W > 480 ? 118 : W > 330 ? 58 : 0, a = x0 + name, w = W - name - right, hi = Math.max(...days.map((d) => d.hi)), lo = Math.min(...days.map((d) => d.lo)), today = T.midnight(tz, Date.now());
    const X = (c) => a + (c - lo) / (hi - lo || 1) * (w - 64), dim = I.dim;
    days.forEach((d, i) => {
      const y = y0 + i * rowH, ty = y + (rowH - 16) / 2, l = T.local(tz, d.t), wet = d.like.rain > 0;
      g.text(d.t === today ? "Today" : W > 380 ? `${T.DAYS[l.dow].slice(0, 3)} ${String(l.d).padStart(2)}` : T.DAYS[l.dow].slice(0, 3), x0, ty, I.text, { bold: d.t === today });
      if (W > 380) icon(g, d.like, x0 + 56, ty, wet ? I.text : I.muted, false);
      if (wide) g.text(sky(d.like, false), x0 + 80, ty, wet ? I.text : I.muted);
      g.box(a, Math.round(y + rowH / 2), w, 1, dim, 0.8);
      const u = g.coarse ? 8 : 1, xa = Math.round(X(d.lo) / u) * u, xb = Math.round((X(d.hi) + 64) / u) * u, st = g.coarse ? 8 : 2, bh = g.coarse ? rowH : Math.min(rowH - 1, 22), yb = y + (rowH - bh) / 2;
      g.c.save(); if (g.fine) { g.c.beginPath(); g.c.roundRect(xa, yb, xb - xa, bh, 3); g.c.clip(); }
      for (let x = xa; x < xb; x += st) g.box(x, yb, Math.min(st, xb - x), bh, inkT(d.lo + (d.hi - d.lo) * clamp((x + st / 2 - xa) / (xb - xa))));
      g.c.restore();
      const knock = (c) => (contrast([20, 20, 25], c) > contrast([255, 255, 255], c) ? [20, 20, 25] : [255, 255, 255]), p = s.deg(d.lo), q = s.deg(d.hi);
      g.text(p, xa + 5, ty, knock(inkT(d.lo)), { bold: true }); g.text(q, xb - 5, ty, knock(inkT(d.hi)), { right: true, bold: true });
      const fell = s.fall(d.snow ? d.depth : d.rain, d.snow);
      if (right && (d.snow ? d.depth : d.rain) > 0.25) g.text(right > 100 ? `${d.snow ? "Snow" : "Rain"} ${fell}` : fell, x0 + W, ty, d.snow ? I.snow : I.blue, { right: true });
    });
  }
  /** What the next hours and days bring, in a sentence or two. */
  prose(s, f, days) {
    const { tz } = s.place, H = f.hours.filter((h) => h.t >= s.t - T.HOUR / 2), day = H.slice(0, 25), out = [];
    if (!day.length) return out;
    const wet = (h) => h.rain > 0.12, l0 = T.local(tz, s.t), clockAt = (t) => { const h = Math.round(T.local(tz, t).h) % 24; return h === 0 ? "midnight" : h === 12 ? "noon" : s.h24 ? `${h}:00` : `${h % 12 || 12}${h < 12 ? "am" : "pm"}`; };
    const when = (t) => { const l = T.local(tz, t), same = T.midnight(tz, t) === T.midnight(tz, s.t), next = T.midnight(tz, t) === T.nextDay(tz, s.t); if (same) return `around ${clockAt(t)}`; if (next) return l.h < 5 ? "overnight" : l.h < 12 ? "tomorrow morning" : l.h < 17 ? "tomorrow afternoon" : "tomorrow evening"; return `on ${T.DAYS[l.dow]}`; };
    const kind = (run) => { const m = Math.max(...run.map((h) => h.rain)), sn = run.filter((h) => h.snow).length, mixd = sn > run.length * 0.2 && sn < run.length * 0.8, n = mixd ? "rain and snow" : sn > run.length / 2 ? "snow" : "rain"; return m > 5 ? `heavy ${n}` : m > 1.6 ? n : m > 0.4 || n !== "rain" ? `light ${n}` : "drizzle"; };
    const spell = (i) => { let j = i, gap = 0; while (j < H.length && gap < 3) { gap = wet(H[j]) ? 0 : gap + 1; j++; } return [i, j - gap]; }, up = (x) => x[0].toUpperCase() + x.slice(1);
    let i = day.findIndex(wet), end = 0;
    if (i === 0) { const [, b] = spell(0), run = H.slice(0, b); end = b; out.push(b >= 24 ? `${up(kind(run))} through the day ahead.` : `${up(kind(run))} ending ${when(H[b].t)}.`); }
    else if (i > 0) { const [a, b] = spell(i), run = H.slice(a, b), hrs = b - a; end = b; out.push(`${up(kind(run))} starting ${when(H[a].t)}${hrs > 2 && b < H.length ? `, ending ${when(H[b].t) === when(H[a].t) ? `about ${hrs} hours later` : when(H[b].t)}` : ""}.`); }
    const more = end ? H.slice(end + 1, 30).findIndex(wet) : -1;
    if (more >= 0 && end + 1 + more < 26) out.push(`More ${kind(H.slice(...spell(end + 1 + more)))} ${when(H[end + 1 + more].t)}.`);
    const gust = day.reduce((a, h) => (h.wind > a.wind ? h : a));
    if (gust.wind > 38) out.push(`Wind to ${s.speed_(gust.wind)} from the ${{ N: "north", NE: "northeast", E: "east", SE: "southeast", S: "south", SW: "southwest", W: "west", NW: "northwest" }[compass(gust.from)]} ${when(gust.t)}.`);
    if (days.length > 1) { const a = l0.h < 14 ? null : days[0], d = days[1].hi - days[0].hi, deg = d * (s.metric ? 1 : 1.8), n = Math.abs(deg), more_ = d > 0 ? "warmer" : "cooler"; if (days[0].hi !== undefined && l0.h < 19) out.push(n < 2 ? "Tomorrow’s high will be about the same as today’s." : `Tomorrow’s high will be ${n < 5 ? "a bit " : n > 14 ? "much " : ""}${more_} than today’s.`); else { const low = Math.min(...day.slice(0, 14).map((h) => h.temp)); out.push(`A low of ${s.deg(low)} by morning, then a high of ${s.deg(days[1].hi)}.`); } }
    if (i < 0) { const k = H.findIndex((h, q) => q > 24 && wet(h)); if (k > 0) { const w = when(H[k].t); out.push(`${up(kind(H.slice(...spell(k))))} ${w.startsWith("on") ? "next " : ""}${w}.`); } else out.push("Nothing falling through the week."); }
    return out.slice(0, 4);
  }
  drag(g, s, e) { const m = this.map; if (m) s.setTime(clamp(s.t - e.dx / m.W * (m.to - m.from), m.first, m.last - 2 * T.HOUR)); }
  click(g, s, x) { const m = this.map; if (m) s.setTime(clamp(m.from + (x - m.pad) / m.W * (m.to - m.from), m.first, m.last - 2 * T.HOUR)); }
  key() { return false; }
  states() { return {}; }
  summary(s) { const f = forecast(s), h = f?.hours.find((q) => q.t >= s.t - T.HOUR / 2); return h ? `${sky(h)}, ${s.temp(h.temp)}. ${this.prose(s, f, this.days(s, f)).join(" ")}` : "The forecast."; }
}
function wrap(text, n) { const out = [""]; for (const w of text.split(" ")) { const l = out[out.length - 1]; if (l && l.length + 1 + w.length > n) out.push(w); else out[out.length - 1] = l ? `${l} ${w}` : w; } return out[0] ? out : []; }
