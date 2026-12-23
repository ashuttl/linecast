// linecast on the web: one clock, one place, seven views.
import { stage } from "./gl.js";
import { Pane, FONT } from "./pane.js";
import { THEMES, makeInks, stops, mix, css, contrast, lighten, darken } from "./theme.js";
import { onArrive, openWeather, wanted, want, progress, wx } from "./data.js";
import { live as feed } from "./live.js";
import * as A from "./astro.js";
import * as T from "./time.js";
import tzAt from "./vendor/tz.js";
import { Maps, Radar, nearest } from "./views/planet.js";
import { Sky, cultures, culture } from "./views/sky.js";
import { Moon } from "./views/moon.js";
import { Sunshine } from "./views/sunshine.js";
import { Tides } from "./views/tides.js";
import { Weather } from "./views/weather.js";

const $ = (id) => document.getElementById(id), { clamp } = A;
const views = [new Weather(), new Sunshine(), new Moon(), new Sky(), new Tides(), new Radar(), new Maps()], by = Object.fromEntries(views.map((v) => [v.id, v]));
const ink = $("ink").getContext("2d"), pane = new Pane(ink), desk = $("desk"), still = matchMedia("(prefers-reduced-motion: reduce)").matches;
const keep = { get(k, d) { try { return JSON.parse(localStorage.getItem(`linecast.${k}`)) ?? d; } catch { return d; } }, set(k, v) { try { localStorage.setItem(`linecast.${k}`, JSON.stringify(v)); } catch { /* private window */ } } };
const HOME = { name: "Portland", region: "Maine", lat: 43.657, lng: -70.259, tz: "America/New_York" };
const SPEEDS = [0, 3600, 86400, 604800], SPEED_NAMES = ["Play", "1h/s", "1d/s", "1w/s"], BLOCKS = [8, 4, 2, 0];
const us = /^en-(US|LR)|^my/.test(navigator.language) || navigator.language === "en";

const s = {
  t: Date.now(), place: keep.get("place", HOME), follow: true, pace: 0, dt: 16, soon: 1000, dragging: false, still,
  metric: keep.get("metric", !us), h24: false,
  temp(c) { return `${Math.round(this.metric ? c : c * 1.8 + 32)}°${this.metric ? "C" : "F"}`; },
  deg(c) { return `${Math.round(this.metric ? c : c * 1.8 + 32)}°`; },
  speed_(k) { return this.metric ? `${Math.round(k)} km/h` : `${Math.round(k / 1.609)} mph`; },
  height(m, round) { return this.metric ? `${m.toFixed(1)} m`.replace("-0.0", "0.0") : `${(m * 3.28084).toFixed(round ? 0 : 1)}′`.replace(/^-(0\.0|0)′/, "$1′"); },
  /** What fell: rain in mm, snow in cm. */
  fall(x, snow) { return this.metric ? `${x.toFixed(x < 10 ? 1 : 0)} ${snow ? "cm" : "mm"}` : snow ? `${(x / 2.54).toFixed(1)}″` : `${(x / 25.4).toFixed(2)}″`; },
  setTime(t) { this.t = clamp(t, Date.UTC(1900, 0, 1), Date.UTC(2100, 0, 1)); this.follow = false; dirty = true; },
  goTo(lat, lng) { const p = placeAt(lat, lng); setPlace(p); },
  say, openTraditions: () => traditions(),
};
T.clock.h24 = s.h24 = keep.get("h24", s.metric);

// --- the look -------------------------------------------------------------------
let inks, grid = clamp(keep.get("grid", 3), 0, 3), shown = still ? grid : 0;
// Most of what is here is night, so the page is dark until told otherwise.
function theme(name) {
  const pick = THEMES[name] ? name : "Tokyo Night";
  inks = makeInks(pick);
  const r = document.documentElement.style, I = inks;
  for (const [k, c] of [["bg", I.bg], ["fg", I.text], ["muted", I.ensure(I.muted, I.bg, 4.5)], ["line", I.neutral(I.light ? 0.75 : 0.22)], ["pill", I.pill], ["blue", I.ensure(I.blue, I.bg, 3)], ["amber", I.ensure(I.amber, I.bg, 3)]]) r.setProperty(`--${k}`, css(c));
  r.colorScheme = I.light ? "light" : "dark";
  dirty = true;
}
function setGrid(n) { grid = shown = n; keep.set("grid", n); dial(); dirty = true; }
function dial() {
  $("dial").innerHTML = BLOCKS.map((_, i) => { const n = [2, 3, 5, 16][i], w = 16 / n, g = i === 3 ? 0 : 1; let r = ""; for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if ((x - n / 2 + 0.5) ** 2 + (y - n / 2 + 0.5) ** 2 < (n / 2 + (i < 2 ? 0.3 : 0)) ** 2) r += `<rect x="${x * w}" y="${y * w}" width="${w - g + (i === 3 ? 0.3 : 0)}" height="${w - g + (i === 3 ? 0.3 : 0)}"/>`; return `<button type="button" role="radio" aria-checked="${i === grid}" title="${["The terminal’s blocks", "Half blocks", "Small blocks", "Fine"][i]} (x)" aria-label="${["The terminal’s blocks", "Half blocks", "Small blocks", "Fine"][i]}"><svg width="16" height="16" fill="currentColor">${r}</svg></button>`; }).join("");
  [...$("dial").children].forEach((b, i) => { b.onclick = () => setGrid(i); });
}

