// The forecast from Open-Meteo, for a page served where it may be asked. An
// artifact may not ask, and does not try: it reads the run it carries.
const kept = new Map();
export const live = {
  wanted: typeof window !== "undefined" && !window.claude && !/claude/.test(location.hostname) && location.protocol.startsWith("http"),
  get(lat, lng) { return kept.get(`${lat},${lng}`)?.data ?? null; },
  /** Ask once a half hour for a place; true when an answer is new. */
  async ask(lat, lng) {
    const key = `${lat},${lng}`, k = kept.get(key);
    if (!this.wanted || (k && Date.now() - k.asked < 18e5)) return false;
    kept.set(key, { asked: Date.now(), data: k?.data ?? null });
    const q = new URLSearchParams({ latitude: lat, longitude: lng, timeformat: "unixtime", timezone: "UTC", past_days: 1, forecast_days: 8,
      hourly: "temperature_2m,relative_humidity_2m,precipitation,snowfall,cloud_cover,wind_speed_10m,wind_direction_10m,wind_gusts_10m" });
    try {
      const r = await fetch(`https://api.open-meteo.com/v1/forecast?${q}`, { signal: AbortSignal.timeout(8000) });
      if (!r.ok) throw new Error(r.status);
      kept.get(key).data = read(await r.json());
      return true;
    } catch (e) { this.wanted = false; console.info("linecast: Open-Meteo did not answer; using the forecast the page carries", e); return false; }
  },
};
export function read({ hourly: h }) {
  const hours = h.time.map((t, i) => ({ t: t * 1000, temp: h.temperature_2m[i], rh: h.relative_humidity_2m[i], cloud: h.cloud_cover[i], wind: h.wind_speed_10m[i], from: h.wind_direction_10m[i],
    // snowfall is centimetres on the ground, seven to ten millimetres of water
    gust: h.wind_gusts_10m[i], rain: h.precipitation[i], depth: h.snowfall[i], snow: h.snowfall[i] > 0.02 && h.snowfall[i] / 0.7 >= h.precipitation[i] / 2 })).filter((x) => x.temp !== null);
  return { at: Date.now(), hours };
}
