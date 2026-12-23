// Holds the page's tides to NOAA's own tables, two weeks of highs and lows at
// ports of every kind. Asks api.tidesandcurrents.noaa.gov.
//   node web/test/noaa.mjs
import { readFileSync } from "node:fs";
import { execFile } from "node:child_process";
import { promisify } from "node:util";
import { Tide } from "../js/tide.js";

const ports = { 8413320: "Bar Harbor, ME", 8418150: "Portland, ME", 8443970: "Boston, MA", 8452660: "Newport, RI", 8518750: "New York (The Battery), NY", 8571892: "Cambridge, MD",
  8665530: "Charleston (Customhouse Wharf), SC", 8729840: "Pensacola, FL", 9410230: "La Jolla (Scripps Institution Wharf), CA", 9414290: "San Francisco (Golden Gate), CA", 9447130: "Seattle, WA",
  1612340: "Honolulu, HI", 1617760: "Hilo, HI", 9455920: "Anchorage, AK" };
const bundle = JSON.parse(readFileSync(new URL("../data/tides.json", import.meta.url))), day = (n) => new Date(Date.now() + n * 864e5).toISOString().slice(0, 10).replace(/-/g, "");
const curl = async (u) => JSON.parse((await promisify(execFile)("curl", ["-s", "-m", "20", "--retry", "3", u])).stdout), mid = (a) => a.sort((x, y) => x - y)[a.length >> 1], top = (a) => Math.max(...a);
const base = "https://api.tidesandcurrents.noaa.gov/api/prod/datagetter?product=predictions&datum=MLLW&time_zone=gmt&units=metric&interval=hilo&format=json";
await Promise.all(Object.entries(ports).map(async ([id, name]) => {
  const s = bundle.stations.find((x) => x[6] === "NOAA" && x[0] === name), c = [];
  if (!s) return console.log(`FAIL ${name}: not in the bundle`);
  for (let i = 0; i < s[7].length; i += 3) c.push([bundle.constituents[s[7][i]], s[7][i + 1] / 1000, s[7][i + 2] / 10]);
  const said = (await curl(`${base}&begin_date=${day(0)}&end_date=${day(14)}&station=${id}`)).predictions.map((x) => ({ t: Date.parse(`${x.t.replace(" ", "T")}Z`), y: +x.v, high: x.type === "H" }));
  const ours = new Tide(c, s[5] / 1000).turns(said[0].t - 36e5, said.at(-1).t + 36e5), min = [], cm = [];
  for (const q of said) { const m = ours.filter((x) => x.high === q.high).reduce((a, x) => (Math.abs(x.t - q.t) < Math.abs(a.t - q.t) ? x : a)); min.push(Math.abs(m.t - q.t) / 6e4); cm.push(Math.abs(m.y - q.y) * 100); }
  console.log(`${s[8] || top(cm) < 5 ? "ok  " : "FAIL"} ${s[0]}${s[8] ? " (marked approximate)" : ""}: ${said.length} turns, off by ${mid(min).toFixed(1)} min and ${mid(cm).toFixed(1)} cm, at worst ${top(min).toFixed(0)} min and ${top(cm).toFixed(1)} cm`);
}));