// --- where --------------------------------------------------------------------------
const STATES = "AL Alabama,AK Alaska,AZ Arizona,AR Arkansas,CA California,CO Colorado,CT Connecticut,DE Delaware,DC D.C.,FL Florida,GA Georgia,HI Hawaii,ID Idaho,IL Illinois,IN Indiana,IA Iowa,KS Kansas,KY Kentucky,LA Louisiana,ME Maine,MD Maryland,MA Massachusetts,MI Michigan,MN Minnesota,MS Mississippi,MO Missouri,MT Montana,NE Nebraska,NV Nevada,NH New Hampshire,NJ New Jersey,NM New Mexico,NY New York,NC North Carolina,ND North Dakota,OH Ohio,OK Oklahoma,OR Oregon,PA Pennsylvania,RI Rhode Island,SC South Carolina,SD South Dakota,TN Tennessee,TX Texas,UT Utah,VT Vermont,VA Virginia,WA Washington,WV West Virginia,WI Wisconsin,WY Wyoming";
const PROVINCES = { "01": "Alberta", "02": "British Columbia", "03": "Manitoba", "04": "New Brunswick", "05": "Newfoundland", "07": "Nova Scotia", "08": "Ontario", "09": "Prince Edward Island", 10: "Québec", 11: "Saskatchewan", 12: "Yukon", 13: "Northwest Territories", 14: "Nunavut" };
const states = Object.fromEntries(STATES.split(",").map((x) => [x.slice(0, 2), x.slice(3)])), nations = new Intl.DisplayNames(["en"], { type: "region" });
const regionOf = ([, , , cc, admin]) => (cc === "US" && states[admin]) || (cc === "CA" && PROVINCES[admin]) || nations.of(cc);
const placeOf = (p) => ({ name: p[0], region: regionOf(p), lat: p[1], lng: p[2], tz: tzAt(p[1], p[2]) });
function placeAt(lat, lng) {
  const all = want("places.json");
  let best = null, d = 25;
  if (all) for (const p of all) { if (Math.abs(p[1] - lat) > 0.3) continue; const k = A.haversineKm(lat, lng, p[1], p[2]) - Math.log10(p[5]) * 2; if (k < d) { d = k; best = p; } }
  if (best) return placeOf(best);
  const n = nearest(lat, lng), at = `${Math.abs(lat).toFixed(1)}° ${lat < 0 ? "S" : "N"}, ${Math.abs(lng).toFixed(1)}° ${lng < 0 ? "W" : "E"}`;
  return { name: at, region: n && n.km < 700 ? `${n.km} km from ${n.name}` : "", lat: +lat.toFixed(3), lng: +lng.toFixed(3), tz: tzAt(lat, lng) };
}
function setPlace(p) {
  s.place = p; keep.set("place", p);
  keep.set("recent", [[p.name, p.lat, p.lng, p.region, p.tz], ...keep.get("recent", []).filter((q) => q[0] !== p.name)].slice(0, 8));
  for (const v of views) v.moved?.(s);
  $("place").firstElementChild.textContent = p.region ? `${p.name}, ${p.region}` : p.name;
  feed.ask(p.lat, p.lng).then((n) => { if (n) dirty = true; });
  labels(); dirty = true;
}

