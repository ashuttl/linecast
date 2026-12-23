// Clock and calendar in the place's own time zone.

export const DAY = 864e5, HOUR = 36e5, MIN = 6e4;
export const DAYS = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
export const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
  "September", "October", "November", "December"];
const zones = new Map();
export const clock = { h24: false };

function zone(tz) {
  let z = zones.get(tz);
  if (!z) {
    z = { seen: new Map(), f: new Intl.DateTimeFormat("en-US", { timeZone: tz, hourCycle: "h23",
      year: "numeric", month: "numeric", day: "numeric", hour: "numeric", minute: "numeric" }) };
    zones.set(tz, z);
  }
  return z;
}
/** The zone's offset from UTC at an instant, in milliseconds. */
export function offset(tz, t) {
  const z = zone(tz), key = Math.floor(t / (HOUR / 2));
  let o = z.seen.get(key);
  if (o === undefined) {
    const at = key * (HOUR / 2), p = {};
    for (const { type, value } of z.f.formatToParts(at)) p[type] = +value;
    o = Date.UTC(p.year, p.month - 1, p.day, p.hour, p.minute) - at;
    if (z.seen.size > 2e4) z.seen.clear();
    z.seen.set(key, o);
  }
  return o;
}
export function local(tz, t) {
  const d = new Date(t + offset(tz, t));
  return { y: d.getUTCFullYear(), m: d.getUTCMonth(), d: d.getUTCDate(), dow: d.getUTCDay(),
    h: d.getUTCHours() + d.getUTCMinutes() / 60 + d.getUTCSeconds() / 3600 };
}
/** The instant of a wall-clock time. */
export function instant(tz, y, m, d, h = 0) {
  const wall = Date.UTC(y, m, d) + h * HOUR;
  const t = wall - offset(tz, wall);
  return wall - offset(tz, t);
}
export const midnight = (tz, t) => { const l = local(tz, t); return instant(tz, l.y, l.m, l.d); };
export const nextDay = (tz, t, n = 1) => { const l = local(tz, t); return instant(tz, l.y, l.m, l.d + n); };
export const noonOf = (tz, t) => { const l = local(tz, t); return instant(tz, l.y, l.m, l.d, 12); };
export const dayOfYear = (l) => Math.round((Date.UTC(l.y, l.m, l.d) - Date.UTC(l.y, 0, 1)) / DAY) + 1;

const two = (n) => String(n).padStart(2, "0");
/** "5:17p", or "17:17". */
export function time(tz, t) {
  if (t === null) return "—";
  const d = new Date(Math.floor(t / MIN) * MIN + offset(tz, t)), h = d.getUTCHours(), m = two(d.getUTCMinutes());
  return clock.h24 ? `${two(h)}:${m}` : `${h % 12 || 12}:${m}${h < 12 ? "a" : "p"}`;
}
/** "6p", or "18". */
export const hourLabel = (h) => (clock.h24 ? two(h) : `${h % 12 || 12}${h < 12 ? "a" : "p"}`);
export const day3 = (tz, t) => DAYS[local(tz, t).dow].slice(0, 3);
export const monthDay = (tz, t) => { const l = local(tz, t); return `${MONTHS[l.m].slice(0, 3)} ${l.d}`; };
export function span(ms) {
  const m = Math.round(Math.abs(ms) / MIN), d = Math.floor(m / 1440), h = Math.floor(m / 60);
  return d >= 2 ? `${(m / 1440).toFixed(d < 10 ? 1 : 0)}d` : h ? `${h}h ${two(m % 60)}m` : `${m}m`;
}
export const until = (now, t) => (t >= now ? `in ${span(t - now)}` : `${span(t - now)} ago`);
