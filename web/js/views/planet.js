// The maps and the radar: one globe, inked two ways. As in the terminal, a
// valley and the planet are the same orthographic picture at two zooms.
import { gl, stage, texture, ramp, cube, c3, Mesh } from "../gl.js";
import { planet, globeLines, inked } from "../shaders.js";
import { picture, want, wx, frames, forecastFrames, sample } from "../data.js";
import { stops, mix, lerp } from "../theme.js";
import { subsolar, vecOf, clamp, mod, haversineKm } from "../astro.js";
import * as T from "../time.js";

const R = Math.PI / 180, D = 180 / Math.PI;
const inks = { cube: texture({ cube: true }), rain: texture(), snow: texture(), temp: texture(), name: "" };
function ink(I) {
  if (inks.name === I.name) return;
  inks.name = I.name;
  cube(inks.cube, 17, I.themed);
  ramp(inks.rain, I.dusk, 10, 62, stops); ramp(inks.snow, I.duskSnow, 10, 62, stops); ramp(inks.temp, I.temp, -40, 115, stops);
}

let meshes = null;
function lines() {
  if (meshes) return meshes;
  const raw = want("lines.json");
  if (!raw) return null;
  meshes = {};
  for (const k in raw) {
    const out = [];
    for (const f of raw[k]) {
      let x = f[0], y = f[1], a = vecOf(x / 100, y / 100);
      for (let i = 2; i < f.length; i += 2) {
        x += f[i]; y += f[i + 1];
        const b = vecOf(x / 100, y / 100);
        out.push(...a, ...b); a = b;
      }
    }
    meshes[k] = new Mesh([3], new Float32Array(out));
  }
  return meshes;
}

export function basis(lat, lng) {
  const a = lat * R, b = lng * R, e = [-Math.sin(b), Math.cos(b), 0], n = [-Math.sin(a) * Math.cos(b), -Math.sin(a) * Math.sin(b), Math.cos(a)], f = vecOf(lng, lat);
  return [e[0], n[0], f[0], e[1], n[1], f[1], e[2], n[2], f[2]];
}

/** The wind, as motes that ride it and leave a trail. */
class Wind {
  constructor() { this.mesh = new Mesh([2, 4], null, true); this.n = 0; }
  draw(g, cam, s, dt, ink) {
    if (!wx.grids.u || !wx.grids.v) return;
    const want = Math.round(clamp(g.w * g.h / 420, 160, 1500)), K = 14;
    if (this.n !== want) { this.n = want; this.p = Array.from({ length: want }, () => null); this.zoom = cam.zoom; }
    const [i0] = forecastFrames(s.t), reach = Math.min(89, cam.span * 1.15);
    const seed = () => { const a = Math.random() * 2 * Math.PI, d = Math.acos(1 - Math.random() * (1 - Math.cos(reach * R))); const la = cam.lat * R;
      const lat = Math.asin(Math.sin(la) * Math.cos(d) + Math.cos(la) * Math.sin(d) * Math.cos(a));
      const lng = cam.lng * R + Math.atan2(Math.sin(a) * Math.sin(d) * Math.cos(la), Math.cos(d) - Math.sin(la) * Math.sin(lat));
      return { lat: lat * D, lng: mod(lng * D + 180, 360) - 180, age: Math.random() * 60, trail: [] }; };
    // A mote crosses the tile in a few seconds at gale force, whatever the zoom
    const speed = Math.min(cam.span, 34) * 0.00075 * Math.min(2, dt / 16.7), v = [];
    for (let i = 0; i < want; i++) {
      let m = this.p[i];
      if (!m || m.age++ > 70) m = this.p[i] = { ...seed(), age: m ? 0 : Math.random() * 70 };
      const u = sample("u", i0, m.lat, m.lng), w = sample("v", i0, m.lat, m.lng), q = cam.project(m.lat, m.lng);
      m.lat = clamp(m.lat + w * speed, -89, 89); m.lng = mod(m.lng + u * speed / Math.max(0.1, Math.cos(m.lat * R)) + 180, 360) - 180;
      if (!q) { m.age = 999; continue; }
      m.trail.push([m.lat, m.lng]); if (m.trail.length > K) m.trail.shift();
      const strong = clamp(Math.hypot(u, w) / 18, 0.25, 1), life = Math.min(1, m.age / 12, (70 - m.age) / 12);
      let a = null;
      m.trail.forEach(([la, ln], k) => {
        const b = cam.project(la, ln);
        if (a && b) { const al = (k / K) * strong * life * 0.7; v.push(a[0], a[1], ...ink, al, b[0], b[1], ...ink, al); }
        a = b;
      });
    }
    this.mesh.set(new Float32Array(v));
    stage.lines(g.r); inked.use({ uBox: g.box4 }); this.mesh.draw(gl.LINES);
  }
}

