// The planetarium: sky/scene.py, sky/view.py and sky/catalogue.py.
import { gl, stage, c3, Mesh } from "../gl.js";
import { sky as skyField, skyLines, starPoints } from "../shaders.js";
import { picture, want } from "../data.js";
import { stops, mix, lerp, lighten } from "../theme.js";
import * as A from "../astro.js";
import * as T from "../time.js";
import { moonUniforms } from "./moon.js";

const R = Math.PI / 180, D = 180 / Math.PI, { clamp, mod, matMul, matVec, matT } = A;
export const POINTS = ["N", "NE", "E", "SE", "S", "SW", "W", "NW"];
export const compass = (az) => POINTS[Math.round(mod(az, 360) / 45) % 8];
export const phaseOfSky = (alt) => alt >= -0.833 ? "daylight" : alt >= -6 ? "civil twilight" : alt >= -12 ? "nautical twilight" : alt >= -18 ? "astronomical twilight" : "night";
const LIMIT = [[-18, 6.5], [-15, 5.8], [-12, 4.6], [-9, 3.2], [-6, 1.6], [-3, -0.4], [0, -2.4], [5, -3.9], [90, -4.4]];
const line = (table, x) => { if (x <= table[0][0]) return table[0][1]; for (let i = 1; i < table.length; i++) if (x <= table[i][0]) { const [a, c] = table[i - 1], [b, d] = table[i]; return c + (d - c) * (x - a) / (b - a); } return table.at(-1)[1]; };
const PLANET_INK = { Mercury: [210, 210, 210], Venus: [255, 250, 225], Mars: [255, 150, 110], Jupiter: [255, 232, 195], Saturn: [240, 220, 160], Uranus: [175, 225, 225], Neptune: [155, 175, 255] };
const TINT = [[-0.3, [165, 188, 255]], [0.3, [255, 255, 255]], [0.8, [255, 238, 200]], [1.6, [255, 178, 112]]];
export const extinction = (alt) => { if (alt <= 0) return 3; const s = Math.sin(alt * R); return Math.min(3, 0.25 * (1 / (s + 0.025 * Math.exp(-11 * s)) - 1)); };

/** Where everything is at one moment, for one observer: scene.Scene. */
let kept = null;
export function scene(t, lat, lng) {
  if (kept && kept.t === t && kept.lat === lat && kept.lng === lng) return kept;
  const hor = A.horizontal(A.gmst(t) + lng, lat), S = { t, lat, lng, cat: matMul(hor, A.precession(t)) };
  [S.sunAlt, S.sunAz] = A.sunAltAz(t, lat, lng); S.sun = A.azAltVec(S.sunAz, S.sunAlt);
  S.moon = A.moonAltAz(t, lat, lng); S.moonVec = A.azAltVec(S.moon.az, S.moon.alt); S.lit = A.moonLit(t);
  S.planets = A.PLANETS.map((name) => { const p = A.planet(name, t), [alt, az] = A.altAz(p.ra, p.dec, t, lat, lng); return { name, alt, az, mag: p.mag, vec: A.azAltVec(az, alt) }; }).sort((a, b) => a.mag - b.mag);
  S.eye = line(LIMIT, S.sunAlt); S.dark = clamp((-S.sunAlt - 12) / 6);
  return (kept = S);
}

