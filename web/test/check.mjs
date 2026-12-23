// Holds the JavaScript to the Python it came from.
//   PYTHONPATH=src LINECAST_COLOR=truecolor python web/test/oracle.py "$(node web/test/check.mjs --theme)" > oracle.json
//   node web/test/check.mjs oracle.json
import { readFileSync } from "node:fs";
import * as A from "../js/astro.js";
import { Tide } from "../js/tide.js";
import { THEMES, makeInks } from "../js/theme.js";

const THEME = "Tokyo Night";
if (process.argv[2] === "--theme") {
  const c = THEMES[THEME].split(" ").map((s) => [0, 2, 4].map((i) => parseInt(s.slice(i, i + 2), 16)));
  console.log(JSON.stringify({ bg: c[0], fg: c[1], ansi: c.slice(2) }));
  process.exit();
}
const o = JSON.parse(readFileSync(process.argv[2]));
const worst = new Map();
const turn = (a, b) => Math.abs(A.mod(a - b + 180, 360) - 180);
const note = (k, e) => worst.set(k, Math.max(worst.get(k) ?? 0, Math.abs(e)));
for (const s of o.sky) {
  const { t, lat, lng } = s;
  const pair = (k, a, b) => { note(k, turn(a[0], b[0])); note(k, a[1] - b[1]); };
  pair("sun, degrees", A.sunRaDec(t), s.sun);
  pair("moon, degrees", A.moonRaDec(t), s.moon);
  note("sidereal time, degrees", turn(A.gmst(t), s.gmst));
  note("sun altitude, degrees", A.sunAltAz(t, lat, lng)[0] - s.sunAlt[0]);
  note("moon altitude, degrees", A.moonAltAz(t, lat, lng).alt - s.moonAlt[0]);
  note("moon phase, of a cycle", turn(A.phaseOf(t) * 360, s.phase * 360) / 360);
  note("moon lit, of the disc", A.moonLit(t) - s.lit);
  note("moon limb, degrees", turn(A.moonLimb(t), s.limb));
  note("moon axis, degrees (plain)", turn(A.moonAxisPlain(t), s.axis));
  note("moon axis, degrees (with libration, expected under 2)", turn(A.moonLibration(t).axis, s.axis));
  note("parallactic angle, degrees", turn(A.moonParallactic(t, lat, lng), s.par));
  note("subsolar point, degrees", turn(A.subsolar(t)[1], s.subsolar[1]));
  const f = A.matMul(A.horizontal(A.gmst(t) + lng, lat), A.precession(t));
  f.forEach((v, i) => note("catalogue frame", v - s.frame[i]));
  A.PLANETS.forEach((p, i) => {
    const g = A.planet(p, t), w = s.planets[i];
    note("planets, degrees", turn(g.ra, w[0])); note("planets, degrees", g.dec - w[1]);
    note("planets, magnitudes", g.mag - w[2]);
  });
}
for (const d of o.days) {
  const s = A.sunDay(d.noon, d.lat, 0);
  if (d.crosses !== (s.rise !== null)) note("DISAGREE on whether the sun sets", 1);
  if (d.crosses && s.rise) { note("sunrise, seconds", (s.rise - d.rise) / 1e3); note("sunset, seconds", (s.set - d.set) / 1e3); }
  const from = d.noon - 12 * A.HOUR, ev = A.moonEvents(from, from + A.DAY, d.lat, 0);
  for (const [k, rise] of [["moonrise", true], ["moonset", false]]) {
    const e = ev.find((x) => x.rise === rise);
    if (d[k] !== null && e) note(`${k}, seconds`, (e.t - d[k]) / 1e3);
    if ((d[k] === null) !== !e) note("DISAGREE on a moonrise or set", 1);
  }
}
for (const [t, nw, fl] of o.phases) {
  note("new moon, seconds", (A.nextPhase(t, 0) - nw) / 1e3);
  note("last full moon, seconds", (A.nextPhase(t, 0.5, true) - fl) / 1e3);
}
for (const [y, i, t] of o.seasons) note("equinox, seconds", (A.season(y, i) - t) / 1e3);
for (const s of o.tides) {
  const tide = new Tide(s.constants, s.z0);
  s.heights.forEach((h, k) => note("tide height, metres", tide.height(s.from + 7.7 * k * A.HOUR) - h));
  const turns = tide.turns(s.from, s.from + 3 * A.DAY);
  if (turns.length !== s.turns.length) note("DISAGREE on a tide's turns", 1);
  else turns.forEach((x, k) => { note("tide turn, seconds", (x.t - s.turns[k][0]) / 1e3); note("tide turn, metres", x.y - s.turns[k][1]); });
}
if (o.inks.near) {
  const I = makeInks(THEME), rgb = (k, a, b) => a.forEach((v, i) => note(k, Math.round(v) - b[i]));
  for (const k of ["near", "far", "zenith", "dial", "temp"]) I[k].forEach(([, c], i) => rgb(`${k} inks, of 255`, c, o.inks[k][i][1]));
  for (const k of ["star", "haze", "milky"]) rgb("sky inks, of 255", I[k], o.inks[k]);
  rgb("chart inks, of 255", I.chartNight, o.inks.chart[0]); rgb("chart inks, of 255", I.chartDay, o.inks.chart[1]);
  for (const [c, w] of o.inks.themed) rgb("map inks through the theme, of 255", I.themed(c), w);
}
let bad = 0;
for (const [k, e] of worst) {
  const limit = k.startsWith("DISAGREE") ? 0 : k.includes("expected under 2") ? 2 : k.includes("moonrise") || k.includes("moonset") ? 30
    : k.includes("seconds") ? 5 : k.includes("255") ? 1 : 1e-3;
  if (e > limit) bad++;
  console.log(`${e > limit ? "FAIL" : "ok  "} ${k}: ${e.toPrecision(3)}`);
}
process.exit(bad ? 1 : 0);