const place3 = (n) => (Math.abs(n) >= 100 ? n.toFixed(1) : n.toFixed(2));

class Planet {
  constructor() { this.wind = new Wind(); this.vel = [0, 0]; this.labels = true; }
  /** The view's camera for one tile: centre, radius in css pixels, and how to
   *  get from the ground to the tile and back. */
  cam(g, s) {
    const c = this.look(s), top = this.inset(g), h = g.h - top[0] - top[1], fit = Math.min(g.w, h) / 2;
    const r = (fit * 0.9) / Math.sin(Math.min(90, c.span) * R), cx = g.w / 2, cy = top[0] + h / 2, m = basis(c.lat, c.lng);
    return { ...c, r, cx, cy, m, zoom: r,
      project(lat, lng) { const p = vecOf(lng, lat), z = p[0] * m[2] + p[1] * m[5] + p[2] * m[8]; if (z < 0.02) return null; return [cx + (p[0] * m[0] + p[1] * m[3] + p[2] * m[6]) * r, cy - (p[0] * m[1] + p[1] * m[4] + p[2] * m[7]) * r, z]; },
      unproject(x, y) { const u = (x - cx) / r, v = (cy - y) / r, q = u * u + v * v; if (q >= 1) return null; const z = Math.sqrt(1 - q), p = [0, 1, 2].map((i) => m[i * 3] * u + m[i * 3 + 1] * v + m[i * 3 + 2] * z); return [Math.asin(clamp(p[2], -1, 1)) * D, Math.atan2(p[1], p[0]) * D]; } };
  }
  inset() { return [0, 0]; }
  strokes(g, cam, I, dim) {
    const L = lines();
    if (!L) return;
    const u = { uGeo: cam.m, uC: [cam.cx, cam.cy], uR: cam.r, uBox: g.box4 }, put = (k, c, a) => { globeLines.use({ ...u, uInk: [...c3(c), a] }); L[k].draw(gl.LINES); };
    stage.lines(g.r);
    this.stroke(put, g, cam, I, dim);
  }
  /** City names, the largest first, wherever they have room. */
  cities(g, cam, I, most, inkFor) {
    const all = want("cities.json");
    if (!all) return;
    let n = 0;
    for (const [name, lng, lat, pop] of all) {
      if (n >= most) break;
      const p = cam.project(lat, lng);
      if (!p || p[2] < 0.22) continue;
      const [x, y] = p, w = g.width(name) + 8;
      if (x < 4 || y < 10 || x > g.w - 8 || y > g.h - 8) continue;
      const left = x + w > g.w - 4;
      if (!g.claim(left ? x - w - 6 : x - 3, y - 8, w + 6)) continue;
      const { ink, halo } = inkFor(lat, lng);
      g.c.fillStyle = `rgb(${ink.map(Math.round).join(" ")})`;
      g.c.beginPath(); g.c.arc(x, y, 1.8, 0, 7); g.c.fill();
      g.text(name, left ? x - w + 2 : x + 6, y - 8, ink, { halo });
      n++;
    }
  }
  mark(g, cam, s, I, name = true) {
    const p = cam.project(s.place.lat, s.place.lng);
    if (!p) return;
    const [x, y] = p, c = g.c;
    c.beginPath(); c.moveTo(x - 5, y); c.lineTo(x + 5, y); c.moveTo(x, y - 5); c.lineTo(x, y + 5); c.lineCap = "round";
    c.strokeStyle = "rgb(10 12 20 / .6)"; c.lineWidth = 4; c.stroke();
    c.strokeStyle = `rgb(${this.id === "maps" ? "255 214 120" : I.yellow.join(" ")})`; c.lineWidth = 1.6; c.stroke();
    g.hold(x - 7, y - 7, 14, 14);
    if (name) { const w = g.width(s.place.name), l = x + w + 14 > g.w; if (g.claim(l ? x - w - 10 : x + 9, y - 8, w)) g.text(s.place.name, l ? x - w - 10 : x + 9, y - 8, this.id === "maps" ? [255, 214, 120] : I.ensure(I.yellow, I.bg, 3), { halo: this.id === "maps" ? [10, 12, 20] : I.bg }); }
  }
  coast(s, dt) {
    const [a, b] = this.vel;
    if (this.held || Math.hypot(a, b) < 0.002) return false;
    const c = this.free(s);
    c.lng = mod(c.lng + a * dt + 180, 360) - 180; c.lat = clamp(c.lat + b * dt, -88, 88);
    const k = Math.exp(-dt / 420); this.vel = [a * k, b * k];
    return true;
  }
  drag(g, s, e) {
    if (e.phase === "start") { this.vel = [0, 0]; this.held = true; this.fly = null; }
    const c = this.free(s), k = 57.3 / this.cam(g, s).r;
    c.lng = mod(c.lng - e.dx * k / Math.max(0.25, Math.cos(c.lat * R)) + 180, 360) - 180; c.lat = clamp(c.lat + e.dy * k, -88, 88);
    if (e.phase === "end") { this.held = false; const q = Math.max(0.25, Math.cos(c.lat * R)); const v = e.still ? [0, 0] : [-e.vx * k / q, e.vy * k], most = Math.min(1, 0.22 / (Math.hypot(...v) || 1)); this.vel = v.map((x) => x * most); }
  }
  zoom(g, s, f, x, y) {
    if (this.fly) { this.fly.b.span = clamp(this.fly.b.span * f, this.least, 90); return; }
    const c = this.free(s), before = this.cam(g, s).unproject(x, y);
    c.span = clamp(c.span * f, this.least, 90);
    const after = this.cam(g, s).unproject(x, y);
    if (before && after && c.span < 80) { c.lat = clamp(c.lat + before[0] - after[0], -88, 88); c.lng = mod(c.lng + before[1] - after[1] + 180, 360) - 180; }
  }
  flight(dt) {
    const f = this.fly;
    if (!f) return false;
    f.k = Math.min(1, f.k + dt / f.ms);
    const e = f.k < 0.5 ? 4 * f.k ** 3 : 1 - (-2 * f.k + 2) ** 3 / 2, c = this.at;
    c.lat = f.a.lat + (f.b.lat - f.a.lat) * e; c.lng = mod(f.a.lng + f.turn * e + 180, 360) - 180;
    const lift = Math.sin(Math.PI * e) * f.hop;
    c.span = Math.min(90, Math.exp(Math.log(f.a.span) + Math.log(f.b.span / f.a.span) * e) + lift);
    if (f.k >= 1) this.fly = null;
    return true;
  }
  flyTo(lat, lng, span) {
    const a = { ...this.at }, turn = mod(lng - a.lng + 180, 360) - 180, far = haversineKm(a.lat, a.lng, lat, lng);
    this.vel = [0, 0];
    this.fly = { a, b: { lat, lng, span: span ?? a.span }, turn, k: 0, ms: 700 + Math.min(1500, far / 6), hop: a.span > 60 ? 0 : Math.min(60, far / 110) };
  }
}