// --- the catalogues -----------------------------------------------------------
function unpack(b64) {
  const s = atob(b64), n = s.length / 8, u = new Uint8Array(s.length);
  for (let i = 0; i < s.length; i++) u[i] = s.charCodeAt(i);
  const v = new DataView(u.buffer), xyz = new Float32Array(n * 3), mag = new Float32Array(n), bv = new Float32Array(n);
  for (let i = 0; i < n; i++) {
    for (let k = 0; k < 3; k++) xyz[i * 3 + k] = v.getInt16(i * 8 + k * 2, true) / 32767;
    mag[i] = v.getInt8(i * 8 + 6) / 10; bv[i] = v.getInt8(i * 8 + 7) / 50;
  }
  return { n, xyz, mag, bv };
}
const sets = {};
const starSet = (file) => sets[file] ??= (() => { const j = want(file); return j ? unpack(j.stars) : undefined; })();
const hund = ([ra, dec]) => A.vecOf(ra / 100, dec / 100);
const figs = new Map();
/** A tradition's figures, names and star names, or the IAU's for null. */
export function culture(id) {
  if (figs.has(id)) return figs.get(id);
  const sky = want("sky.json"), all = id ? want("cultures.json") : null;
  if (!sky || (id && !all)) return null;
  const c = id ? all[id] : null, out = { id, title: c?.title ?? "IAU", region: c?.region ?? "", license: c?.license ?? "" };
  const list = c ? c.figures.map(([name, other, at, lines]) => ({ name, other, at: hund(at), lines })) : sky.constellations.map(([, name, at, lines]) => ({ name, other: "", at: hund(at), lines }));
  out.figures = list; out.stars = new Map();
  if (!c || c.fallback) for (const k in sky.names) if (sky.names[k][0]) out.stars.set(+k, sky.names[k][0]);
  if (c) for (const k in c.stars) out.stars.set(+k, c.stars[k]);
  const v = [];
  for (const f of list) for (const l of f.lines) for (let i = 1; i < l.length; i++) {
    const a = hund(l[i - 1]), b = hund(l[i]), n = Math.max(1, Math.ceil(Math.acos(clamp(a[0] * b[0] + a[1] * b[1] + a[2] * b[2], -1, 1)) * D / 2.5));
    let p = a;
    for (let k = 1; k <= n; k++) { const q = mix(a, b, k / n), h = Math.hypot(...q), e = q.map((x) => x / h); v.push(...p, ...e); p = e; }
    f.ends = [...(f.ends ?? []), a, b];
  }
  out.mesh = new Mesh([3], new Float32Array(v));
  figs.set(id, out);
  return out;
}
export const cultures = () => { const c = want("cultures.json"); return c ? Object.entries(c).map(([id, v]) => [id, v.title, v.region]).sort((a, b) => a[1].localeCompare(b[1])) : []; };

export function lensFor(w, h, az, alt, fov, cx = w / 2, cy = h / 2) {
  const f = Math.max(w, h) / (4 * Math.tan(fov * R / 4)), cam = A.camera(az, alt);
  return { cam, f, cx, cy, project([x, y, z]) { if (z < -0.82) return null; const k = 2 * f / (1 + z); return [cx + x * k, cy - y * k]; },
    see(v) { return this.project(matVec(cam, v)); },
    unproject(x, y) { const u = (x - cx) / (2 * f), v = (cy - y) / (2 * f), q = u * u + v * v, d = 1 + q; return matVec(matT(cam), [2 * u / d, 2 * v / d, (1 - q) / d]); } };
}

const cloud = {};
/** The stars through a lens: points of light on the fine picture, the
 *  terminal's · + ✦ ✱ on the coarse. Returns those drawn, brightest first. */
