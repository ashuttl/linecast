# linecast on the web

The seven apps on one page, with one clock and one place between them. Drag the strip at the bottom and the tide, the Moon, the dawn on the globe, and the forecast move together.

`js/astro.js`, `js/tide.js`, and `js/theme.js` are `astro/ephemeris.py`, `tides/harmonic.py`, and the palettes in JavaScript. The pictures are drawn on the graphics card, at the screen's own resolution.

The four squares in the header set how fine the picture is. The first is the terminal: fields in half-blocks, lines in braille dots, stars in `·` `+` `✦` `✱`, on an 8×16 cell. The last is every pixel. `x` steps through them.

## Running it

The data is built, not committed. It takes a few minutes and about 3 GB of reading from public buckets.

```sh
pip install numpy pillow scipy h5py eccodes eccodeslib
cd web/bake
npm install --prefix /tmp/linecast-web @neaps/tide-database all-the-cities
cp dump_stations.mjs /tmp/linecast-web && node /tmp/linecast-web/dump_stations.mjs /tmp/linecast-web
python build_catalogue.py /tmp/linecast-web/noaa.json /tmp/linecast-web/cities.json
python build_moon.py
PYTHONPATH=../../src python build_earth.py
python build_weather.py
```

Then serve the folder and open it.

```sh
python -m http.server -d web
```

`build_weather.py` alone brings fresh weather, in under a minute.

## Where the weather comes from

A Claude artifact may not call another host, so the page carries its weather: NOAA's GFS forecast for the whole world, a week of it every three hours; a day of infrared cloud; and two hours of radar over the United States. Served from anywhere else, it asks Open-Meteo for the forecast, as the terminal does, and falls back on what it carries.

## Checking it

`test/check.mjs` holds the JavaScript to the Python: the Sun, Moon, and planets at 300 moments between 2000 and 2050, sunrises and moonrises, 25 tide gauges, and every ink of a theme.

```sh
PYTHONPATH=src LINECAST_COLOR=truecolor python web/test/oracle.py "$(node web/test/check.mjs --theme)" > oracle.json
node web/test/check.mjs oracle.json
```

`test/noaa.mjs` holds the tides to NOAA's own tables for the next two weeks, at fourteen ports. Thirteen agree to within 3 cm, and twelve of those typically to within two minutes; Pensacola's one small tide a day turns slowly. The other is Anchorage, where NOAA adds up 120 constituents and the tide machine knows about forty: it can be half a metre out of nine, and the page says it is approximate.

```sh
node web/test/noaa.mjs
```

## What differs from the terminal

- The Moon librates, and is larger at perigee. Its craters are lit from LOLA's altimetry.
- The day's weather in words is a short version of `weather/narrative.py`.
- Not here yet: alerts, street maps and directions, the past year's weather, what moves the tide, the traditional calendars and hours, and every language but English.

Sources and credits are under `?` on the page.