// --- maps -------------------------------------------------------------------
export class Maps extends Planet {
  id = "maps"; title = "Maps"; least = 7;
  at = null; clouds = true; daylight = true; windy = false; spin = false; quiet = false;
  keys = [["c", "clouds"], ["d", "daylight"], ["w", "wind"], ["l", "labels"], ["r", "turn"], ["t", "text"]];
  free(s) { return (this.at ??= { ...this.rest(s), span: 90 }); }
  /** Where the whole globe looks for a place: a little toward the Sun, so
   *  the dawn or the dusk is in the picture. */
  rest(s) { const off = mod(subsolar(s.t)[1] - s.place.lng + 180, 360) - 180; return { lat: clamp(s.place.lat - 16, -45, 45), lng: mod(s.place.lng + clamp(off * 0.3, -40, 40) + 180, 360) - 180 }; }
  look(s) { return this.free(s); }
  inset(g) { return g.full && g.w > 560 ? [28, 28] : [0, 0]; }
  moved(s) { if (!this.at) return; const to = this.at.span > 60 ? this.rest(s) : s.place; this.flyTo(to.lat, to.lng, this.at.span); }
  tick(s, dt) {
    let live = this.flight(dt) || this.coast(s, dt);
    if (this.spin && !this.held && !this.fly) { this.free(s).lng = mod(this.at.lng + dt * 0.004 + 180, 360) - 180; live = true; }
    return live || this.windy;
  }
  stroke(put, g, cam, I) {
    const near = cam.span < 45, k = g.fine ? 0.5 : 0.8;
    if (!g.fine) put("coast", [16, 24, 40], 0.7);
    else if (cam.span < 30) put("coast", [16, 24, 40], 0.5);
    put("borders", [30, 28, 44], k);
    if (near) put("states", [40, 38, 54], k * 0.6);
    if (cam.span < 25) put("lakes", [16, 24, 40], 0.35);
  }
  draw(g, s) {
    const { I } = g, cam = this.cam(g, s), [sl, so] = subsolar(s.t), d = g.dpr;
    ink(I);
    const big = picture("earth-small.webp", { mip: true, repeat: true, first: [14, 26, 54, 255] });
    const fine = big.ready && (g.full || g.w * d > 700) ? picture("earth.webp", { mip: true, repeat: true, first: [14, 26, 54, 255] }) : null;
    const relief = picture("relief.webp", { mip: true, repeat: true, grey: true, first: [128, 128, 128, 255] });
    const sat = frames(wx.satTimes, s.t), last = wx.satTimes?.at(-1) ?? 0;
    const forecast = wx.cover.ready ? clamp((s.t - last - 6 * T.HOUR) / (6 * T.HOUR)) : 0;
    stage.field(g.r);
    stage.shade(planet, { uC: [cam.cx * d, cam.cy * d], uR: cam.r * d, uGeo: cam.m, uSun: vecOf(so, sl), uBg: c3(I.bg),
      uEarth: fine?.ready ? fine : big, uRelief: relief, uRelief1: relief.ready ? 1 : 0, uLights: picture("lights.webp", { mip: true, repeat: true, grey: true }),
      uInks: inks.cube, uSat: wx.sat, uCover: wx.cover, uRain: wx.rain, uSnow: wx.snow, uRadar: wx.radar, uTemp: wx.temp, uRainInk: inks.rain, uSnowInk: inks.snow, uTempInk: inks.temp,
      uNight: c3(I.mapNight), uCloudDay: c3(I.cloudDay), uCloudNight: c3(I.cloudNight), uCity: c3(I.cityLight), uAir: c3(I.themed([92, 134, 190])), uDusk: c3(I.themed([40, 48, 72])),
      uSea: [0, 0, 0], uLand: [0, 0, 0], uSatAt: sat, uCoverAt: forecastFrames(s.t), uRainAt: [0, 0, 0], uRadarFrame: 0, uRadar1: 0, uRain1: 0, uTemp1: 0,
      uCloud: this.clouds && (wx.sat.ready || wx.cover.ready) ? clamp((cam.span - 5) / 14, 0.35, 1) * (this.windy ? 0.45 : 1) : 0, uForecast: wx.sat.ready ? forecast : 1, uDaylight: this.daylight ? 1 : 0, uRadarStyle: 0 });
    this.strokes(g, cam, I);
    if (this.windy) this.wind.draw(g, cam, s, s.dt, c3(I.themed([236, 244, 250])));
    const lit = g.full || Math.min(g.w, g.h) > 330;
    if (this.quiet) return;
    if (g.full) this.header(g, s, cam, sl, so);
    this.mark(g, cam, s, I, lit);
    if (this.labels && lit) this.cities(g, cam, I, g.full ? 26 : 9, () => ({ ink: [236, 238, 246], halo: [8, 12, 24] }));
    if (g.full && g.hover) this.chip(g, s, cam);
  }
  header(g, s, cam, sl, so) {
    const { I } = g, c = this.free(s), over = { halo: I.bg };
    const near = this.daylight ? ` · sun over ${under(sl, so)}` : "";
    g.parts([[`${place3(c.lat)}, ${place3(c.lng)}`, I.text], [` · terrain${this.daylight ? " · daylight" : ""}`, I.muted], [g.w > 760 ? near : "", I.muted]], 10, 8, over);
    g.hold(0, 0, g.w, 28);
    const stamp = this.clouds && wx.index ? (s.t <= wx.satTimes.at(-1) + 6 * T.HOUR ? `Clouds: NOAA GMGSI, ${T.day3(s.place.tz, Math.min(s.t, wx.satTimes.at(-1)))} ${T.time(s.place.tz, Math.min(s.t, wx.satTimes.at(-1)))}` : "Clouds: NOAA GFS forecast") : "";
    if (g.w > 620) g.text(`${stamp}${stamp ? " · " : ""}Terrain: Mapzen/AWS · Köppen © Beck et al.${g.w > 1000 ? " · Lights: NASA" : ""}`, 10, g.h - 22, I.muted, over);
    g.hold(0, g.h - 26, g.w, 26);
  }
  chip(g, s, cam) {
    const p = cam.unproject(g.hover.x, g.hover.y);
    if (!p) return;
    const [lat, lng] = p, alt = Math.asin(clamp(dotGeo(lat, lng, s.t), -1, 1)) * D, near = nearest(lat, lng), out = [];
    out.push([near && near.km < 400 ? (near.km < 30 ? near.name : `${near.km} km from ${near.name}`) : `${place3(lat)}, ${place3(lng)}`]);
    out.push([`sun ${alt > 0 ? "up" : "down"}, ${Math.abs(alt).toFixed(0)}° ${alt > 0 ? "above" : "below"}`, true]);
    const w = weatherAt(s, lat, lng);
    if (w) out.push([w, true]);
    out.push(["click to go there", true]);
    g.chip(out, g.hover.x, g.hover.y);
  }
  click(g, s, x, y) {
    const cam = this.cam(g, s), p = cam.unproject(x, y);
    if (p) s.goTo(p[0], p[1]);
  }
  key(k) {
    if (k === "c") this.clouds = !this.clouds; else if (k === "d") this.daylight = !this.daylight; else if (k === "w") this.windy = !this.windy;
    else if (k === "l") this.labels = !this.labels; else if (k === "r") this.spin = !this.spin; else if (k === "t") this.quiet = !this.quiet; else return false;
    return true;
  }
  states() { return { c: this.clouds, d: this.daylight, w: this.windy, l: this.labels, r: this.spin, t: !this.quiet }; }
  summary(s) { const [a, b] = subsolar(s.t); return `The globe in daylight, with the sun over ${under(a, b)}.`; }
}
const dotGeo = (lat, lng, t) => { const [a, b] = subsolar(t), p = vecOf(lng, lat), q = vecOf(b, a); return p[0] * q[0] + p[1] * q[1] + p[2] * q[2]; };
function weatherAt(s, lat, lng) {
  if (s.t < wx.run - T.HOUR || s.t > wx.end || !wx.grids.t) return null;
  const [i] = forecastFrames(s.t), t = sample("t", i, lat, lng), c = sample("cloud", i, lat, lng), r = wx.grids.rain ? sample("rain", i, lat, lng) : 0, w = r > 0.1 && sample("snow", i, lat, lng) > 0.5;
  return `${s.temp(t)}, ${w ? "snow" : r > 0.1 ? "rain" : c > 80 ? "overcast" : c > 45 ? "cloudy" : c > 15 ? "some cloud" : "clear"}`;
}
export function nearest(lat, lng) {
  const all = want("cities.json");
  if (!all) return null;
  let best = null, d = Infinity;
  for (const c of all) { const x = (c[1] - lng + 540) % 360 - 180, q = (c[2] - lat) ** 2 + (x * Math.cos(lat * R)) ** 2; if (q < d) { d = q; best = c; } }
  return { name: best[0], lat: best[2], lng: best[1], km: Math.round(haversineKm(lat, lng, best[2], best[1])) };
}
// Where the Sun can stand overhead, by name: [name, lat, lng], nearest wins.
const UNDER = [["the North Pacific", 15, -170], ["the North Pacific", 15, 165], ["the North Pacific", 15, -140], ["the North Pacific", 14, -118], ["the South Pacific", -18, -140], ["the South Pacific", -18, -165], ["the South Pacific", -18, -112],
  ["the South Pacific", -18, -88], ["Fiji", -18, 178], ["the Coral Sea", -16, 155], ["Australia", -21, 122], ["Australia", -21, 134], ["Australia", -22, 145], ["Papua New Guinea", -6, 145], ["Indonesia", -3, 116], ["Borneo", 1, 113], ["the Philippine Sea", 16, 135], ["the Philippines", 13, 122],
  ["the South China Sea", 14, 114], ["Indochina", 16, 103], ["southern China", 24, 110], ["Taiwan", 23.5, 121], ["the Bay of Bengal", 14, 88], ["India", 20, 78], ["the Arabian Sea", 14, 64], ["Arabia", 21, 47], ["the Indian Ocean", -18, 80], ["the Indian Ocean", -18, 98], ["the Indian Ocean", -18, 62], ["the Indian Ocean", -2, 70], ["the Indian Ocean", -2, 88],
  ["Madagascar", -19, 47], ["Mozambique", -18, 37], ["southern Africa", -21, 24], ["the Congo", -2, 23], ["East Africa", 1, 37], ["the Horn of Africa", 8, 44], ["Sudan", 16, 30], ["the Sahara", 21, 14], ["the Sahara", 21, 0], ["the Sahara", 21, -8], ["West Africa", 11, -4], ["Nigeria", 9, 8], ["the Gulf of Guinea", 0, 1],
  ["the South Atlantic", -18, -5], ["the South Atlantic", -18, -22], ["the Atlantic", 2, -25], ["the North Atlantic", 17, -40], ["the North Atlantic", 18, -25], ["Brazil", -8, -42], ["Brazil", -14, -52], ["the Amazon", -4, -62], ["the Andes", -16, -70], ["Colombia", 4, -73], ["the Caribbean", 16, -73], ["the North Atlantic", 20, -58], ["Central America", 14, -87], ["Mexico", 21, -101], ["Hawaii", 20.5, -157]];