export function drawStars(g, S, lens, limit, { deep = false, key = "sky", clear = null, dim = 1, all = false } = {}) {
  const I = g.I, m = matMul(lens.cam, S.cat), u = lens.cam, out = [], pts = [], lists = [starSet("stars.json")];
  if (deep) lists.push(starSet("stars-deep.json"));
  const { f, cx, cy } = lens, floor = Math.sin(-0.5667 * R), cells = new Set(), reach = Math.cos(Math.min(Math.PI, 2 * Math.atan(Math.hypot(g.w, g.h) / (4 * f)) + 0.02));
  const fade = !all && S.eye < limit + 0.7 ? 0.5 : 0;
  lists.forEach((set, which) => {
    if (!set) return;
    const { xyz, mag, bv, n } = set;
    for (let i = 0; i < n; i++) {
      if (mag[i] > limit + fade) break;
      const x = xyz[i * 3], y = xyz[i * 3 + 1], z = xyz[i * 3 + 2], vz = m[6] * x + m[7] * y + m[8] * z;
      if (vz < reach || vz < -0.82) continue;
      const vx = m[0] * x + m[1] * y + m[2] * z, vy = m[3] * x + m[4] * y + m[5] * z, up = u[2] * vx + u[5] * vy + u[8] * vz;
      if (!all && up <= floor) continue;
      const k = 2 * f / (1 + vz), sx = cx + vx * k, sy = cy - vy * k;
      if (sx < 0 || sy < 0 || sx > g.w || sy > g.h || clear?.(sx, sy)) continue;
      const alt = Math.asin(Math.min(1, up)) * D, above = limit - mag[i] - (all ? 0 : extinction(alt));
      if (above < -fade) continue;
      const s = { i: which ? -1 - i : i, x: sx, y: sy, alt, mag: mag[i], bv: bv[i], above };
      out.push(s);
      if (!g.coarse) {
        const b = clamp(0.36 + above * 0.2, 0.12, 1) * dim, tint = mix(I.light ? [255, 255, 255] : I.starBright, stops(TINT, bv[i]), clamp(0.25 + above * 0.17, 0.25, 0.9));
        pts.push(sx * g.dpr, sy * g.dpr, g.dpr * (2.1 + Math.max(0, above) ** 1.12 * 1.2) + 0.5, tint[0] / 255, tint[1] / 255, tint[2] / 255, b);
      }
    }
  });
  if (!g.coarse) {
    if (pts.length) {
      const mesh = (cloud[key] ??= new Mesh([3, 4], null, true));
      mesh.set(new Float32Array(pts));
      stage.field(g.r); starPoints.use({ uBox: [g.w * g.dpr, g.h * g.dpr, 0, 0] }); mesh.draw(gl.POINTS);
    }
    return out;
  }
  for (const s of out) {
    const c = Math.floor(s.x / 8), r = Math.floor(s.y / 16), id = c * 4096 + r;
    if (cells.has(id)) continue;
    cells.add(id);
    const [ch, tone, bold] = s.above < 1 ? ["·", 0] : s.above < 2 ? ["·", 0.45] : s.above < 3 ? ["+", 0.65] : s.above < 4.3 ? ["✦", 0.85, true] : ["✱", 1, true];
    let ink = tone <= 0.5 ? lerp(I.starDim, I.star, tone * 2) : lerp(I.star, I.starBright, (tone - 0.5) * 2);
    if (tone > 0.4) ink = lerp(ink, stops(TINT, s.bv), 0.35 * tone);
    s.cell = [c * 8, r * 16]; s.glyph = [ch, ink, bold];
  }
  return out;
}