// --- the desk and the open view ----------------------------------------------------
let open = null, opening = null, dirty = true, focus = null, hover = null;
const rects = new Map();
desk.innerHTML = views.map((v) => `<button type="button" data-view="${v.id}"></button>`).join("");
const tiles = Object.fromEntries([...desk.children].map((b) => [b.dataset.view, b]));
$("tabs").innerHTML = [["", "All"], ...views.map((v) => [v.id, v.title])].map(([id, n]) => `<button type="button" data-go="${id}">${n}</button>`).join("");
$("tabs").onclick = (e) => { const b = e.target.closest("button"); if (b) go(b.dataset.go || null); };
$("home").onclick = () => go(null);
const snap = (r, u) => { const x = Math.round(r.x / u) * u, y = Math.round(r.y / u) * u; return { x, y, w: Math.max(u * 2, Math.round((r.x + r.w) / u) * u - x), h: Math.max(u * 2, Math.round((r.y + r.h) / u) * u - y) }; };
function measure() {
  for (const v of views) { const r = tiles[v.id].getBoundingClientRect(); if (r.width > 4) rects.set(v.id, { x: r.x, y: r.y, w: r.width, h: r.height }); }
}
function deskRects() { // the tiles' places while one is open: lay the desk out and look
  desk.classList.remove("full"); for (const v of views) tiles[v.id].classList.remove("open");
  measure(); return new Map(rects);
}
let floor = new Map();
function go(id, animate = !still) {
  if (id === open) return;
  const from = open ? { ...rects.get(open) } : null, was = open;
  $("bar").hidden = !id;
  toolbar(id);
  floor = deskRects();
  if (id) {
    desk.classList.add("full"); tiles[id].classList.add("open"); measure();
    const start = was ? null : floor.get(id);
    opening = animate && start ? { id, a: start, b: rects.get(id), k: 0, up: true } : null;
  } else opening = animate && from ? { id: was, a: from, b: floor.get(was), k: 0, up: false } : null;
  open = id; hover = null;
  for (const b of $("tabs").children) b.dataset.go === (id ?? "") ? b.setAttribute("aria-current", "page") : b.removeAttribute("aria-current");
  $("tabs").querySelector("[aria-current]")?.scrollIntoView({ block: "nearest", inline: "nearest" });
  if (location.hash.slice(1) !== (id ?? "")) history.replaceState(null, "", id ? `#${id}` : "#");
  if (id) by[id].opened?.(s);
  labels(); dirty = true;
}
const route = () => { const h = location.hash.slice(1); go(by[h] ? h : null, false); };
addEventListener("hashchange", route);
function toolbar(id) {
  const v = by[id]; if (!v) return;
  const states = v.states();
  $("bar").innerHTML = v.keys.map(([k, n]) => `<button type="button" data-key="${k[0]}"${k in states ? ` aria-pressed="${!!states[k]}"` : ""}><kbd>${k}</kbd>${n}</button>`).join("");
}
$("bar").onclick = (e) => { const b = e.target.closest("button"); if (b) press(b.dataset.key); };
function press(k) {
  const v = by[open];
  if (v?.key(k, s)) { toolbar(open); dirty = true; return true; }
  return false;
}

// --- drawing ---------------------------------------------------------------------------
let W = 0, H = 0, dpr = 1, last = performance.now(), spark = 0, timer = 0;
function size() {
  W = innerWidth; H = innerHeight; dpr = Math.min(2, Math.max(1, devicePixelRatio || 1));
  const c = $("ink"); c.width = Math.round(W * dpr); c.height = Math.round(H * dpr);
  if (open) { floor = deskRects(); desk.classList.add("full"); tiles[open].classList.add("open"); }
  measure(); dirty = true;
}
new ResizeObserver(size).observe(document.body);
const ease = (k) => 1 - (1 - k) ** 3.2;

function tile(v, r, full, px) {
  const u = pxOf() >= 2 ? 8 : 1, q = snap(r, u), edge = 3, I = inks, out = { x: q.x - 4, y: q.y - 4, w: q.w + 8, h: q.h + 8 };
  stage.wipe(out, I.bg);
  ink.clearRect(out.x, out.y, out.w, out.h);
  const lit = focus === v.id && !open;
  ink.strokeStyle = css(lit ? I.blue : I.neutral(I.light ? 0.72 : 0.24)); ink.lineWidth = 1;
  ink.strokeRect(q.x - edge + 0.5, q.y - edge + 0.5, q.w + edge * 2 - 1, q.h + edge * 2 - 1);
  const g = pane.open(q, full, px, I, hover && hover.id === v.id ? { x: hover.x - q.x, y: hover.y - q.y } : null);
  try { v.draw(g, s); } catch (e) { if (!v.broken) { v.broken = true; console.error(`linecast: ${v.id}`, e); } }
  g.close();
}
const pxOf = () => BLOCKS[shown] || 1;

