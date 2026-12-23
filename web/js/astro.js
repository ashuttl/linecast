// Where the Sun, the Moon and the planets are: src/linecast/astro/ephemeris.py
// and sky/planets.py in JavaScript, after Paul Schlyter and Meeus. Times are
// milliseconds since 1970, angles degrees unless a name says otherwise.
// web/test/check.mjs holds these to the Python, which they match to the last
// few bits. The Moon's libration and size are added here.

const R = Math.PI / 180, D = 180 / Math.PI;
const { sin, cos, tan, atan2, asin, acos, sqrt, hypot, floor, abs, max, min } = Math;
export const DAY = 864e5, HOUR = 36e5;
export const mod = (a, n) => ((a % n) + n) % n;
export const clamp = (v, a = 0, b = 1) => (v < a ? a : v > b ? b : v);

export const julian = (t) => t / DAY + 2440587.5;
const days = (t) => julian(t) - 2451543.5;
export const obliquity = (d) => (23.4393 - 3.563e-7 * d) * R;

const sunElements = (d) => [mod(282.9404 + 4.70935e-5 * d, 360) * R,
  mod(356.0470 + 0.9856002585 * d, 360) * R];

function equatorial(lon, lat, ob) {
  const x = cos(lat) * cos(lon), y = cos(lat) * sin(lon), z = sin(lat);
  const ye = y * cos(ob) - z * sin(ob), ze = y * sin(ob) + z * cos(ob);
  return [mod(atan2(ye, x) * D, 360), atan2(ze, hypot(x, ye)) * D];
}

/** The Sun's ecliptic longitude in radians and its distance in AU. */
export function sunEcliptic(t) {
  const d = days(t), [w, m] = sunElements(d), e = 0.016709 - 1.151e-9 * d;
  const E = m + e * sin(m) * (1 + e * cos(m));
  const x = cos(E) - e, y = sqrt(1 - e * e) * sin(E);
  return [atan2(y, x) + w, hypot(x, y)];
}
export const sunRaDec = (t) => equatorial(sunEcliptic(t)[0], 0, obliquity(days(t)));

/** The Moon's ecliptic longitude and latitude in radians, distance in Earth radii. */
export function moonEcliptic(t) {
  const d = days(t);
  const n = mod(125.1228 - 0.0529538083 * d, 360) * R, inc = 5.1454 * R;
  const w = mod(318.0634 + 0.1643573223 * d, 360) * R, a = 60.2666, e = 0.0549;
  const m = mod(115.3654 + 13.0649929509 * d, 360) * R;
  const E = m + e * sin(m) * (1 + e * cos(m));
  const xv = a * (cos(E) - e), yv = a * sqrt(1 - e * e) * sin(E);
  const v = atan2(yv, xv), r = hypot(xv, yv);
  const xh = r * (cos(n) * cos(v + w) - sin(n) * sin(v + w) * cos(inc));
  const yh = r * (sin(n) * cos(v + w) + cos(n) * sin(v + w) * cos(inc));
  const zh = r * sin(v + w) * sin(inc);
  let lon = atan2(yh, xh), lat = atan2(zh, hypot(xh, yh));
  const [sw, ms] = sunElements(d), L = n + w + m, D1 = L - (sw + ms), F = L - n, D2 = 2 * D1;
  lon += R * (-1.274 * sin(m - D2) + 0.658 * sin(D2) - 0.186 * sin(ms)
    - 0.059 * sin(2 * m - D2) - 0.057 * sin(ms + m - D2) + 0.053 * sin(m + D2)
    + 0.046 * sin(D2 - ms) + 0.041 * sin(m - ms) - 0.035 * sin(D1) - 0.031 * sin(ms + m)
    - 0.015 * sin(2 * F - D2) + 0.011 * sin(m - 4 * D1));
  lat += R * (-0.173 * sin(F - D2) - 0.055 * sin(m - D2 - F) - 0.046 * sin(m - D2 + F)
    + 0.033 * sin(F + D2) + 0.017 * sin(2 * m + F));
  // Schlyter's two distance terms, which the terminal leaves out: they are
  // most of what makes one full Moon larger than another.
  const dist = r - 0.58 * cos(m - D2) - 0.46 * cos(D2);
  return [lon, lat, r, dist];
}
export function moonRaDec(t) {
  const [lon, lat] = moonEcliptic(t);
  return equatorial(lon, lat, obliquity(days(t)));
}

