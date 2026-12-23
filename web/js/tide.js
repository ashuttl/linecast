// The tide machine: src/linecast/tides/harmonic.py in JavaScript. A tide is a
// sum of cosines at the speeds of the Moon and Sun, and a gauge's constants
// say how much of each it feels and how late.

const R = Math.PI / 180, HPC = 36525 * 24, DAY = 864e5;
const { sin, cos, tan, atan, asin, acos, sqrt, floor, abs } = Math;
const { ceil } = Math;

// name: [T, s, h, p, p1, phase], then nodal factors to their powers
const C = {
  SA: [0, 0, 1, 0, 0, 0], SSA: [0, 0, 2, 0, 0, 0], MM: [0, 1, 0, -1, 0, 0, "Mm", 1],
  MSF: [0, 2, -2, 0, 0, 0, "M2", -1], MF: [0, 2, 0, 0, 0, 0, "Mf", 1],
  "2Q1": [1, -4, 1, 2, 0, 90, "O1", 1], SGM: [1, -4, 3, 0, 0, 90, "O1", 1], Q1: [1, -3, 1, 1, 0, 90, "O1", 1],
  RHO1: [1, -3, 3, -1, 0, 90, "O1", 1], O1: [1, -2, 1, 0, 0, 90, "O1", 1], M1: [1, -1, 1, 1, 0, -90, "K1", 1],
  P1: [1, 0, -1, 0, 0, 90], S1: [1, 0, 0, 0, 0, 0], K1: [1, 0, 1, 0, 0, -90, "K1", 1],
  J1: [1, 1, 1, -1, 0, -90, "J1", 1], OO1: [1, 2, 1, 0, 0, -90, "OO1", 1],
  "2N2": [2, -4, 2, 2, 0, 0, "M2", 1], EP2: [2, -5, 4, 1, 0, 0, "M2", 1], MU2: [2, -4, 4, 0, 0, 0, "M2", 1],
  N2: [2, -3, 2, 1, 0, 0, "M2", 1], NU2: [2, -3, 4, -1, 0, 0, "M2", 1], M2: [2, -2, 2, 0, 0, 0, "M2", 1],
  MA2: [2, -2, 1, 0, 0, 0, "M2", 1], MB2: [2, -2, 3, 0, 0, 0, "M2", 1], LAMBDA2: [2, -1, 0, 1, 0, 180, "M2", 1],
  L2: [2, -1, 2, -1, 0, 180, "L2", 1], T2: [2, 0, -1, 0, 1, 0], S2: [2, 0, 0, 0, 0, 0], R2: [2, 0, 1, 0, -1, 180],
  K2: [2, 0, 2, 0, 0, 0, "K2", 1], "2SM2": [2, 2, -2, 0, 0, 0, "M2", -1],
  "2MK3": [3, -4, 3, 0, 0, 90, "M2", 2, "K1", -1], M3: [3, -3, 3, 0, 0, 0, "M2", 1.5], S3: [3, 0, 0, 0, 0, 0],
  MK3: [3, -2, 3, 0, 0, -90, "M2", 1, "K1", 1], N4: [4, -6, 4, 2, 0, 0, "M2", 2], MN4: [4, -5, 4, 1, 0, 0, "M2", 2],
  M4: [4, -4, 4, 0, 0, 0, "M2", 2], MS4: [4, -2, 2, 0, 0, 0, "M2", 1], S4: [4, 0, 0, 0, 0, 0],
  "2MO5": [5, -6, 5, 0, 0, 90, "M2", 2, "O1", 1], "2MK5": [5, -4, 5, 0, 0, -90, "M2", 2, "K1", 1],
  M6: [6, -6, 6, 0, 0, 0, "M2", 3], "2MS6": [6, -4, 4, 0, 0, 0, "M2", 2], S6: [6, 0, 0, 0, 0, 0],
  M8: [8, -8, 8, 0, 0, 0, "M2", 4],
};
const RATES = [15, 481267.88123421 / HPC, 36000.76983 / HPC, 4069.0137287 / HPC, 1.71946 / HPC];