function frame(now) {
  const dt = Math.min(120, now - last); last = now; s.dt = dt; s.soon = 1000;
  // the picture comes up in the terminal's blocks and sharpens
  if (shown < grid && !still) { spark += dt; if (spark > (shown === 0 ? 900 : 240) && progress.done >= Math.min(4, progress.asked)) { shown++; spark = 0; dirty = true; } }
  if (s.pace === 3) {
    // a week a second would flash night and day; whole days, at one hour,
    // show the season and the Moon turn instead
    steps += dt; while (steps > 143) { steps -= 143; const l = T.local(s.place.tz, s.t); s.t = Math.min(Date.UTC(2100, 0, 1), T.instant(s.place.tz, l.y, l.m, l.d + 1, l.h)); }
    s.follow = false; dirty = true;
  } else if (s.pace) { s.t = clamp(s.t + dt * SPEEDS[s.pace], Date.UTC(1900, 0, 1), Date.UTC(2100, 0, 1)); s.follow = false; dirty = true; } else if (s.follow) s.t = Date.now();
  if (glide.v) { s.setTime(s.t + glide.v * dt); glide.v *= Math.exp(-dt / 320); if (Math.abs(glide.v) < glide.min) glide.v = 0; dirty = true; }
  if (opening) { opening.k += dt / 420; dirty = true; if (opening.k >= 1) opening = null; }
  for (const v of views) if (!open || v.id === open || opening) if (v.tick(s, dt)) dirty = true;
  if (dirty || now - drawn > 995) {
    drawn = now; const moving = dirty; dirty = false;
    ink.setTransform(dpr, 0, 0, dpr, 0, 0); ink.clearRect(0, 0, W, H);
    const px = pxOf();
    stage.begin(W, H, dpr, BLOCKS[shown], inks.bg);
    if (!open || opening) { const front = opening?.id; for (const v of views) if (v.id !== front) { const r = (open || opening ? floor : rects).get(v.id); if (r) tile(v, r, false, px); } }
    if (opening) { const k = ease(clamp(opening.k)), { a, b } = opening, r = { x: a.x + (b.x - a.x) * k, y: a.y + (b.y - a.y) * k, w: a.w + (b.w - a.w) * k, h: a.h + (b.h - a.h) * k }; tile(by[opening.id], r, opening.up, px); }
    else if (open) tile(by[open], rects.get(open), true, px);
    strip(px);
    stage.end();
    clock();
  }
  if (dirty || s.pace || glide.v || opening || shown < grid || views.some((v) => v.fly || v.settle || v.windy && (!open || open === v.id) || v.spin && (!open || open === v.id) || !v.held && Math.hypot(...(v.vel ?? [0])) > 0.002)) requestAnimationFrame(frame);
  else { clearTimeout(timer); timer = setTimeout(() => requestAnimationFrame(frame), Math.max(16, s.soon)); asleep = true; }
}
let drawn = 0, asleep = false, steps = 0;
const wake = () => { dirty = true; if (asleep) { asleep = false; clearTimeout(timer); last = performance.now(); requestAnimationFrame(frame); } };
onArrive(() => { const k = progress.done / progress.asked; document.documentElement.style.setProperty("--got", k < 1 ? k : 0); wake(); });

function clock() {
  const { tz } = s.place, l = T.local(tz, s.t), year = l.y === new Date().getFullYear() ? "" : ` ${l.y}`, str = `${T.DAYS[l.dow].slice(0, 3)} ${T.MONTHS[l.m].slice(0, 3)} ${l.d}${year} ${T.time(tz, s.t)}`;
  if ($("clock").textContent !== str) { $("clock").textContent = str; $("clock").dateTime = new Date(s.t).toISOString().slice(0, 16) + "Z"; $("strip").setAttribute("aria-valuetext", str); }
  const now = $("now"); if (now.disabled !== s.follow) now.disabled = s.follow;
  const p = SPEED_NAMES[s.pace]; if ($("play").textContent !== p) { $("play").textContent = p; s.pace ? $("play").dataset.on = "" : delete $("play").dataset.on; }
}
let lastLabel = 0;
function labels() { for (const v of views) { try { tiles[v.id].setAttribute("aria-label", `${v.title}. ${v.summary(s)}`); } catch { tiles[v.id].setAttribute("aria-label", v.title); } } }
setInterval(() => { if (!document.hidden && Date.now() - lastLabel > 15e3) { lastLabel = Date.now(); labels(); } }, 5000);