function under(lat, lng) {
  let best = "", d = Infinity;
  for (const [name, a, b] of UNDER) { const k = haversineKm(lat, lng, a, b); if (k < d) { d = k; best = name; } }
  return best;
}

// --- radar --------------------------------------------------------------------
export class Radar extends Planet {
  id = "radar"; title = "Radar"; least = 1.6;
  at = null; mode = null; temps = false; windy = false; playing = true; frame = 0; k = 0;
  keys = [["v", "radar or forecast"], ["p", "play"], ["c", "temperature"], ["w", "wind"], ["l", "labels"]];
  free(s) { return (this.at ??= { lat: s.place.lat, lng: s.place.lng, span: this.near(s) ? 5.2 : 12 }); }
  look(s) { return this.free(s); }
  near(s) { const { lat, lng } = s.place; return lat > 22 && lat < 53 && lng > -128 && lng < -62; }
  get shown() { return this.mode ?? "radar"; }
  moved(s) { this.mode = this.near(s) ? "radar" : "forecast"; const span = this.near(s) ? 5.2 : 12; if (this.at) this.flyTo(s.place.lat, s.place.lng, span); }
  tick(s, dt) {
    let live = this.flight(dt) || this.coast(s, dt);
    this.mode ??= this.near(s) ? "radar" : "forecast";
    if (this.mode === "radar" && this.playing && wx.radar.ready && !s.still) {
      const n = wx.radarTimes.length;
      this.k += dt;
      if (this.k > (this.frame === n - 1 ? 1300 : 170)) { this.k = 0; this.frame = (this.frame + 1) % n; live = true; }
      s.soon = Math.min(s.soon, 170);
    } else if (!this.playing || s.still) { if (wx.radar.ready && s.still) this.frame = wx.radarTimes.length - 1; }
    return live || this.windy;
  }
  stroke(put, g, cam, I) {
    put("coast", I.coast, g.fine ? 0.85 : 1);
    put("borders", I.neutral(0.4), 0.9);
    if (cam.span < 40) put("states", I.neutral(0.34), 0.75);
    if (cam.span < 16) put("lakes", I.coast, 0.45);
  }
  draw(g, s) {
    const { I } = g, cam = this.cam(g, s), d = g.dpr, radar = this.shown === "radar", inRange = s.t > wx.run - 3 * T.HOUR && s.t < wx.end;
    ink(I);
    const small = picture("earth-small.webp", { mip: true, repeat: true, first: [14, 26, 54, 255] });
    const fine = small.ready && g.full ? picture("earth.webp", { mip: true, repeat: true, first: [14, 26, 54, 255] }) : null;
    stage.field(g.r);
    const blank = [0, 0, 0];
    stage.shade(planet, { uC: [cam.cx * d, cam.cy * d], uR: cam.r * d, uGeo: cam.m, uSun: [1, 0, 0], uBg: c3(I.bg), uEarth: fine?.ready ? fine : small,
      uRelief: picture("relief.webp", { mip: true, repeat: true, grey: true, first: [128, 128, 128, 255] }), uRelief1: 0, uLights: picture("lights.webp", { mip: true, repeat: true, grey: true }), uInks: inks.cube,
      uSat: wx.sat, uCover: wx.cover, uRain: wx.rain, uSnow: wx.snow, uRadar: wx.radar, uTemp: wx.temp, uRainInk: inks.rain, uSnowInk: inks.snow, uTempInk: inks.temp,
      uNight: blank, uCloudDay: blank, uCloudNight: blank, uCity: blank, uAir: blank, uDusk: blank, uSea: c3(I.radarSea), uLand: c3(I.light ? I.bg : I.surface(0.035)),
      uSatAt: blank, uCoverAt: blank, uRainAt: forecastFrames(s.t), uRadarFrame: this.frame, uRadar1: radar && wx.radar.ready ? 1 : 0, uRain1: !radar && wx.rain.ready && inRange ? 1 : 0,
      uTemp1: this.temps && wx.temp.ready && inRange ? 1 : 0, uCloud: 0, uForecast: 0, uDaylight: 0, uRadarStyle: 1 });
    this.strokes(g, cam, I);
    if (this.windy) this.wind.draw(g, cam, s, s.dt, c3(I.neutral(0.85)));
    const tz = s.place.tz, at = radar ? wx.radarTimes?.[this.frame] : s.t;
    if (g.full || g.w > 200) {
      const last = radar && this.frame === (wx.radarTimes?.length ?? 0) - 1;
      const what = !wx.index ? "loading" : radar ? `${T.day3(tz, at)} ${T.time(tz, at)}${last ? " · latest" : ""}` : inRange ? `${T.day3(tz, at)} ${T.time(tz, at)} · forecast` : "the forecast has run out";
      const y = g.full ? 8 : 6;
      g.parts([...(g.full ? [[`${s.place.name}${s.place.region ? `, ${s.place.region}` : ""} `, I.text]] : []), [what, I.neutral(I.light ? 0.2 : 0.8)]], g.full ? 10 : 8, y, { halo: I.bg });
      g.hold(0, 0, g.w, y + 20);
    }
    if (g.full) {
      const credit = radar ? "Radar: NOAA MRMS" : "Forecast: NOAA GFS";
      g.text(g.w > 700 ? `${credit} · Coast: Natural Earth` : credit, 10, g.h - 22, I.neutral(I.light ? 0.25 : 0.7), { halo: I.bg });
      g.hold(0, g.h - 26, g.w, 26);
      if (radar && wx.radarTimes && g.w > 480) this.scrubber(g, I);
    }
    this.mark(g, cam, s, I, g.full);
    const ink2 = I.light ? I.text : I.neutral(0.94);
    if (this.labels && (g.full || g.w > 260)) this.cities(g, cam, I, g.full ? 22 : 5, () => ({ ink: ink2, halo: I.bg }));
    if (g.full && g.hover) {
      const p = cam.unproject(g.hover.x, g.hover.y);
      if (p) { const n = nearest(...p), w = weatherAt(s, ...p), c = [[n && n.km < 300 ? (n.km < 20 ? n.name : `${n.km} km from ${n.name}`) : `${place3(p[0])}, ${place3(p[1])}`]]; if (w) c.push([w, true]); g.chip(c, g.hover.x, g.hover.y); }
    }
  }
  scrubber(g, I) {
    const w = Math.min(260, g.w * 0.3), x = g.w - w - 16, y = g.h - 14, n = wx.radarTimes.length;
    g.box(x, y, w, 1, I.muted); g.c.fillStyle = `rgb(${I.yellow.join(" ")})`;
    g.c.beginPath(); g.c.arc(x + w * this.frame / (n - 1), y + 0.5, 4, 0, 7); g.c.fill();
  }
  click(g, s, x, y) {
    const w = Math.min(260, g.w * 0.3), x0 = g.w - w - 16;
    if (this.shown === "radar" && wx.radarTimes && y > g.h - 30 && x > x0 - 8) { this.playing = false; this.frame = Math.round(clamp((x - x0) / w) * (wx.radarTimes.length - 1)); return; }
    const p = this.cam(g, s).unproject(x, y); if (p) s.goTo(...p);
  }
  key(k) {
    if (k === "v") this.mode = this.shown === "radar" ? "forecast" : "radar"; else if (k === "p" && this.shown === "radar") this.playing = !this.playing; else if (k === "c") this.temps = !this.temps;
    else if (k === "w") this.windy = !this.windy; else if (k === "l") this.labels = !this.labels; else return false;
    return true;
  }
  states() { return { v: this.shown === "radar", p: this.playing, c: this.temps, w: this.windy, l: this.labels }; }
  summary(s) { return this.shown === "radar" ? `Radar around ${s.place.name}.` : `Rain and snow in the forecast around ${s.place.name}.`; }
}