export function gmst(t) {
  const jd = julian(t), T = (jd - 2451545) / 36525;
  return mod(280.46061837 + 360.98564736629 * (jd - 2451545) + 0.000387933 * T * T
    - T * T * T / 38710000, 360);
}
const hourAngle = (t, lng, ra) => mod(gmst(t) + lng - ra + 540, 360) - 180;

export function altAz(ra, dec, t, lat, lng) {
  const h = hourAngle(t, lng, ra) * R, p = lat * R, d = dec * R;
  const alt = asin(clamp(sin(p) * sin(d) + cos(p) * cos(d) * cos(h), -1, 1)) * D;
  const az = atan2(sin(h), cos(h) * sin(p) - tan(d) * cos(p));
  return [alt, mod(az * D + 180, 360)];
}
export const sunAltAz = (t, lat, lng) => altAz(...sunRaDec(t), t, lat, lng);
/** Where the Sun is overhead: latitude and longitude. */
export function subsolar(t) {
  const [ra, dec] = sunRaDec(t);
  return [dec, mod(ra - gmst(t) + 540, 360) - 180];
}
export function sublunar(t) {
  const [ra, dec] = moonRaDec(t);
  return [dec, mod(ra - gmst(t) + 540, 360) - 180];
}

export const MOON_RISE = 0.125, SUN_DOWN = 0.833, POINT_RISE = -34 / 60;
export function moonAltAz(t, lat, lng) {
  const [geo, az] = altAz(...moonRaDec(t), t, lat, lng);
  const parallax = asin(1 / moonEcliptic(t)[2]) * D;
  return { alt: geo - parallax * cos(geo * R), az, up: geo > MOON_RISE, geo };
}

export const phaseOf = (t) => mod((moonEcliptic(t)[0] - sunEcliptic(t)[0]) * D, 360) / 360;
export function moonLit(t) {
  const [a, b] = moonRaDec(t).map((x) => x * R), [c, d] = sunRaDec(t).map((x) => x * R);
  return (1 - clamp(sin(b) * sin(d) + cos(b) * cos(d) * cos(a - c), -1, 1)) / 2;
}
function positionAngle(ra, dec, ra2, dec2) {
  const d = (ra2 - ra) * R, a = dec * R, b = dec2 * R;
  return atan2(cos(b) * sin(d), sin(b) * cos(a) - cos(b) * sin(a) * cos(d)) * D;
}
export const moonLimb = (t) => positionAngle(...moonRaDec(t), ...sunRaDec(t));
export const moonAxisPlain = (t) =>
  positionAngle(...moonRaDec(t), 270, 90 - obliquity(days(t)) * D);
export function moonParallactic(t, lat, lng) {
  const [ra, dec] = moonRaDec(t), h = hourAngle(t, lng, ra) * R, d = dec * R;
  return atan2(sin(h), tan(lat * R) * cos(d) - sin(d) * cos(h)) * D;
}

/** Meeus ch. 53, the optical libration: the longitude and latitude of the
 *  point on the Moon that faces the Earth, and the bearing of its north pole. */
export function moonLibration(t) {
  const T = (julian(t) - 2451545) / 36525, I = 1.54242 * R;
  const F = mod(93.2720950 + 483202.0175233 * T, 360) * R;
  const node = mod(125.0445479 - 1934.1362891 * T, 360) * R;
  const [lon, lat] = moonEcliptic(t), W = lon - node;
  const A = atan2(sin(W) * cos(lat) * cos(I) - sin(lat) * sin(I), cos(W) * cos(lat));
  const l = mod((A - F) * D + 180, 360) - 180;
  const b = asin(-sin(W) * cos(lat) * sin(I) - sin(lat) * cos(I));
  const ob = obliquity(days(t)), ra = moonRaDec(t)[0] * R;
  const X = sin(I) * sin(node), Y = sin(I) * cos(node) * cos(ob) - cos(I) * sin(ob);
  const om = atan2(X, Y);
  const axis = asin(clamp(hypot(X, Y) * cos(ra - om) / cos(b), -1, 1)) * D;
  return { lng: l, lat: b * D, axis };
}