// --- the strip: time as the colour of the sky -------------------------------------------
const glide = { v: 0, min: 0 };
let scale = keep.get("scale", 42) * T.HOUR; // how much time the strip's width holds
function strip(px) {
  const r = $("strip").getBoundingClientRect(), I = inks, { tz, lat, lng } = s.place, u = px >= 2 ? 8 : 1, q = snap({ x: r.x, y: r.y + 22, w: r.width, h: 26 }, u), c = ink, mid = q.x + q.w / 2, per = scale / q.w, at = (x) => s.t + (x - mid) * per, X = (t) => mid + (t - s.t) / per, w = px >= 4 ? px : 2;
  c.save(); c.beginPath(); c.rect(q.x, r.y, q.w, r.height + 4); c.clip(); c.font = FONT;
  for (let x = q.x; x < q.x + q.w; x += w) { c.fillStyle = css(stops(I.dial, A.sunAltAz(at(x + w / 2), lat, lng)[0])); c.fillRect(x, q.y, w, q.h); }
  const label = (t, x, ink2, bold) => { c.font = bold ? `600 ${FONT}` : FONT; c.fillStyle = css(ink2); c.fillText(t, Math.round(x), r.y + 14); }, days = scale / T.DAY, taken = [];
  const put = (str, x, ink2, bold) => { const wd = str.length * 8; if (x < q.x || x + wd > q.x + q.w || taken.some(([a, b]) => x < b + 10 && x + wd + 10 > a)) return; taken.push([x, x + wd]); label(str, x, ink2, bold); };
  const tick = (x, h, a = 1) => { c.fillStyle = css(I.neutral(0.5), a); c.fillRect(Math.round(x), r.y + 20 - h, 1, h); };
  // the hour shown, over its place on the strip, then now when it is elsewhere
  const hour = T.time(tz, s.t); put(hour, mid - hour.length * 4, I.text, true);
  const nx = X(Date.now()); if (!s.follow && nx > q.x && nx < q.x + q.w) { c.fillStyle = css(I.yellow); c.fillRect(Math.round(nx) - 1, q.y - 2, 2, q.h + 4); put("now", nx - 12, I.ensure(I.yellow, I.bg, 3)); }
  if (days < 9) {
    for (let t = T.midnight(tz, at(q.x)); t < at(q.x + q.w); t = T.nextDay(tz, t)) { tick(X(t), 14); put(days < 5 ? `${T.DAYS[T.local(tz, t).dow]} ${T.local(tz, t).d}` : T.day3(tz, t), X(t) + 5, I.text); }
    const every = days < 0.7 ? 1 : days < 1.4 ? 3 : days < 3.2 ? 6 : 12; for (let t = T.midnight(tz, at(q.x)); t < at(q.x + q.w); t += T.HOUR) { const h = Math.round(T.local(tz, t).h) % 24; if (h % every || h === 0) continue; tick(X(t), 5); put(T.hourLabel(h), X(t) - 8, I.ensure(I.muted, I.bg, 3.5)); }
  } else {
    const l = T.local(tz, at(q.x)); for (let m = l.m, y = l.y, t; (t = T.instant(tz, y, m, 1)) < at(q.x + q.w); m++) { const k = T.local(tz, t); tick(X(t), 14); put(days < 400 ? T.MONTHS[k.m].slice(0, 3) + (k.m === 0 ? ` ${k.y}` : "") : k.m === 0 ? String(k.y) : "", X(t) + 5, I.text); }
    if (days < 60) for (let t = T.midnight(tz, at(q.x)); t < at(q.x + q.w); t = T.nextDay(tz, t)) { const d = T.local(tz, t).d; if (d % (days < 25 ? 1 : 5) === 0 && d > 1) { tick(X(t), 4); put(String(d), X(t) - 4, I.ensure(I.muted, I.bg, 3.5)); } }
  }
  // the hour itself
  const cell = stops(I.dial, A.sunAltAz(s.t, lat, lng)[0]), pin = contrast([255, 255, 255], cell) > contrast([0, 0, 0], cell) ? [255, 255, 255] : [0, 0, 0];
  c.fillStyle = css(pin); c.fillRect(Math.round(mid) - 1, q.y, 2, q.h); c.fillStyle = css(I.text); c.beginPath(); c.moveTo(mid - 5, q.y - 5); c.lineTo(mid + 5, q.y - 5); c.lineTo(mid, q.y); c.fill();
  c.restore();
}
{
  const el = $("strip"); let on = null;
  el.addEventListener("pointerdown", (e) => { el.setPointerCapture(e.pointerId); on = { x: e.clientX, x0: e.clientX, t: e.timeStamp, v: 0 }; glide.v = 0; s.pace = 0; wake(); });
  el.addEventListener("pointermove", (e) => { if (!on) return; const now = e.timeStamp, per = scale / el.clientWidth, dx = e.clientX - on.x; if (!dx) return; s.dragging = true; s.setTime(s.t - dx * per); const dt = Math.max(1, now - on.t); on.v = on.v * 0.6 + (-dx * per / dt) * 0.4; on.x = e.clientX; on.t = now; wake(); });
  const up = (e) => { if (!on) return; const per = scale / el.clientWidth, tap = Math.abs(e.clientX - on.x0) < 4; if (tap && e.type === "pointerup") { const r = el.getBoundingClientRect(); s.setTime(s.t + (e.clientX - r.x - r.width / 2) * per); } else if (e.timeStamp - on.t < 60 && !still) { glide.v = on.v; glide.min = per * 0.01; } on = null; s.dragging = false; wake(); };
  el.addEventListener("pointerup", up); el.addEventListener("pointercancel", up);
  el.addEventListener("wheel", (e) => { e.preventDefault(); if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) s.setTime(s.t + e.deltaX * scale / el.clientWidth); else { scale = clamp(scale * Math.exp(e.deltaY * 0.0022), 6 * T.HOUR, 800 * T.DAY); keep.set("scale", scale / T.HOUR); } wake(); }, { passive: false });
}
$("play").onclick = () => { s.pace = (s.pace + 1) % 4; wake(); };
$("now").onclick = toNow;
function toNow() { s.pace = 0; glide.v = 0; s.follow = true; s.t = Date.now(); wake(); }

