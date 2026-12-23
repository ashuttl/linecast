// NOAA's gauges from @neaps/tide-database, and the places from
// all-the-cities, as plain JSON for build_catalogue.py.
//   npm install @neaps/tide-database all-the-cities
//   node dump_stations.mjs OUT_DIR
import { writeFileSync } from "node:fs";
import { createRequire } from "node:module";
import { stations } from "@neaps/tide-database";

const out = process.argv[2];
const noaa = [];
for (const s of stations) {
  // NOAA's gauges have seven digits; the other ids are current meters, whose
  // constants are knots
  if (!/^noaa\/\d{7}$/.test(s.id) || !s.harmonic_constituents?.length) continue;
  const d = s.datums ?? {};
  noaa.push({
    id: s.id, name: s.region_code ? `${s.name}, ${s.region_code.split("-").pop()}` : s.name,
    lat: s.latitude, lng: s.longitude, tz: s.timezone, datum: "MLLW",
    z0: (d.MSL ?? 0) - (d.MLLW ?? 0),
    constants: s.harmonic_constituents.map((c) => [c.name, c.amplitude, c.phase]),
  });
}
writeFileSync(`${out}/noaa.json`, JSON.stringify(noaa));
const cities = createRequire(import.meta.url)("all-the-cities");
writeFileSync(`${out}/cities.json`, JSON.stringify(cities.map((c) =>
  [c.name, c.adminCode, c.country, c.loc.coordinates[1], c.loc.coordinates[0], c.population])));
console.log(noaa.length, "gauges", cities.length, "places");