const phaseGap = (t, f) => mod(phaseOf(t) - f + 0.5, 1) - 0.5;
/** When the Moon next (or last) reaches fraction f of its cycle. */
export function nextPhase(t, f, back = false) {
  const s = back ? -1 : 1, step = 6 * HOUR * s;
  let a = t, ga = phaseGap(a, f);
  const wait = mod(back ? ga : -ga, 1) * 29.53058867;
  const skip = max(0, min(124, floor((wait - 3) * 4)));
  if (skip) { a += step * skip; ga = phaseGap(a, f); }
  for (let i = skip; i < 125; i++) {
    const b = a + step, gb = phaseGap(b, f);
    const hit = back ? gb < 0 && ga >= 0 : ga < 0 && gb >= 0;
    if (hit && abs(gb - ga) < 0.25) {
      let lo = back ? b : a, hi = back ? a : b;
      for (let k = 0; k < 28; k++) {
        const m = (lo + hi) / 2;
        if (phaseGap(m, f) < 0) lo = m; else hi = m;
      }
      return (lo + hi) / 2;
    }
    a = b; ga = gb;
  }
  return null;
}
export const PHASES = ["New moon", "Waxing crescent", "First quarter", "Waxing gibbous",
  "Full moon", "Waning gibbous", "Last quarter", "Waning crescent"];
/** The phase's name: the four principal phases hold for about a day. */
export function phaseName(t) {
  const p = phaseOf(t), w = 0.017;
  for (let i = 0; i < 4; i++) if (abs(mod(p - i / 4 + 0.5, 1) - 0.5) < w) return PHASES[i * 2];
  return PHASES[floor(p * 4) * 2 + 1];
}

function bisect(f, lo, hi, n = 18) {
  const a = f(lo) > 0;
  for (let i = 0; i < n; i++) { const m = (lo + hi) / 2; if (f(m) > 0 === a) lo = m; else hi = m; }
  return (lo + hi) / 2;
}
/** The Sun's transit nearest an instant around local noon. */
export function sunTransit(noon, lng) {
  let t = noon;
  for (let i = 0; i < 3; i++) t -= hourAngle(t, lng, sunRaDec(t)[0]) / 15 / 1.0027379 * HOUR;
  return t;
}
/** When the Sun is `down` degrees below the horizon either side of a noon. */
export function sunCrossing(noon, lat, lng, down, evening) {
  const top = sunTransit(noon, lng), f = (t) => sunAltAz(t, lat, lng)[0] + down;
  if (f(top) < 0) return null;
  const far = top + (evening ? 12 : -12) * HOUR;
  if (f(far) > 0) return null;
  return bisect(f, min(top, far), max(top, far));
}
/** {rise, set, noon, polar}: polar is "day" or "night" when it does neither. */
export function sunDay(noon, lat, lng) {
  const rise = sunCrossing(noon, lat, lng, SUN_DOWN, false);
  const set = sunCrossing(noon, lat, lng, SUN_DOWN, true);
  const top = sunTransit(noon, lng);
  if (rise === null || set === null) {
    const up = sunAltAz(top, lat, lng)[0] >= -SUN_DOWN;
    return { rise: null, set: null, noon: top, polar: up ? "day" : "night", length: up ? 24 : 0 };
  }
  return { rise, set, noon: top, polar: null, length: (set - rise) / HOUR };
}
/** The Moon's risings and settings between two instants: [{t, rise}]. */
export function moonEvents(from, to, lat, lng) {
  const f = (t) => altAz(...moonRaDec(t), t, lat, lng)[0] - MOON_RISE, out = [];
  let a = from, va = f(a);
  for (let b = from + 6e5; b <= to; b += 6e5) {
    const vb = f(b);
    if (va < 0 !== vb < 0) out.push({ t: bisect(f, a, b, 12), rise: vb > va });
    a = b; va = vb;
  }
  return out;
}