// --- hands -----------------------------------------------------------------------------------
{
  let act = null; const down = new Map();
  const find = (x, y) => { if (open) return by[open]; for (const v of views) { const r = rects.get(v.id); if (r && x >= r.x && x < r.x + r.w && y >= r.y && y < r.y + r.h) return v; } return null; };
  const frameOf = (v) => { const r = snap(rects.get(v.id), pxOf() >= 2 ? 8 : 1); return Object.assign(Object.create(Pane.prototype), { r, x: r.x, y: r.y, w: r.w, h: r.h, full: !!open, px: pxOf(), I: inks, coarse: pxOf() >= 4, fine: pxOf() < 1.5 }); };
  desk.addEventListener("pointerdown", (e) => {
    if (e.button || opening) return;
    down.set(e.pointerId, [e.clientX, e.clientY]);
    const v = find(e.clientX, e.clientY); if (!v) return;
    try { desk.setPointerCapture(e.pointerId); } catch { /* gone already */ }
    if (down.size === 2) { const [a, b] = [...down.values()]; act = { v, pinch: Math.hypot(a[0] - b[0], a[1] - b[1]) }; if (v.held) v.held = false; return; }
    act = { v, x: e.clientX, y: e.clientY, x0: e.clientX, y0: e.clientY, moved: false, t: e.timeStamp, vx: 0, vy: 0, id: e.pointerId };
  });
  desk.addEventListener("pointermove", (e) => {
    if (down.has(e.pointerId)) down.set(e.pointerId, [e.clientX, e.clientY]);
    if (act?.pinch && down.size === 2) { const [a, b] = [...down.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]), g = frameOf(act.v); act.v.zoom?.(g, s, act.pinch / d, (a[0] + b[0]) / 2 - g.x, (a[1] + b[1]) / 2 - g.y); act.pinch = d; act.did = true; wake(); return; }
    if (!act || act.pinch) { const v = find(e.clientX, e.clientY); if (e.pointerType === "mouse") { const was = focus; focus = v?.id ?? null; hover = v ? { id: v.id, x: e.clientX, y: e.clientY } : null; if (hover || was !== focus) wake(); } return; }
    if (e.pointerId !== act.id) return;
    const g = frameOf(act.v), dx = e.clientX - act.x, dy = e.clientY - act.y, now = e.timeStamp;
    if (!act.moved) { if (Math.hypot(e.clientX - act.x0, e.clientY - act.y0) < 5) return; act.moved = true; s.dragging = true; s.pace = act.v.owns ? 0 : s.pace; glide.v = 0; desk.classList.add("dragging"); hover = null; act.v.drag?.(g, s, { phase: "start", dx: 0, dy: 0, x: act.x0 - g.x, y: act.y0 - g.y }); }
    const dt = Math.max(1, now - act.t); act.vx = act.vx * 0.6 + dx / dt * 0.4; act.vy = act.vy * 0.6 + dy / dt * 0.4;
    act.v.drag?.(g, s, { phase: "move", dx, dy, x: e.clientX - g.x, y: e.clientY - g.y });
    act.x = e.clientX; act.y = e.clientY; act.t = now; wake();
  });
  const up = (e) => {
    down.delete(e.pointerId);
    if (!act) return;
    if (act.pinch) { if (!down.size) act = null; return; }
    const { v, moved } = act, g = frameOf(v);
    if (moved) v.drag?.(g, s, { phase: "end", dx: 0, dy: 0, x: act.x - g.x, y: act.y - g.y, vx: act.vx, vy: act.vy, still: still || e.timeStamp - act.t > 70 });
    else if (e.type === "pointerup") { if (!open) go(v.id); else { if (e.pointerType !== "mouse") hover = { id: v.id, x: e.clientX, y: e.clientY }; v.click?.(g, s, e.clientX - g.x, e.clientY - g.y); } }
    act = null; s.dragging = false; desk.classList.remove("dragging"); wake();
  };
  desk.addEventListener("pointerup", up); desk.addEventListener("pointercancel", up);
  desk.addEventListener("pointerleave", () => { if (!act) { focus = null; hover = null; wake(); } });
  // the keyboard's click on a tile; the pointer's is handled above
  desk.addEventListener("click", (e) => { if (e.detail === 0) { const b = e.target.closest("button"); if (b && !open) go(b.dataset.view); } });
  desk.addEventListener("wheel", (e) => {
    e.preventDefault(); const v = find(e.clientX, e.clientY); if (!v) return;
    const g = frameOf(v), k = e.deltaMode === 1 ? 16 : 1;
    if (v.zoom) v.zoom(g, s, Math.exp(clamp(e.deltaY * k, -120, 120) * (e.ctrlKey ? 0.012 : 0.0022)), e.clientX - g.x, e.clientY - g.y);
    else { s.pace = 0; s.setTime(s.t + (Math.abs(e.deltaX) > Math.abs(e.deltaY) ? e.deltaX : e.deltaY) * k * T.MIN * (v.month || v.year ? 60 : 1.5)); }
    wake();
  }, { passive: false });
}
addEventListener("keydown", (e) => {
  if (e.metaKey || e.ctrlKey || e.altKey || document.querySelector("dialog[open]")) return;
  const k = e.key, day = e.shiftKey ? T.DAY : 10 * T.MIN, i = views.findIndex((v) => v.id === open);
  const mid = () => { const v = by[open], r = rects.get(open); return [v, { r, ...r, full: true, px: pxOf() }, r.w / 2, r.h / 2]; };
  let did = true;
  if (k === "Escape") go(null); else if (k === " ") { if (e.target.closest?.("button") && e.target.closest("main") === null) return; toNow(); }
  else if (k === "ArrowLeft" || k === "ArrowRight") { s.pace = 0; s.setTime(s.t + (k === "ArrowLeft" ? -day : day)); }
  else if (k === "/") find(); else if (k === "?") keys(); else if (k === "x") setGrid((grid + 1) % 4); else if (k === "T") palette();
  else if (k === "[" || k === "]") go(views[A.mod((i < 0 ? (k === "]" ? -1 : 0) : i) + (k === "]" ? 1 : -1), views.length)].id);
  else if ((k === "+" || k === "=" || k === "-") && open && by[open].zoom) { const [v, g, x, y] = mid(); v.zoom(g, s, k === "-" ? 1.3 : 1 / 1.3, x, y); }
  else if (k === "u") { s.metric = !s.metric; keep.set("metric", s.metric); } else if (k === "h") { T.clock.h24 = s.h24 = !s.h24; keep.set("h24", s.h24); }
  else if (open && press(k)) { /* the view took it */ } else if (k === "p") { s.pace = (s.pace + 1) % 4; }
  else did = false;
  if (did) { e.preventDefault(); wake(); }
});
let hush = 0;
function say(text) { const el = $("say"); el.textContent = text; el.classList.add("on"); clearTimeout(hush); hush = setTimeout(() => el.classList.remove("on"), 5000); }

