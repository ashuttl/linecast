// Everything the page carries, fetched as it is wanted. A thing not yet here
// is null or a one-pixel texture, and the views draw without it.
import { texture, fillImage, fillArray } from "./gl.js";

const base = new URL("../data/", import.meta.url);
const url = (name) => new URL(name, base).href;
let wake = () => {};
export const onArrive = (fn) => { wake = fn; };
export const progress = { asked: 0, done: 0, failed: [] };

async function track(name, job) {
  progress.asked++;
  try { const v = await job(); progress.done++; wake(name); return v; }
  catch (e) { progress.done++; progress.failed.push(name); console.warn(`linecast: ${name} did not load`, e); wake(name); return null; }
}
const json = async (name) => { const r = await fetch(url(name)); if (!r.ok) throw new Error(r.status); return r.json(); };
const once = new Map();
/** A JSON file, asked for the first time it is wanted. */
export function want(name) {
  if (!once.has(name)) { const slot = { v: null }; once.set(name, slot); slot.p = track(name, async () => (slot.v = await json(name))); }
  return once.get(name).v;
}
export const wanted = (name) => { want(name); return once.get(name).p; };

const pics = new Map();
/** An image as a texture; `first` is its colour until it lands. */
export function picture(name, opts) {
  let t = pics.get(name);
  if (t) return t;
  t = texture(opts); pics.set(name, t);
  t.p = track(name, async () => {
    const r = await fetch(url(name));
    if (!r.ok) throw new Error(r.status);
    const b = await createImageBitmap(await r.blob(), { colorSpaceConversion: "none", premultiplyAlpha: "none" });
    fillImage(t, b, opts.grey); b.close();
  });
  return t;
}

// --- the weather's sheets --------------------------------------------------
let worker, ids = 0;
const waiting = new Map();
/** A sheet as bytes, frame after frame: in a worker, or here without one. */
async function unpack(name, w, h, n, cols) {
  if (worker !== null && typeof OffscreenCanvas === "function") try {
    worker ??= (() => {
      const k = new Worker(new URL("./unpack.js", import.meta.url)), end = (fn) => { for (const p of waiting.values()) fn(p); waiting.clear(); };
      k.onmessage = ({ data }) => { const p = waiting.get(data.id); waiting.delete(data.id); data.error ? p[1](new Error(data.error)) : p[0](data.out); };
      k.onerror = () => { worker = null; end((p) => p[1](new Error("no worker"))); };
      return k;
    })();
    return await new Promise((yes, no) => { const id = ++ids; waiting.set(id, [yes, no]); worker.postMessage({ id, url: url(name), w, h, n, cols }); });
  } catch { worker = null; }
  const r = await fetch(url(name));
  if (!r.ok) throw new Error(r.status);
  const image = await createImageBitmap(await r.blob()), cv = document.createElement("canvas"), out = new Uint8Array(w * h * n);
  cv.width = cols * w; cv.height = h;
  const c = cv.getContext("2d", { willReadFrequently: true });
  for (let row = 0; row * cols < n; row++) {
    c.drawImage(image, 0, row * h, cols * w, h, 0, 0, cols * w, h);
    const px = c.getImageData(0, 0, cols * w, h).data;
    for (let k = 0; k < cols && row * cols + k < n; k++) for (let y = 0, o = (row * cols + k) * w * h; y < h; y++) for (let x = 0; x < w; x++) out[o++] = px[(y * cols * w + k * w + x) * 4];
  }
  return out;
}

export const wx = { index: null, run: 0, end: 0, step: 108e5, grids: {}, live: null,
  sat: texture({ array: true, mip: true, repeat: true }), cover: texture({ array: true, repeat: true }),
  rain: texture({ array: true, repeat: true }), snow: texture({ array: true, repeat: true }), temp: texture({ array: true, repeat: true }),
  radar: texture({ array: true }) };
const SMALL = new Set(["rh", "cloud", "u", "v", "snow"]);

export async function openWeather() {
  const ix = await track("wx/index.json", () => json("wx/index.json"));
  if (!ix) return;
  wx.index = ix;
  wx.run = Date.parse(ix.gfs.run);
  wx.end = wx.run + ix.gfs.hours.at(-1) * 36e5;
  wx.satTimes = ix.clouds.times.map((t) => Date.parse(t));
  wx.radarTimes = ix.radar.times.map((t) => Date.parse(t));
  const n = ix.gfs.hours.length, C = ix.clouds;
  track("wx/clouds.webp", async () => fillArray(wx.sat, C.w, C.h, C.times.length, await unpack("wx/clouds.webp", C.w, C.h, C.times.length, C.cols)));
  const load = (k, tex) => track(`wx/${k}.webp`, async () => {
    const w = SMALL.has(k) ? 360 : 720, h = w / 2, d = await unpack(`wx/${k}.webp`, w, h, n, ix.gfs.cols);
    wx.grids[k] = { w, h, d };
    if (tex) fillArray(tex, w, h, n, d);
  });
  await Promise.all([load("t", wx.temp), load("rain", wx.rain), load("snow", wx.snow), load("cloud", wx.cover), load("u"), load("v"), load("rh")]);
  track("wx/radar.png", async () => { const r = ix.radar; fillArray(wx.radar, r.w, r.h, r.times.length, await unpack("wx/radar.png", r.w, r.h, r.times.length, r.cols)); });
}
/** Which two frames an instant falls between, and how far: for a shader. */
export function frames(times, t) {
  if (!times?.length) return [0, 0, 0];
  if (t <= times[0]) return [0, 0, 0];
  for (let i = 1; i < times.length; i++) if (t < times[i]) return [i - 1, i, (t - times[i - 1]) / (times[i] - times[i - 1])];
  return [times.length - 1, times.length - 1, 0];
}
export function forecastFrames(t) {
  const x = Math.max(0, Math.min((wx.end - wx.run) / wx.step, (t - wx.run) / wx.step)), i = Math.floor(x);
  return [i, Math.min(i + 1, (wx.end - wx.run) / wx.step), x - i];
}
const DECODE = { t: (v) => v / 2.125 - 65, rh: (v) => v / 2.55, cloud: (v) => v / 2.55, u: (v) => (v - 128) / 3,
  v: (v) => (v - 128) / 3, snow: (v) => v / 255,
  rain: (v) => (v < 11 ? 0 : 16 * (v / 255) ** 2) };
/** A field at a place and a forecast step, bilinear. */
export function sample(k, step, lat, lng) {
  const g = wx.grids[k];
  if (!g) return null;
  const { w, h, d } = g, x = ((lng + 180) / 360) * w - 0.5, y = Math.min(h - 1.001, Math.max(0, ((90 - lat) / 180) * h - 0.5));
  const xi = Math.floor(x), yi = Math.floor(y), fx = x - xi, fy = y - yi, o = step * w * h;
  const a = ((xi % w) + w) % w, b = (a + 1) % w, r = o + yi * w, s = r + w;
  return DECODE[k]((d[r + a] * (1 - fx) + d[r + b] * fx) * (1 - fy) + (d[s + a] * (1 - fx) + d[s + b] * fx) * fy);
}