// --- equinoxes and solstices, Meeus ch. 27 ------------------------------
const JDE = [[2451623.80984, 365242.37404, 0.05169, -0.00411, -0.00057],
  [2451716.56767, 365241.62603, 0.00325, 0.00888, -0.00030],
  [2451810.21715, 365242.01767, -0.11575, 0.00337, 0.00078],
  [2451900.05952, 365242.74049, -0.06223, -0.00823, 0.00032]];
const TERMS = [485, 324.96, 1934.136, 203, 337.23, 32964.467, 199, 342.08, 20.186, 182, 27.85,
  445267.112, 156, 73.14, 45036.886, 136, 171.52, 22518.443, 77, 222.54, 65928.934, 74, 296.72,
  3034.906, 70, 243.58, 9037.513, 58, 119.81, 33718.147, 52, 297.17, 150.678, 50, 21.02, 2281.226,
  45, 247.54, 29929.562, 44, 325.15, 31555.956, 29, 60.93, 4443.417, 18, 155.12, 67555.328, 17,
  288.79, 4562.452, 16, 198.04, 62894.029, 14, 199.76, 31436.921, 12, 95.39, 14577.848, 12, 287.11,
  31931.756, 12, 320.81, 34777.259, 9, 227.73, 1222.114, 8, 15.45, 16859.074];
export function season(year, i) {
  const y = (year - 2000) / 1000, c = JDE[i];
  const j0 = c[0] + c[1] * y + c[2] * y * y + c[3] * y ** 3 + c[4] * y ** 4;
  const T = (j0 - 2451545) / 36525, w = (35999.373 * T - 2.47) * R;
  const dl = 1 + 0.0334 * cos(w) + 0.0007 * cos(2 * w);
  let s = 0;
  for (let k = 0; k < TERMS.length; k += 3) s += TERMS[k] * cos((TERMS[k + 1] + TERMS[k + 2] * T) * R);
  const u = (v) => 32 * ((v - 1820) / 100) ** 2, at = year + 0.21 + 0.25 * i;
  const lag = 69.2 + max(0, u(at) - u(2025));   // TT less UT, seconds
  return (j0 + 1e-5 * s / dl - 2440587.5) * DAY - lag * 1e3;
}
export const SEASONS = ["March equinox", "June solstice", "September equinox", "December solstice"];
export function nextSeason(t) {
  const y = new Date(t).getUTCFullYear();
  for (const yy of [y, y + 1]) for (let i = 0; i < 4; i++) {
    const at = season(yy, i);
    if (at > t) return { i, t: at };
  }
}
const FULL = ["Wolf", "Snow", "Worm", "Pink", "Flower", "Strawberry", "Buck", "Sturgeon", "Corn",
  "Hunter’s", "Beaver", "Cold"];
/** The Old Farmer's Almanac's name for a full moon; `month` is its local month. */
export function fullMoonName(t, month, sameMonthBefore, southern) {
  const eq = season(new Date(t).getUTCFullYear(), southern ? 0 : 2), d = (t - eq) / DAY, half = 14.765;
  if (abs(d) <= half) return "Harvest";
  if (d > half && d <= 3 * half) return "Hunter’s";
  if (sameMonthBefore) return "Blue";
  return southern ? "" : FULL[month - 1];
}