// --- finding things ----------------------------------------------------------------------------
$("place").onclick = find;
$("help").onclick = keys;
$("themes").onclick = palette;
let results = [], picked = 0;
const plain = (x) => x.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
let folded = null;
async function find() {
  $("search").showModal(); $("query").value = ""; $("query").focus(); suggest();
  await Promise.all([wanted("places.json"), wanted("sky.json"), wanted("stars.json")]); suggest();
}
function suggest() {
  const q = plain($("query").value.trim()), all = want("places.json"), coord = q.match(/^(-?\d+(?:\.\d+)?)[ ,]+(-?\d+(?:\.\d+)?)$/);
  results = [];
  if (coord && Math.abs(coord[1]) <= 90 && Math.abs(coord[2]) <= 180) results.push({ name: `${coord[1]}, ${coord[2]}`, note: "coordinates", run: () => setPlace({ ...placeAt(+coord[1], +coord[2]), lat: +coord[1], lng: +coord[2] }) });
  else if (!q) results = [...keep.get("recent", []).slice(1), ...[["Reykjavík", 64.146, -21.94], ["Longyearbyen", 78.223, 15.646], ["Hilo", 19.73, -155.09], ["Ushuaia", -54.807, -68.304], ["Saint-Malo", 48.649, -2.026], ["Tokyo", 35.69, 139.692]].filter((p) => !keep.get("recent", []).some((r) => r[0] === p[0]))].slice(0, 10).map((p) => ({ name: p[0], note: p[3] ?? "", run: () => setPlace({ name: p[0], region: p[3] ?? placeAt(p[1], p[2]).region, lat: p[1], lng: p[2], tz: tzAt(p[1], p[2]) }) }));
  else if (all) {
    folded ??= all.map((p) => plain(p[0]));
    const [town, ...rest] = q.split(/,\s*/), more = rest.join(" "), a = [], b = [];
    for (let i = 0; i < all.length && a.length < 12; i++) { const n = folded[i], at = n.startsWith(town) ? a : b.length < 8 && town.length > 2 && n.includes(town) ? b : null; if (at && (!more || plain(regionOf(all[i])).startsWith(more) || all[i][4].toLowerCase() === more || plain(nations.of(all[i][3])).startsWith(more))) at.push(all[i]); }
    a.sort((x, y) => (plain(y[0]) === town) - (plain(x[0]) === town) || y[5] - x[5]);
    const heaven = by.sky.find(q).slice(0, 5).map((h) => ({ name: h.name, note: h.kind, first: h.h === 0 && plain(h.name) === q, run: () => { go("sky"); by.sky.go(s, h); } }));
    results = [...heaven.filter((h) => h.first), ...[...a, ...b].slice(0, 9).map((p) => ({ name: p[0], note: regionOf(p), run: () => setPlace(placeOf(p)) })), ...heaven.filter((h) => !h.first)].slice(0, 12);
  }
  picked = 0; list();
}
function list() {
  const ul = $("found"); ul.replaceChildren(...results.map((r, i) => { const li = document.createElement("li"), b = document.createElement("button"), n = document.createElement("span"), m = document.createElement("span"); b.type = "button"; n.textContent = r.name; m.textContent = r.note; b.append(n, m); if (i === picked) b.className = "at"; b.onclick = () => take(i); li.append(b); return li; }));
  if (!results.length && $("query").value.trim()) { const li = document.createElement("li"); li.textContent = want("places.json") ? "Nothing by that name." : "Reading the gazetteer."; li.style.padding = "8px"; ul.append(li); }
}
function take(i) { const r = results[i]; if (!r) return; $("search").close(); r.run(); wake(); }
$("query").oninput = suggest;
$("query").onkeydown = (e) => { if (e.key === "ArrowDown" || e.key === "ArrowUp") { e.preventDefault(); picked = A.mod(picked + (e.key === "ArrowDown" ? 1 : -1), results.length || 1); list(); $("found").children[picked]?.scrollIntoView({ block: "nearest" }); } else if (e.key === "Enter") { e.preventDefault(); take(picked); } };
for (const d of document.querySelectorAll("dialog")) d.addEventListener("click", (e) => { if (e.target === d) d.close(); });