function astro(t) {
  const jd = t / DAY + 2440587.5, c = (jd - 2451545) / 36525;
  return [180 + 15 * ((((jd + 0.5) % 1) + 1) % 1) * 24,
    218.3164477 + 481267.88123421 * c - 0.0015786 * c * c, 280.46646 + 36000.76983 * c + 0.0003032 * c * c,
    83.3532465 + 4069.0137287 * c - 0.01032 * c * c, 282.93735 + 1.71946 * c + 0.00046 * c * c,
    125.04452 - 1934.136261 * c + 0.0020708 * c * c];
}
const years = new Map();
function nodal(year) {
  if (years.has(year)) return years.get(year);
  const a = astro(Date.UTC(year, 6, 2)), n = (((a[5] % 360) + 360) % 360) * R, p = (((a[3] % 360) + 360) % 360) * R;
  const i = acos(0.913694997 - 0.035692561 * cos(n)), nu = asin(0.08968 * sin(n) / sin(i));
  const xi = n - 2 * atan(0.64412 * tan(n / 2)) - nu, si = sin(i), s2 = sin(2 * i);
  const nu1 = atan(s2 * sin(nu) / (s2 * cos(nu) + 0.3347));
  const nu2 = atan(si ** 2 * sin(2 * nu) / (si ** 2 * cos(2 * nu) + 0.0727)) / 2;
  const ch = cos(i / 2), fm = ch ** 4 / 0.9154, um = 2 * xi - 2 * nu, P = p - xi, t2 = tan(i / 2) ** 2;
  const inv = sqrt(1 - 12 * t2 * cos(2 * P) + 36 * t2 * t2), r = atan(sin(2 * P) / (1 / (6 * t2) - cos(2 * P)));
  const D = 180 / Math.PI;
  const out = { M2: [fm, um * D], O1: [si * ch ** 2 / 0.38, (2 * xi - nu) * D],
    K1: [sqrt(0.8965 * s2 ** 2 + 0.6001 * s2 * cos(nu) + 0.1006), -nu1 * D],
    K2: [sqrt(19.0444 * si ** 4 + 2.7702 * si ** 2 * cos(2 * nu) + 0.0981), -2 * nu2 * D],
    J1: [s2 / 0.7214, -nu * D], OO1: [si * sin(i / 2) ** 2 / 0.0164, (-2 * xi - nu) * D],
    Mm: [(2 / 3 - si ** 2) / 0.5021, 0], Mf: [si ** 2 / 0.1578, -2 * xi * D], L2: [fm * inv, (um - r) * D] };
  years.set(year, out);
  return out;
}

export class Tide {
  /** constants: [name, amplitude, phase lag]; z0 the mean level above the datum. */
  constructor(constants, z0 = 0) {
    this.z0 = z0;
    this.parts = constants.filter(([n, a]) => C[n] && a).map(([n, a, g]) => ({
      n, a, g, c: C[n], w: RATES.reduce((s, r, i) => s + r * C[n][i], 0) * R }));
    this.days = new Map();
  }
  terms(day) {
    let t = this.days.get(day);
    if (t) return t;
    const [T, s, h, p, p1] = astro(day), basic = nodal(new Date(day).getUTCFullYear());
    t = new Float64Array(this.parts.length * 3);
    this.parts.forEach(({ a, g, c, w }, i) => {
      let f = 1, u = 0;
      for (let k = 6; k < c.length; k += 2) { const [ff, uu] = basic[c[k]]; f *= ff ** abs(c[k + 1]); u += c[k + 1] * uu; }
      t[i * 3] = f * a;
      t[i * 3 + 1] = ((c[0] * T + c[1] * s + c[2] * h + c[3] * p + c[4] * p1 + c[5] + u - g) % 360) * R;
      t[i * 3 + 2] = w;
    });
    if (this.days.size > 800) this.days.clear();
    this.days.set(day, t);
    return t;
  }
  height(t) {
    const day = floor(t / DAY) * DAY, m = this.terms(day), h = (t - day) / 36e5;
    let y = this.z0;
    for (let i = 0; i < m.length; i += 3) y += m[i] * cos(m[i + 1] + m[i + 2] * h);
    return y;
  }
  slope(t) {
    const day = floor(t / DAY) * DAY, m = this.terms(day), h = (t - day) / 36e5;
    let a = 0, b = 0;
    for (let i = 0; i < m.length; i += 3) {
      const x = m[i + 1] + m[i + 2] * h;
      a -= m[i] * m[i + 2] * sin(x); b -= m[i] * m[i + 2] ** 2 * cos(x);
    }
    return [a, b];
  }
  /** The turns between two instants: [{t, y, high}]. */
  turns(from, to, stand = 0.002) {
    const step = 12e5, pad = 216e5;
    let t = ceil((from - pad) / step) * step, a = this.height(t), b = this.height(t + step);
    let out = [];
    for (t += step; t < to + pad; t += step) {
      const c = this.height(t + step);
      const high = b > a && b >= c, low = b < a && b <= c;
      if (high || low) {
        const q = a - 2 * b + c;
        let at = t + step * (q ? 0.5 * (a - c) / q : 0);
        for (let k = 0; k < 4; k++) {
          const [d1, d2] = this.slope(at);
          if (!d2) break;
          const s = -d1 / d2;
          if (abs(s) > 0.5) break;
          at += s * 36e5;
          if (abs(s) < 1e-4) break;
        }
        if (abs(at - t) > step) at = t;
        out.push({ t: at, y: this.height(at), high });
      }
      a = b; b = c;
    }
    while (out.length > 1) {
      let gap = Infinity, i = 0;
      for (let k = 0; k + 1 < out.length; k++) { const g = abs(out[k].y - out[k + 1].y); if (g < gap) { gap = g; i = k; } }
      if (gap >= stand) break;
      out.splice(i, 2);
    }
    return out.filter((o) => o.t >= from && o.t <= to);
  }
}