// --- the planets --------------------------------------------------------
const EL = {
  Mercury: [48.3313, 3.24587e-5, 7.0047, 5e-8, 29.1241, 1.01444e-5, 0.387098, 0, 0.205635, 5.59e-10, 168.6562, 4.0923344368],
  Venus: [76.6799, 2.4659e-5, 3.3946, 2.75e-8, 54.891, 1.38374e-5, 0.72333, 0, 0.006773, -1.302e-9, 48.0052, 1.6021302244],
  Mars: [49.5574, 2.11081e-5, 1.8497, -1.78e-8, 286.5016, 2.92961e-5, 1.523688, 0, 0.093405, 2.516e-9, 18.6021, 0.5240207766],
  Jupiter: [100.4542, 2.76854e-5, 1.303, -1.557e-7, 273.8777, 1.64505e-5, 5.20256, 0, 0.048498, 4.469e-9, 19.895, 0.0830853001],
  Saturn: [113.6634, 2.3898e-5, 2.4886, -1.081e-7, 339.3939, 2.97661e-5, 9.55475, 0, 0.055546, -9.499e-9, 316.967, 0.0334442282],
  Uranus: [74.0005, 1.3978e-5, 0.7733, 1.9e-8, 96.6612, 3.0565e-5, 19.18171, -1.55e-8, 0.047318, 7.45e-9, 142.5905, 0.011725806],
  Neptune: [131.7806, 3.0173e-5, 1.77, -2.55e-7, 272.8461, -6.027e-6, 30.05826, 3.313e-8, 0.008606, 2.15e-9, 260.2471, 0.005995147],
};
const MAG = { Mercury: [-0.36, 0.027, 2.2e-13, 6], Venus: [-4.34, 0.013, 4.2e-7, 3], Mars: [-1.51, 0.016, 0, 1],
  Jupiter: [-9.25, 0.014, 0, 1], Saturn: [-9, 0.044, 0, 1], Uranus: [-7.15, 0.001, 0, 1], Neptune: [-6.9, 0.001, 0, 1] };
export const PLANETS = Object.keys(EL);
const anomaly = (p, d) => mod(EL[p][10] + EL[p][11] * d, 360) * R;

export function planet(name, t) {
  const d = days(t), q = EL[name], v = (i) => q[i] + q[i + 1] * d;
  const N = v(0) * R, i = v(2) * R, w = v(4) * R, a = v(6), e = v(8), m = mod(v(10), 360) * R;
  let E = m + e * sin(m) * (1 + e * cos(m));
  for (let k = 0; k < 10; k++) { const s = (E - e * sin(E) - m) / (1 - e * cos(E)); E -= s; if (abs(s) < 1e-7) break; }
  const xv = a * (cos(E) - e), yv = a * sqrt(1 - e * e) * sin(E), r = hypot(xv, yv), u = atan2(yv, xv) + w;
  let lon = atan2(sin(N) * cos(u) + cos(N) * sin(u) * cos(i), cos(N) * cos(u) - sin(N) * sin(u) * cos(i));
  let lat = asin(sin(u) * sin(i));
  if (name === "Jupiter" || name === "Saturn" || name === "Uranus") {
    const J = anomaly("Jupiter", d), S = anomaly("Saturn", d), U = anomaly("Uranus", d);
    let dl = 0, db = 0;
    if (name === "Jupiter") dl = -0.332 * sin(2 * J - 5 * S - 67.6 * R) - 0.056 * sin(2 * J - 2 * S + 21 * R)
      + 0.042 * sin(3 * J - 5 * S + 21 * R) - 0.036 * sin(J - 2 * S) + 0.022 * cos(J - S)
      + 0.023 * sin(2 * J - 3 * S + 52 * R) - 0.016 * sin(J - 5 * S - 69 * R);
    else if (name === "Saturn") {
      dl = 0.812 * sin(2 * J - 5 * S - 67.6 * R) - 0.229 * cos(2 * J - 4 * S - 2 * R)
        + 0.119 * sin(J - 2 * S - 3 * R) + 0.046 * sin(2 * J - 6 * S - 69 * R) + 0.014 * sin(J - 3 * S + 32 * R);
      db = -0.02 * cos(2 * J - 4 * S - 2 * R) + 0.018 * sin(2 * J - 6 * S - 49 * R);
    } else dl = 0.04 * sin(S - 2 * U + 6 * R) + 0.035 * sin(S - 3 * U + 33 * R) - 0.015 * sin(J - U + 20 * R);
    lon += dl * R; lat += db * R;
  }
  const [sl, rs] = sunEcliptic(t);
  const xg = r * cos(lat) * cos(lon) + rs * cos(sl), yg = r * cos(lat) * sin(lon) + rs * sin(sl), zg = r * sin(lat);
  const dist = hypot(xg, yg, zg), ob = obliquity(d);
  const ye = yg * cos(ob) - zg * sin(ob), ze = yg * sin(ob) + zg * cos(ob);
  const fv = acos(clamp((r * r + dist * dist - rs * rs) / (2 * r * dist), -1, 1)) * D;
  const [M, c1, c2, pw] = MAG[name];
  let mag = M + 5 * Math.log10(r * dist) + c1 * fv + c2 * fv ** pw;
  if (name === "Saturn") {
    const gl = atan2(yg, xg), gb = atan2(zg, hypot(xg, yg)), ir = 28.06 * R, nr = (169.51 + 3.82e-5 * d) * R;
    const B = asin(clamp(sin(gb) * cos(ir) - cos(gb) * sin(ir) * sin(gl - nr), -1, 1));
    mag += -2.6 * sin(abs(B)) + 1.2 * sin(B) ** 2;
  }
  return { ra: mod(atan2(ye, xg) * D, 360), dec: atan2(ze, hypot(xg, ye)) * D, mag, dist };
}