// --- the sheets -----------------------------------------------------------------------------------
function sheet(html) { $("sheetbody").innerHTML = html; $("sheet").showModal(); $("sheet").querySelector(".close").focus(); }
function palette() {
  sheet(`<h2>Colors</h2><div class="picks">${Object.entries(THEMES).map(([n, v]) => { const c = v.split(" "); return `<button type="button" data-n="${n}" aria-pressed="${inks.name === n}"><i>${[c[0], c[3], c[5], c[4], c[8], c[6], c[7]].map((x) => `<b style="background:#${x}"></b>`).join("")}</i>${n}</button>`; }).join("")}</div>`);
  $("sheetbody").onclick = (e) => { const b = e.target.closest("[data-n]"); if (!b) return; keep.set("theme", b.dataset.n); theme(b.dataset.n); for (const x of $("sheetbody").querySelectorAll("[data-n]")) x.setAttribute("aria-pressed", x === b); wake(); };
}
async function traditions() {
  await wanted("cultures.json"); const sky = by.sky, rows = [["", "IAU", "the modern 88"], ...cultures()];
  sheet(`<h2>Whose sky</h2><p>The constellations and star names of twenty-two traditions, from Stellarium’s sky cultures.</p><div class="picks"></div>`);
  const box = $("sheetbody").querySelector(".picks");
  for (const [id, title, region] of rows) { const b = document.createElement("button"), m = document.createElement("small"); b.type = "button"; b.append(title); m.textContent = region; b.append(m); b.setAttribute("aria-pressed", (sky.tradition ?? "") === id); b.onclick = () => { sky.tradition = id || null; culture(sky.tradition); if (sky.level === 0) sky.level = 2; $("sheet").close(); toolbar(open); wake(); }; box.append(b); }
}
function keys() {
  const row = ([k, d]) => `<dt>${k}</dt><dd>${d}</dd>`, src = wx.index ? `The forecast is NOAA’s GFS run of ${T.monthDay("UTC", wx.run)}, ${T.time("UTC", wx.run)} UTC; the clouds and radar are from the same evening.` : "";
  sheet(`<h2>Keys</h2><dl>${[["← →", "ten minutes; with shift, a day"], ["space", "now"], ["p", "play time: an hour a second, a day, then a week by whole days"], ["/", "find a town or a star"], ["[ ]", "the view before, the view after"], ["Esc", "all seven"], ["+ −", "zoom, where a view has depth"], ["x", "blocks or fine"], ["T", "colors"], ["u", "units"], ["h", "12 or 24 hours"]].map(row).join("")}</dl>
<p>Drag the strip for time, and scroll on it to see more or less of it. Drag a curve to move its clock. Open a view for its own keys.</p>
<p>${src} The sun, moon, stars and tides are worked out here.</p>
<p>Stars: Yale Bright Star Catalogue; HYG v4.1 by David Nash, CC BY-SA 4.0. Sky cultures: Stellarium contributors, <a href="https://github.com/ashuttl/linecast/blob/main/docs/cultures.md" target="_blank" rel="noopener">credits</a>. Moon: NASA LRO, by way of USGS. Terrain: Mapzen on AWS; climate, Beck et al. 2023; lights, NASA Black Marble. Tides: NOAA; TICON-4 by Hart-Davis et al., CC BY 4.0. Places: GeoNames, CC BY 4.0. Coast and borders: Natural Earth.</p>
<p>A port of <a href="https://github.com/ashuttl/linecast" target="_blank" rel="noopener">linecast</a>, seven apps for the terminal.</p>`);
  $("sheetbody").onclick = null;
}

// --- begin -------------------------------------------------------------------------------------------
theme(keep.get("theme", null));
dial();
size();
setPlace(s.place);
route();
for (const f of ["lines.json", "cities.json", "stars.json", "sky.json", "tides.json"]) want(f);
openWeather();
document.fonts?.load(FONT).then(wake, () => {});
document.addEventListener("visibilitychange", () => { if (!document.hidden) wake(); });
$("gl").addEventListener("webglcontextlost", (e) => { e.preventDefault(); say("The graphics card dropped the picture. Reload the page to bring it back."); });
setInterval(() => feed.ask(s.place.lat, s.place.lng).then((n) => { if (n) wake(); }), 6e5);
requestAnimationFrame(frame);
window.linecast = { s, by, go, setPlace, setGrid, theme: (n) => { theme(n); wake(); }, wake, progress, wx };