export class Sky {
  id = "sky"; title = "Sky"; view = null; level = 2; tradition = null; vel = [0, 0]; fly = null; hits = [];
  keys = [["c", "figures"], ["t", "traditions"], ["m", "face the Moon"], ["9", "look up"], ["1–8", "compass"]];
  look(s) {
    if (this.view) return this.view;
    // scene.default_view: the Moon if it is up, else the brightest planet
    // in a dark sky, else south
    const S = scene(s.t, s.place.lat, s.place.lng);
    let az = s.place.lat >= 0 ? 180 : 0, up = null;
    if (S.moon.alt > 5) { az = S.moon.az; up = S.moon.alt; } else if (S.dark > 0.3) { const p = S.planets.find((q) => q.alt > 8 && q.mag < 1.5); if (p) { az = p.az; up = p.alt; } }
    // and into the light when it is rising or setting
    if (Math.abs(S.sunAlt + 1.5) < 8.5) { az = S.sunAz; up = null; }
    // the horizon just above the bottom edge, tilted up only as far as keeps
    // the thing faced in the picture
    const fov = 116, half = this.half ?? 40, low = Math.max(12, half - 9), alt = up !== null ? Math.max(low, Math.min(60, up - half * 0.88)) : low;
    return (this.view = { az, alt, fov });
  }
  moved() { this.view = null; }
  lens(g, s) { this.long = Math.max(g.w, g.h) / Math.min(g.w, g.h - 40); this.half = 2 * Math.atan(g.h * Math.tan(116 * R / 4) / Math.max(g.w, g.h)) * D; const v = this.look(s); return lensFor(g.w, g.h, v.az, v.alt, v.fov); }
  tick(s, dt) {
    if (this.fly) {
      const f = this.fly, v = this.view; f.k = Math.min(1, f.k + dt / 1100);
      const e = f.k < 0.5 ? 4 * f.k ** 3 : 1 - (-2 * f.k + 2) ** 3 / 2;
      v.az = mod(f.a.az + f.turn * e, 360); v.alt = f.a.alt + (f.b.alt - f.a.alt) * e; v.fov = f.a.fov * (f.b.fov / f.a.fov) ** e + Math.sin(Math.PI * e) * f.hop;
      if (f.k >= 1) this.fly = null;
      return true;
    }
    if (this.held || Math.hypot(...this.vel) < 0.002 || !this.view) return false;
    this.turn(this.vel[0] * dt, this.vel[1] * dt);
    const k = Math.exp(-dt / 380); this.vel = this.vel.map((x) => x * k);
    return true;
  }
  turn(az, alt) { const v = this.view; v.az = mod(v.az + az, 360); v.alt = clamp(v.alt + alt, -5, 90); }
  face(az, alt, fov = null) {
    const a = { ...this.view }, b = { az, alt: clamp(alt, 2, 90), fov: fov ?? a.fov }, turn = mod(az - a.az + 180, 360) - 180;
    this.vel = [0, 0]; this.fly = { a, b, turn, k: 0, hop: Math.max(0, Math.min(40, Math.abs(turn) / 3) - a.fov / 6) };
  }
  drag(g, s, e) {
    if (e.phase === "start") { this.look(s); this.held = true; this.fly = null; this.vel = [0, 0]; }
    const l = this.lens(g, s), k = D / (2 * l.f) * 1.0, q = Math.max(0.2, Math.cos(this.view.alt * R));
    this.turn(-e.dx * k * 2 / (q * 1) / 1, e.dy * k * 2);
    if (e.phase === "end") { this.held = false; this.vel = e.still ? [0, 0] : [-e.vx * k * 2 / q, e.vy * k * 2]; }
  }
  zoom(g, s, f) { const v = this.look(s); this.fly = null; v.fov = clamp(v.fov * f, 6, 268); }
  draw(g, s) {
    const { I } = g, S = scene(s.t, s.place.lat, s.place.lng), v = this.look(s), lens = this.lens(g, s), d = g.dpr, sa = S.sunAlt, lit = sa > -18;
    const near = stops(I.near, sa), far = stops(I.far, sa), least = g.coarse ? 8 : g.full ? 5 : 4;
    const sunAt = sa > -3 ? lens.see(S.sun) : null, moonAt = S.moon.alt > -1 ? lens.see(S.moonVec) : null;
    const sr = Math.max(least, lens.f * Math.tan(0.267 * R) * 2), mr = Math.max(least * 1.25, lens.f * Math.tan(0.26 * R) * 2);
    const M = moonUniforms(S.t, s.place, I, moonAt ? upAngle(lens, S.moonVec) : 0);
    stage.field(g.r);
    stage.shade(skyField, { ...M, uC: [lens.cx * d, lens.cy * d], uF: lens.f * d, uCam: lens.cam, uCat: S.cat, uMilk: picture("milkyway.webp", { grey: true, repeat: true }),
      uZenith: c3(stops(I.zenith, sa)), uNear: c3(near), uFar: c3(far), uNightInk: c3(I.night), uHaze: c3(I.haze), uGroundInk: c3(I.ground), uMilky: c3(I.milky), uSunGlow: c3(I.sunGlow),
      uSunVec: S.sun, uMoonVec: S.moonVec, uAir4: [8 + 40 * clamp((sa + 12) / 16), lit ? clamp((sa + 18) / 18) : 0, 1 - clamp((sa + 18) / 12), S.dark],
      uSunAz: [Math.sin(S.sunAz * R), Math.cos(S.sunAz * R)], uSunAt: sunAt ? [sunAt[0] * d, sunAt[1] * d, sr * d] : [0, 0, 0],
      uMoonAt: moonAt ? [moonAt[0] * d, moonAt[1] * d, mr * d] : [0, 0, 1], uMoonOn: moonAt ? 1 : 0, uMoonHalo: (0.1 + 0.26 * S.lit) * S.dark, uMoonGlow: c3(I.moonGlow),
      uMoonUp: [0, 0, 1 - S.dark, clamp((sa + 3) / 6)], uMoonLit: c3(lerp([253, 253, 255], I.moonLit, S.dark)), uMoonNight: c3(lerp(stops(I.zenith, sa), I.moonNight, S.dark)),
      uContrast: 0.35 + 0.65 * S.dark, uShine: 0.2 * (1 - S.lit) * S.dark, uMoonDusk: 0.4 * (1 - S.dark) });
    // figures, under everything with a name
    const cul = culture(this.tradition), hover = (this.hits = []);
    if (cul && this.level && S.dark > 0.05) {
      stage.lines(g.r);
      skyLines.use({ uCat: S.cat, uCam: lens.cam, uC: [lens.cx, lens.cy], uF: lens.f, uBox: g.box4, uInk: [...c3(I.figureName), (g.fine ? 0.62 : 0.72) * S.dark] });
      cul.mesh.draw(gl.LINES);
    }
    const gain = Math.max(0, 5 * Math.log10(60 / Math.max(v.fov, 6))) * S.dark, share = clamp(g.w * g.h / 5e5, 0.1, 1);
    const eye = S.eye + gain, wide = clamp((v.fov - 60) / 120), limit = Math.min(eye, g.fine ? 6.5 + gain - (1 - share) * 1.5 : 5.7 - wide * 0.9 - (1 - share) * 1.3 + gain);
    const stars = drawStars(g, S, lens, limit, { deep: gain > 0.2, clear: (x, y) => moonAt && Math.hypot(x - moonAt[0], y - moonAt[1]) < mr + 1 });
    if (sunAt && sa > -0.9) hover.push({ x: sunAt[0], y: sunAt[1], r: sr, name: "Sun", detail: phaseOfSky(sa), alt: sa, az: S.sunAz });
    if (moonAt && S.moon.up) hover.push({ x: moonAt[0], y: moonAt[1], r: mr, name: "Moon", detail: `${A.phaseName(S.t)}, ${Math.round(S.lit * 100)}% lit`, alt: S.moon.alt, az: S.moon.az });
    if (sunAt) g.hold(sunAt[0] - sr, sunAt[1] - sr, sr * 2, sr * 2);
    if (moonAt) g.hold(moonAt[0] - mr, moonAt[1] - mr, mr * 2, mr * 2);
    if (g.full) { g.hold(0, g.h - 26, g.w, 26); }
    this.planets(g, S, lens, eye, limit, hover);
    for (const st of stars) if (st.above >= 3 && st.glyph && g.claim(...st.cell, 8, 16, 0)) g.text(st.glyph[0], ...st.cell, st.glyph[1], { bold: st.glyph[2] });
    // by day a name is inked against the blue
    const lit2 = stops(I.zenith, sa), day = S.dark < 0.2 && sa > -9 ? g.over(mix(lit2, far, 0.4)) : null;
    const names = g.full || g.w > 260;
    this.compass(g, lens, S, near, far);
    if (names) {
      for (const p of this.named ?? []) this.beside(g, p.x, p.y, p.name, day ?? p.ink);
      const label = 3.3 - 1.1 * Math.log2(Math.max(v.fov, 1) / 20) - (g.full ? 0 : 0.6);
      if (cul) for (const st of stars) { if (st.mag > label) break; const n = st.i >= 0 && cul.stars.get(st.i); if (n) this.beside(g, st.x, st.y, n, day ?? lerp(I.night, I.label, clamp(0.35 + S.dark * 0.6))); }
      if (S.dark > 0) this.objects(g, S, lens, eye, v.fov, hover);
      if (this.level > 1 && cul && S.dark > 0.25) this.figureNames(g, S, lens, cul);
    }
    for (const st of stars) if (st.above < 3 && st.glyph && g.claim(...st.cell, 8, 16, 0)) g.text(st.glyph[0], ...st.cell, st.glyph[1]);
    if (g.hover && cul) for (const st of stars) hover.push({ x: st.x, y: st.y, r: 2, star: st });
    if (g.full) this.status(g, s, S, v, cul);
    if (g.full && g.hover && !s.dragging) this.chip(g, S, lens, cul);
  }
  planets(g, S, lens, eye, limit, hover) {
    const { I } = g, pts = []; this.named = [];
    for (const p of S.planets) {
      if (p.alt <= A.POINT_RISE) continue;
      const fade = clamp(eye + 0.8 - p.mag - extinction(p.alt));
      if (fade <= 0 || p.mag > limit + 0.8) continue;
      const at = lens.see(p.vec);
      if (!at || at[0] < 0 || at[1] < 0 || at[0] > g.w || at[1] > g.h) continue;
      const ink = PLANET_INK[p.name], [x, y] = at;
      if (g.coarse) { const c = [Math.floor(x / 8) * 8, Math.floor(y / 16) * 16]; if (g.claim(...c, 8, 16, 0)) g.text("●", ...c, ink, { alpha: fade }); }
      else { pts.push(x * g.dpr, y * g.dpr, g.dpr * (6.5 + clamp(2.5 - p.mag, 0, 7) * 1.9), ink[0] / 255, ink[1] / 255, ink[2] / 255, fade); g.hold(x - 4, y - 4, 8, 8); }
      this.named.push({ x, y, name: p.name, ink: lerp(I.night, I.label, 0.4 + 0.6 * fade) });
      hover.push({ x, y, r: 4, name: p.name, detail: `magnitude ${p.mag >= 0 ? "+" : "−"}${Math.abs(p.mag).toFixed(1)}`, alt: p.alt, az: p.az });
    }
    if (pts.length) { const m = (cloud.planets ??= new Mesh([3, 4], null, true)); m.set(new Float32Array(pts)); stage.field(g.r); starPoints.use({ uBox: [g.w * g.dpr, g.h * g.dpr, 0, 0] }); m.draw(gl.POINTS); }
  }
  beside(g, x, y, name, ink) {
    const w = g.width(name);
    if (g.claim(x + 9, y - 8, w)) g.text(name, x + 9, y - 8, ink); else if (g.claim(x - 9 - w, y - 8, w)) g.text(name, x - 9 - w, y - 8, ink);
  }
  objects(g, S, lens, eye, fov, hover) {
    const sky = want("sky.json"), { I } = g;
    if (!sky || !g.full) return;
    for (const [id, name, ra, dec, mag, type, size] of sky.objects) {
      const v = matVec(S.cat, A.vecOf(ra, dec)), alt = Math.asin(clamp(v[2], -1, 1)) * D;
      if (alt <= 0) continue;
      const k = S.dark * clamp((eye - mag - extinction(alt) - 0.7) / 2) * Math.min(1, alt / 12);
      if (k <= 0) continue;
      const p = lens.see(v);
      if (!p || p[0] < 0 || p[1] < 0 || p[0] > g.w || p[1] > g.h) continue;
      const r = Math.max(3, Math.sqrt(size[0] * size[1]) / 120 * R * lens.f * 2), c = g.c;
      if (type !== "oc") { const q = c.createRadialGradient(p[0], p[1], 0, p[0], p[1], r * 1.4); q.addColorStop(0, `rgb(${I.star.join(" ")} / ${0.42 * k})`); q.addColorStop(1, `rgb(${I.star.join(" ")} / 0)`); c.fillStyle = q; c.fillRect(p[0] - r * 1.4, p[1] - r * 1.4, r * 2.8, r * 2.8); }
      hover.push({ x: p[0], y: p[1], r: Math.min(40, r), name, detail: `${id}, magnitude ${mag.toFixed(1)}`, alt, az: A.azAltOf(v)[0], faint: true });
      if (k > 0.15 && (fov <= 60 || mag <= 4.5)) this.beside(g, p[0], p[1], fov <= 60 ? name : id, lerp(I.night, I.label, 0.65 * k + 0.2));
    }
  }
  figureNames(g, S, lens, cul) {
    const m = matMul(lens.cam, S.cat);
    for (const f of cul.figures) {
      if (!f.ends) continue;
      const at = matVec(m, f.at), p = at[2] > 0 && lens.project(at);
      if (!p || matVec(S.cat, f.at)[2] < 0.02) continue;
      let spread = 0;
      for (const e of f.ends) { const q = lens.project(matVec(m, e)); if (q) spread = Math.max(spread, Math.hypot(q[0] - p[0], q[1] - p[1])); }
      if (spread < (g.full ? 60 : 70)) continue;
      const w = g.width(f.name);
      if (g.claim(p[0] - w / 2, p[1] - 8, w)) g.text(f.name, p[0], p[1] - 8, lerp(g.I.night, g.I.figureName, 0.9 * S.dark), { centre: true });
    }
  }
  compass(g, lens, S, near, far) {
    const { I } = g, ground = S.sunAlt > -18 ? mix(I.ground, mix(far, near, 0.5).map((c) => c * 0.4), clamp((S.sunAlt + 18) / 18)) : I.ground;
    const marks = POINTS.map((p, i) => [p, i * 45, i % 2 === 0]).sort((a, b) => b[2] - a[2]);
    for (const [label, az, bold] of marks) {
      const p = lens.see(A.azAltVec(az, 0));
      if (!p || (p[1] < -8 && this.view.fov < 150)) continue;
      const y = clamp(p[1] + 5, 0, g.h - (g.full ? 42 : 18)), w = label.length * 8;
      if (g.claim(p[0] - w / 2, y, w, 16, 8)) g.text(label, p[0], y, lighten(ground, 0.5), { centre: true, bold });
    }
  }
  status(g, s, S, v, cul) {
    const { I } = g, y = g.h - 22, up = [];
    if (S.moon.up) up.push(`Moon ${Math.round(S.lit * 100)}% ${compass(S.moon.az)}`);
    for (const p of S.planets) if (p.alt > A.POINT_RISE && p.mag + extinction(p.alt) <= S.eye - 1) up.push(`${p.name} ${p.alt > 80 ? "overhead" : compass(p.az)}`);
    const ground = [0, 0, 0], opts = { halo: I.night };
    g.text(`${v.alt >= 75 ? "overhead" : `facing ${compass(v.az)}`} · ${v.fov.toFixed(0)}° wide${this.tradition && cul ? ` · ${cul.title}` : ""}`, 10, y, I.skyText, opts);
    let right = [phaseOfSky(S.sunAlt), ...up];
    while (right.length > 1 && right.join(" · ").length * 8 > g.w * 0.62) right.pop();
    if (g.w > 520) g.text(right.join(" · "), g.w - 10, y, I.skyText, { ...opts, right: true });
  }
  chip(g, S, lens, cul) {
    const { x, y } = g.hover;
    let best = null, d = 16;
    for (const h of this.hits) { const q = Math.max(0, Math.hypot(h.x - x, h.y - y) - h.r) + (h.star ? 2 + Math.max(0, h.star.mag) * 0.6 : h.faint ? 5 : 0); if (q < d) { d = q; best = h; } }
    if (!best) return;
    if (best.star) {
      const s = best.star, sky = want("sky.json"), iau = s.i >= 0 ? sky.names[s.i] : null, own = s.i >= 0 ? cul.stars.get(s.i) : null, [az] = A.azAltOf(lens.unproject(s.x, s.y));
      const title = own || iau?.[0] || iau?.[1] || "Star", extra = [iau?.[0] && iau[0] !== title ? iau[0] : "", iau?.[1] && iau[1] !== title ? iau[1] : "", `magnitude ${s.mag.toFixed(1)}`].filter(Boolean);
      best = { ...best, name: title, detail: extra.join(" · "), alt: s.alt, az };
    }
    g.chip([[best.name], [best.detail, true], [`${Math.max(0, best.alt).toFixed(0)}° up · ${compass(best.az)}`, true]], x, y);
  }
  click() {}
  key(k, s) {
    this.look(s);
    if (k === "c") this.level = (this.level + 1) % 3; else if (k === "t") s.openTraditions();
    else if (k === "m") { const S = scene(s.t, s.place.lat, s.place.lng); this.face(S.moon.az, S.moon.alt); } else if (k === "9") this.face(this.view.az, 90, Math.min(268, 4 * D * Math.atan(1.04 * (this.long ?? 1))));
    else if (k >= "1" && k <= "8") this.face((+k - 1) * 45, 27, Math.min(this.view.fov, 110)); else return false;
    return true;
  }
  states() { return { c: this.level > 0, t: !!this.tradition }; }
  summary(s) { const S = scene(s.t, s.place.lat, s.place.lng), up = S.planets.filter((p) => p.alt > 0 && p.mag < 2).map((p) => `${p.name} ${compass(p.az)}`); return `The sky over ${s.place.name}: ${phaseOfSky(S.sunAlt)}${up.length ? `, with ${up.join(", ")}` : ""}.`; }
  /** Things in the sky whose name begins with, or holds, what was typed. */
  find(q) {
    const sky = want("sky.json"), set = starSet("stars.json"), out = [], n = q.toLowerCase(), hit = (t) => { const l = t.toLowerCase(); return l.startsWith(n) ? 0 : l.includes(n) ? 1 : -1; };
    const add = (name, kind, at, fov) => { const h = hit(name); if (h >= 0) out.push({ name, kind, at, fov, h }); };
    for (const p of A.PLANETS) add(p, "planet", (S) => S.planets.find((x) => x.name === p).vec, 60);
    add("Moon", "moon", (S) => S.moonVec, 60); add("Sun", "sun", (S) => S.sun, 90);
    if (!sky || !set) return out;
    for (const k in sky.names) if (sky.names[k][0]) add(sky.names[k][0], `star, ${sky.names[k][1]}`, (S) => matVec(S.cat, [...set.xyz.slice(k * 3, k * 3 + 3)]), 50);
    for (const [, name, at] of sky.constellations) add(name, "constellation", (S) => matVec(S.cat, hund(at)), 60);
    for (const [id, name, ra, dec] of sky.objects) { const h = Math.max(hit(name), hit(id) === 0 && id.toLowerCase() === n ? 2 : -1); if (h >= 0) out.push({ name: name === id ? id : `${name} (${id})`, kind: "deep sky", at: (S) => matVec(S.cat, A.vecOf(ra, dec)), fov: 20, h: h === 2 ? 0 : h }); }
    return out.sort((a, b) => a.h - b.h);
  }
  go(s, hit) {
    const S = scene(s.t, s.place.lat, s.place.lng), [az, alt] = A.azAltOf(hit.at(S));
    this.look(s);
    if (alt < 0) {
      // not up: play on to the next hour it is
      for (let t = s.t; t < s.t + 36 * T.HOUR; t += 6e5) { const q = scene(t, s.place.lat, s.place.lng), a = A.azAltOf(hit.at(q)); if (a[1] > 12) { s.setTime(t); s.say(`${hit.name} is below the horizon now. It is up at ${T.time(s.place.tz, t)} ${T.day3(s.place.tz, t)}.`); this.face(a[0], a[1], hit.fov); return; } }
      s.say(`${hit.name} never rises at ${s.place.name}.`); return;
    }
    this.face(az, alt, hit.fov);
  }
}
/** The screen bearing of straight up at a point of the sky, 0 up, 90 right. */
export function upAngle(lens, v) {
  const [az, alt] = A.azAltOf(v), a = lens.see(v), b = lens.see(A.azAltVec(az, Math.min(89.9, alt + 0.5)));
  return a && b ? Math.atan2(b[0] - a[0], -(b[1] - a[1])) * D : 0;
}