// --- frames ---------------------------------------------------------------
// A matrix is nine numbers, row-major, as in the Python.
export const matMul = (a, b) => {
  const o = new Array(9);
  for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++)
    o[i * 3 + j] = a[i * 3] * b[j] + a[i * 3 + 1] * b[3 + j] + a[i * 3 + 2] * b[6 + j];
  return o;
};
export const matT = (a) => [a[0], a[3], a[6], a[1], a[4], a[7], a[2], a[5], a[8]];
export const matVec = (a, [x, y, z]) => [a[0] * x + a[1] * y + a[2] * z,
  a[3] * x + a[4] * y + a[5] * z, a[6] * x + a[7] * y + a[8] * z];
export const vecOf = (lng, lat) => {
  const a = lng * R, b = lat * R, c = cos(b);
  return [c * cos(a), c * sin(a), sin(b)];
};
export function precession(t) {
  const c = floor(julian(t) - 2451545) / 36525, s = R / 3600;
  const ze = (2306.2181 + (0.30188 + 0.017998 * c) * c) * c * s;
  const z = (2306.2181 + (1.09468 + 0.018203 * c) * c) * c * s;
  const th = (2004.3109 - (0.42665 + 0.041833 * c) * c) * c * s;
  const c1 = cos(ze), s1 = sin(ze), c2 = cos(z), s2 = sin(z), c3 = cos(th), s3 = sin(th);
  return [c1 * c3 * c2 - s1 * s2, -s1 * c3 * c2 - c1 * s2, -s3 * c2,
    c1 * c3 * s2 + s1 * c2, -s1 * c3 * s2 + c1 * c2, -s3 * s2, c1 * s3, -s1 * s3, c3];
}
/** Equator to horizon: x east, y north, z up. */
export function horizontal(lst, lat) {
  const L = lst * R, p = lat * R, cl = cos(L), sl = sin(L), cp = cos(p), sp = sin(p);
  return [-sl, cl, 0, -cl * sp, -sl * sp, cp, cl * cp, sl * cp, sp];
}
export const azAltVec = (az, alt) => {
  const c = cos(alt * R);
  return [c * sin(az * R), c * cos(az * R), sin(alt * R)];
};
export const azAltOf = ([e, n, u]) => [mod(atan2(e, n) * D, 360), asin(clamp(u, -1, 1)) * D];
export function camera(az, alt) {
  const ca = cos(az * R), sa = sin(az * R), cl = cos(alt * R), sl = sin(alt * R);
  return [ca, -sa, 0, -sa * sl, -ca * sl, cl, cl * sa, cl * ca, sl];
}
export function haversineKm(a, b, c, d) {
  const p = (c - a) * R / 2, l = (d - b) * R / 2;
  return 12742 * asin(sqrt(sin(p) ** 2 + cos(a * R) * cos(c * R) * sin(l) ** 2));
}
