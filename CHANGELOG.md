# Changelog

Notable changes, by release. Notes for the next release collect under **Unreleased** and get a final edit before release.

## Unreleased

- All live views: Some keys have changed, so that each means the same thing in every view and none but `?` needs `Shift`. Press `?` in a view for its list.
  - Weather, Tides, Radar, Moon, Sky, Sunshine: Press `p` for the location menu, instead of `l`.
  - Radar: Press `c` to choose the colors, instead of `t`; `v` for satellite, instead of `S`; and `1`, `2`, and `3` for temperature, wind, and alerts, instead of `c`, `W`, and `A`. Press `n` to return to now.
  - Maps: Press `r` for directions, instead of `D`; `m` to change the travel mode, instead of `p`; `f` for labels and lines, instead of `l`; `1` and `2` for daylight and clouds, instead of `S` and `c`; and `space` to spin the globe, instead of `r`. Press `n` to go back to the start, which `space` also did.
  - Sky: Press `c` to choose the sky culture, instead of `t`; `f` to change the figures, instead of `c`; and `space` to play time, instead of `p`. Press `n` to return to now, which `space` also did.
- All live views: Use `h` `j` `k` `l` as arrow keys; in maps, radar, and sky they pan. Press `Page Up` and `Page Down`, or `Ctrl+U` and `Ctrl+D`, to move by a day, or by a year in the month views. Press `Home` and `End`, or `g` and `G`, for the start and end of a list or the forecast, and `Tab` to move through a list. Suggested by [@piersolenski](https://github.com/piersolenski) in [#195](https://github.com/ashuttl/linecast/issues/195).
- Maps: The arrow keys pan the map.
- Moon: The solar terms of the Chinese, Korean, Japanese, and Vietnamese calendars are more accurate. They came about ten minutes early, which could put a term on the day before, and gave Korea's leap month of 2017 as the sixth instead of the fifth. By [@ardazeybek-dev](https://github.com/ardazeybek-dev) in [#192](https://github.com/ashuttl/linecast/pull/192).
- Weather: The dew point can be shown as a dim line behind the hourly temperature. It is off by default; turn it on with `linecast dewpoint on`, `--dewpoint`, or in the settings panel. While it is on, the popup under the pointer gives the dew point at each hour. By [@fsarud](https://github.com/fsarud) in [#193](https://github.com/ashuttl/linecast/pull/193).
- Weather: The dew point is no longer colored as a temperature in the header, the popup under the pointer, and `--oneline`.
- Weather: When the clocks go back, `--json` no longer gives the previous hour's forecast as the current one. By [@kevincommits](https://github.com/kevincommits) in [#197](https://github.com/ashuttl/linecast/pull/197).
- Weather: On the night the clocks go back, the hourly chart and the written forecast tell the hour that comes twice apart. The line marking now could stand an hour ahead, and the forecast could take the hour just past for the present one.
- Weather: Fire weather warnings are shown in two remote districts of Australia where they could be missed, South Interior in Western Australia and Simpson East in the Northern Territory.

## 2.16.0 — 2026-12-27

Every live view has a settings panel, opened with `,`. The Moon, sky, and sunshine views let you change location without restarting, as weather, tides, and radar do. The map fills the window while it moves.

When a service is down or has stopped updating, linecast gives the age of what it shows, or leaves it out, instead of showing it as current.

Changes you may notice:

- All live views: Press `,` to change the language, the units, the clock, and the view's other settings. A choice takes effect at once and lasts until you quit; choose "Save changes" to keep it. The panel shows where each value comes from and the command that sets it.
- Moon, Sky, Sunshine: Press `l` or click the place name to change location. Moon names the place when it is not your own.
- Moon: Press `c` to choose a traditional calendar from a list.
- Maps: During a flight or a zoom out, the land, water, borders, and cities are drawn all the way across the window. Before, most of it was empty until the new view loaded.
- Maps: Flights ease in and out, and the view loads sooner after a single zoom step with `+` or `-`.
- Weather: The forecast in words mentions gales up to a week ahead: "Rain on Thursday and Friday, heaviest on Thursday, with gusts to 54 mph." Before, it mentioned wind only in the next 24 hours.
- Weather: Alerts in Japan include river floods, from watch to special warning, with the names of the rivers. By [@jmanuellb](https://github.com/jmanuellb) in [#191](https://github.com/ashuttl/linecast/pull/191).
- Weather: Alerts in China include every warning in force, where before the older ones were left out on a day with more than 500 across the country. More of them have English names, such as those for hail, cold, and ice on roads.
- Tides: A station more than 29 miles (46 km) away is shown with its distance, such as "Portland, ME (62 mi)", in the day view and `--oneline`. `--json` gives the distance to any station found for a place, as `station_distance`. By [@lulunac27a](https://github.com/lulunac27a) in [#180](https://github.com/ashuttl/linecast/pull/180).

When a service is down or out of date:

- Weather: A forecast more than three hours old is shown with the time it is from, and `--json` marks it `stale`. Before, only a forecast from an earlier day was.
- Weather: Alerts in Japan and China that are more than a week old are shown with their date and a note that newer ones could not be checked.
- Weather, Tides, Radar: An old copy of the air quality, the waves, or the radar's temperature and wind is no longer shown as the present.
- Radar: When the newest radar picture is more than half an hour old, its age is shown instead of "now". When it is more than two hours old, another source is used where there is one.
- Maps: The globe's clouds are left out when the newest picture of them is more than six hours old.
- Tides: When a station's predictions run out, the chart is blank from there on and no height is given for now. Before, the last height was drawn on as a flat line.

Fixes:

- Install: On a Mac, linecast installed with uv can reach the services for tides in Canada and Norway and alerts in India. Before, their certificates could be refused, and tides could show a station farther away.
- Install: The curl command uses a newer Python when `python3` is older than 3.10, as Apple's is, and says what to install when there is none.
- Weather: A day that is mostly rain with a little snow is called rain in the daily forecast. Before, a single hour of snow could make it "Light snow, Snow 1.3″" when the 1.3″ was nearly all rain. A day is called snow when at least half of what falls is snow, or when an inch (2.5 cm) of snow is forecast.
- Weather: The forecast in words no longer takes an hour of snow or rain at the end of its 24 hours for a lasting change.
- Weather: Alerts in Canada no longer include ones that Environment Canada has ended.
- Weather: The wind and rain bars under the hourly chart no longer have gaps between their rows in terminals that space lines more widely than the font.
- Weather: The freezing line and the midnight lines stay in line with the rest of the hourly chart in terminals that draw braille wider than a character cell.
- Maps: The light on the terrain comes from the northwest. Before, it came from the southeast, and valleys could look like ridges.
- Maps: The globe no longer shows land in places that are open sea, such as southeast of Cape Cod.
- Maps: In terminals with 16 colors, water in the street map no longer spills over the land beside it.
- Radar: Where the weather model has no temperature or wind, none is shown. Before, it was shown as 0°C or calm.
- Tides: In Queensland, a gauge with no predictions for this year is no longer chosen as the nearest.

## 2.15.2 — 2026-12-24

- Weather: Alerts in Japan are current again, and include the Level 4 and landslide warnings. The file linecast read stopped changing on May 28, 2026, so it showed that day's alerts and no new ones. By [@jmanuellb](https://github.com/jmanuellb) in [#186](https://github.com/ashuttl/linecast/pull/186).

## 2.15.1 — 2026-12-21

- Install: Corrected the address in the README's curl command, which pointed to a GitHub account that does not exist.
- Radar: With the temperature or the wind layer on, the popup under the pointer shows the temperature, the wind, and the gusts together. Before, it showed only the layers that were on. Suggested by [@nkh](https://github.com/nkh) in [#168](https://github.com/ashuttl/linecast/issues/168).
- Tides: The footer shows the water temperature measured at the station, at NOAA stations that have a sensor. Suggested by [@nkh](https://github.com/nkh) in [#169](https://github.com/ashuttl/linecast/issues/169).
- Radar: With the temperature or the wind layer on, the popup under the pointer shows the sea surface temperature over the sea, from Open-Meteo's marine model. ([#169](https://github.com/ashuttl/linecast/issues/169))
- Weather: Alerts are shown in the Netherlands again. The country's MeteoAlarm feed had grown larger than linecast would read, so no alerts appeared there. ([#179](https://github.com/ashuttl/linecast/issues/179))
- Weather: Fixed a bug where a MeteoAlarm warning that had expired could hide one still in force with the same text.
- Tides: The waves and swell in the footer stay current in a window left open. Before, they were read once, when it opened.
- Tides: In a narrow window, the station's name and the Moon's phase shorten to fit the top line. Before, the end of the line was cut off.

## 2.15.0 — 2026-12-20

- Weather: The forecast in words gives rain and snow in the day ahead to the hour, and says when they stop. A chance of rain is still given by the part of the day.
  - "Rain likely starting in a couple hours." is now "Rain likely from 5pm to 8pm."
  - "Light rain starting tomorrow afternoon." is now "Light rain from 1pm to 7pm tomorrow."
  - "Light rain likely starting soon." is now "Light rain likely starting soon, ending around 4pm."
- Weather: The snow total is part of the sentence about the snow, and under an inch is given in words.
  - "Snow likely tomorrow morning. About 0.4 inches of snow by tomorrow morning." is now "Snow likely from 7am to 10am tomorrow, less than an inch in all."
  - "Snow ending overnight. About 3 inches of snow by tomorrow morning." is now "Snow ending around 2am after about 3 inches more."
- Weather: The forecast in words gives a freeze and the wind of the same night in one sentence, and gives the low only when it is 25°F (−4°C) or colder. On a December night in Westbrook, Maine:
  - English: "Gusts to 39 mph tonight. Below freezing then, down to 31°." is now "Temperatures below freezing tonight, with gusts to 39 mph."
  - German: "Heute Nacht Böen bis 63 km/h. Dabei Frost bis −1 Grad." is now "Heute Nacht leichter Frost, dazu Böen bis 63 km/h."
  - French: "Rafales jusqu'à 63 km/h cette nuit. Gelées également, jusqu'à −1°." is now "Faibles gelées cette nuit, avec des rafales jusqu'à 63 km/h."
- Weather: Rain and snow are given for the hour they fall in. Before, the forecast in words, the hourly chart, and the day's popup showed them an hour late. The hourly values in `--json` are unchanged, and stay as Open-Meteo stamps them, at the end of the hour.
- Weather: "In about an hour" in the forecast means 45 to 90 minutes away, and "in a couple hours" means up to two and a half hours away, with the hour named after that. Before, the first could mean two and a half hours and the second four.
- Weather: The forecast in words names noon and midnight in more languages, and Arabic and Hebrew write the hour as "17:00" instead of "17h".
- Weather: The forecast in words is corrected in several languages. Polish says that snow will last the night, where before it could be read as lying on the ground. Latvian calls moderate showers "īslaicīgs lietus" and keeps "lietusgāzes" for heavy ones, Icelandic calls light showers "dálitlar skúrir", and Indonesian writes the hour as "pukul 07.00". Swahili and Amharic, whose day turns at dawn, give tomorrow's small hours as tonight's.
- Location: More towns are named, such as Alice Springs and Celebration, Florida. A place outside any town is named by its county, state, or region, such as Osceola County, Florida or Yukon, Canada. Before, both could be shown as coordinates.
- Doctor: `linecast doctor` shows the newest version on PyPI beside the one you are running. Suggested by [@ashugg](https://github.com/ashugg) in [#175](https://github.com/ashuttl/linecast/issues/175).

## 2.14.1 — 2026-12-05

- Radar: Dragging the globe is about three times as fast, and the map no longer smears while it turns or for a moment after you let go. ([#172](https://github.com/ashuttl/linecast/issues/172))
- Radar: A view centered on the far side of the planet from a continent, such as Fiji or Hawaii, shows its sea again. 2.14.0 drew it as land.
- Radar: The map redraws sooner after a zoom, and each frame is about a fifth the size it was, which shows most over SSH or in tmux.
- Radar: State and province lines drop out of a wide view, where they ran together, and leave the country borders.
- Radar: With the wind layer on (`W`), the header and the popup under the pointer give the gusts beside the wind speed, where they blow harder than it. Suggested by [@nkh](https://github.com/nkh) in [#169](https://github.com/ashuttl/linecast/issues/169).
- Radar and maps: Quitting while the view is still loading returns to the shell at once. On a slow connection it could wait for the tiles on their way, and sometimes left an error behind. Found by [@nkh](https://github.com/nkh) in [#173](https://github.com/ashuttl/linecast/issues/173).

## 2.14.0 — 2026-12-03

linecast speaks ten more languages: Latin, Catalan, Croatian, Estonian, Latvian, Lithuanian, Irish, and Filipino, and, as experiments, Urdu and Amharic. In every language the command line now follows along, so help pages, the settings commands, `doctor`, and error messages are no longer in English. The Moon's calendars, the map's seas and lakes, and more of the sky are named in your language as well.

Weather's hourly chart has a strip for the wind gusts and a line at the freezing point, and it shows more hours in a wide window.

Radar draws its map as a patch of the globe, as maps does, so a wide view in the north keeps its shape.

Changes you may notice:

- Languages: Latin. `linecast language la`, or `--lang la` on any command, puts every view in Latin, with ordinary dates and digits and place names as Vicipaedia has them (Londinium, Novum Eboracum). The Moon's panel numbers the day of the Moon as the Martyrology does, luna I to luna XXX. No Latinist has read it yet; corrections are welcome in an [issue](https://github.com/ashuttl/linecast/issues).
- Languages: Catalan, Croatian, Estonian, Latvian, Lithuanian, Irish, and Filipino. Each takes its weather words from its own country's forecasters, and a terminal locale in the language chooses it, as does `linecast language` or `--lang` with `ca`, `hr`, `et`, `lv`, `lt`, `ga`, or `tl`. [docs/languages.md](docs/languages.md) has a section on each.
- Languages: Urdu (`ur`) and Amharic (`am`), both experimental. Urdu is laid out right to left and shows the Islamic calendar beside the Moon by default; Amharic's forecast sentences tell the hour in Ethiopian time. No native reader has checked either yet, and corrections are welcome in an [issue](https://github.com/ashuttl/linecast/issues).
- Languages: The command line follows the language: `linecast --help`, every command's `--help`, the settings commands, `doctor`, `link`, and the errors a command ends with before a view opens.
- Languages: `--lang` works on every command, before or after its name: `linecast --lang ja --help`, `linecast wind --lang ja`. `linecast language` lists each language under its own name (日本語, Français, فارسی).
- Moon: A calendar read in another language uses that language's words. The Islamic calendar in Turkish reads 16 Ramazan 1447 and Kurban Bayramı, the Hebrew calendar in French Roch Hachana, and the Chinese calendar in Japanese 旧暦1月17日, where each read in English before.
- Moon: The Chinese calendar's solar terms follow a published source in the language where one names them, in French, Italian, Portuguese, Romanian, Arabic, Polish, Greek, Hungarian, Norwegian, Ukrainian, Indonesian, and Finnish. Swahili, which has no names of its own for them, gives them in pinyin.
- Moon: The Hawaiian, Samoan, CHamoru, and Refaluwasch calendars are checked against the Western Pacific Regional Fishery Management Council's 2027 lunar calendars, through January 2028.
- Moon: In Pakistan and Ethiopia, the month view opens the week on Sunday.
- Maps: Seas, bays, and lakes are named in your language where a source names them, so the Japanese globe reads 太陽は太平洋の上空.
- Maps: Cities and waters are named in the ten new languages and in Thai, Romanian, Danish, Norwegian, Finnish, Czech, Slovak, Icelandic, Welsh, Swahili, and Esperanto, such as กรุงเทพมหานคร, Kodaň, and Llundain.
- Maps: The shading for built-up areas is downloaded from `linecast-tiles.ashuttleworth.com`, behind Cloudflare's cache, instead of an address meant for development.
- Sky: The new languages, all but Amharic and Filipino, name nearly every constellation, such as Ossa Major, Veliki medvjed, and An Béar Mór.
- Sky: Galaxies, nebulae, and clusters carry their names in 20 more languages, and regional variants read their base language's names instead of English.
- Sky: Asterisms such as the Summer Triangle and Orion's Belt are named in Greek, Hebrew, Arabic, Indonesian, Thai, Icelandic, Welsh, the Nordic languages, and Portuguese where those languages' own sources name them.
- Sky: Welsh names 26 constellations, up from eleven, and Sirius and Capella. In Swahili, Leo and Gemini are Simba and Mapacha.
- Weather: A strip of grey blocks under the hourly chart shows the wind gusts hour by hour, on a scale that is the same everywhere and full at 80 km/h (50 mph). The blocks fade as the wind drops, so a calm stretch leaves the row empty. Hover over it for the wind and gusts; in a window too short for the strip, the chart's own pop-up gives them. Suggested by [@nkh](https://github.com/nkh) in [#156](https://github.com/ashuttl/linecast/issues/156).
- Weather: The wind labels on the hourly chart give the gust speed, and appear where gusts pass 40 km/h (25 mph).
- Weather: A dotted line marks the freezing point across the hourly chart when the forecast comes within a few degrees of it.
- Weather: The hourly chart shows more hours when there is room for them, so a wide terminal shows more days instead of stretching two across it. In the seasons when sunrise is late and sunset early, the hours sit a little closer together.
- Weather: Hovering over the cloud strip gives the hour's cloud cover, and over the rain bar its amount and chance of rain, however small.
- Weather: The rain bar keeps its height when only light rain is forecast, so the empty space above a shower shows how light it is.
- Weather: After half an inch of rain or 5 cm of snow, the prose gives the last day's total even on a day with a lot else to say.
- Radar: The map is drawn as a patch of the globe, as `linecast maps` draws it, so a wide view far from the equator no longer stretches the north. Greenland is its true size beside Europe, and zooming out now goes as far as the whole planet. Suggested by [@nkh](https://github.com/nkh) in [#163](https://github.com/ashuttl/linecast/issues/163).
- Radar: Dragging the map turns it under the pointer as you move, where it used to slide the last picture and redraw when you let go.
- Radar: Click the place name or press `l` to change location, as in weather and tides. Press `/` to search for a place.
- Contributors: CONTRIBUTING.md says where the sky's and the map's names live and what a new name needs.

Fixes:

- Languages: Map and radar credits, a tide station's stand-in name, the loading word, an unnamed alert, and the sky's magnitude label are translated; the sources' names and licences stay as written.
- Languages: In Russian, Ukrainian, Czech, Slovak, and Greek, Hijri, Hebrew, and Solar Hijri dates put the month in the form a date takes (16 рамадана). In Japanese, Korean, Chinese, and Hungarian, the month view's title for those calendars gives the year first.
- Languages: In Persian, Arabic, and Hebrew, flags, commands, and paths in help text read as typed. Japanese and Chinese help text wraps between characters instead of stranding a Latin word on its own line.
- Languages: Vietnamese festival names take a capital on the first syllable only (Tết Nguyên đán), as Vietnamese sources print them. Finnish sets the percent sign off with a space (73 %). Indonesian is listed as Bahasa Indonesia.
- Languages: Slovak snow totals say "by tomorrow morning" where they said "by tomorrow noon", European Spanish and Portuguese no longer borrow the Latin American wording in three notices, and the Icelandic calendar's moons are no longer called full moons in Indonesian.
- Languages: `linecast --help` lists the regional variants, pt-PT, es-ES, fr-CA, and zh-HK, beside their base languages.
- Doctor: Separators, file sizes, and counts are written as the language writes them, so Greek no longer joins phrases with its question mark and French gives sizes in octets.
- Maps, Radar: Fixed a bug that drew a city's dot at the far end of its name, off the city, where the name is written from right to left.
- Maps, Radar: Fixed a bug that reversed the map's shading behind a name written from right to left.
- Radar: In a narrow window the credit shortens to the source's name and licence instead of running off the edge.
- Tides: A data source's name too long for a narrow window's footer is cut to fit.
- Tides: Queensland's high and low waters no longer read five minutes early when the water stands level across two readings.
- Tides: On the night the clocks change, `tides --json` gives the water every half hour as it passes: the repeated hour appears twice and the skipped hour not at all. Contributed by [@kevincommits](https://github.com/kevincommits) in [#165](https://github.com/ashuttl/linecast/pull/165).
- Sky: On the night the clocks change, a search for something below the horizon gives the right time for its rising, and Enter goes to it. Contributed by [@kevincommits](https://github.com/kevincommits) in [#166](https://github.com/ashuttl/linecast/pull/166).

## 2.13.1 — 2026-11-25

- Weather: Hovering an hour shows its wind from a lighter breeze than before, and its gusts when they are strong.

## 2.13.0 — 2026-11-20

linecast speaks Welsh. The rest of this release is smaller: the map shows the beds of the Great Lakes and Lake Baikal, each live view titles its window, and the Moon's views are faster.

Changes you may notice:

- Language: Welsh. `linecast language cy`, or a terminal locale in Welsh, puts every view in Welsh, and the sky gives eleven constellations their Welsh names, such as Yr Arth Fawr and Llys Dôn. If it reads oddly, please open an [issue](https://github.com/ashuttl/linecast/issues).
- Maps: Terrain maps and the globe show the depths of the Great Lakes and Lake Baikal instead of one flat blue.
- Maps: Map tiles decode faster. Contributed by [@dexhunter](https://github.com/dexhunter) in [#150](https://github.com/ashuttl/linecast/pull/150).
- Live views: Each view sets the title of its window, tab, or pane to its command, its place, and linecast's name, such as "weather — Portland, Maine — linecast", and puts the terminal's own title back when it quits.
- Live views: Text is measured faster, so every frame is drawn a little sooner. Contributed by [@dexhunter](https://github.com/dexhunter) in [#148](https://github.com/ashuttl/linecast/pull/148).
- Moon: The month calendar redraws faster as the pointer moves over it, and moonrise, moonset, and the phases are found faster in every view that shows the Moon.
- Moon: On a light theme, the month view is drawn on the terminal's own background instead of a dark one.
- Persian, Hebrew, Arabic: Live views repaint faster.

## 2.12.0 — 2026-11-06

Most of this release is the map. Panning, zooming, and turning the globe are smoother, the first frame appears sooner, and the map keeps building while you drag it, so the ground arrives under your hand rather than after you let go. A map that comes to rest after a pan stays put, with its names where they were. Zoomed in to a town, the terrain map carries the street map's roads and names over the relief. The globe's ice and tundra come from better data.

Changes you may notice:

- Maps: Street and terrain views are built on a second interpreter, which leaves the first free to draw. A drag builds the ground ahead of the hand, the frames stay smooth while it does, and the first frame comes up sooner. Set `LINECAST_MAPS_WORKER=0` to build in one process as before.
- Maps: A street or terrain map slides as you pan it and stays where you leave it, instead of being redrawn about its new center when it comes to rest. Street names, shields, and place names keep their positions too; a name is placed afresh only when the ground it stood on has left the view. The map is rebuilt only after a long pan or a jump to another place.
- Maps: Zoomed in to a town, the terrain map carries the street map's roads, railways, and names over the shaded ground, and the pointer names a road as it does on the street map. The built-up tint there is one tone.
- Maps: Daylight and clouds show on the globe and at continental scale, and fade out as you zoom in. Press `S` or `c` as before; the header names them while they show.
- Maps: `--view now` brings the header, footer, and labels back when you zoom in to the ground, unless you also gave `--no-text`. With the text hidden, the first thing you do to the map shows the keys that bring it back.
- Maps: The globe and zoomed-out terrain maps draw the world's glaciers from data bundled with linecast, so the icefields along Alaska's southern coast and in the Himalaya, Andes, and Alps show, and show offline.
- Maps: Terrain maps draw tundra, such as Alaska's North Slope, Canada's Barren Grounds, and the Scandinavian mountains, in tundra colors instead of the green of the forest.
- Live views: Each frame sends the terminal only the rows that changed, so moving the pointer over a map, or watching a toast or the clock, costs a fraction of what it did.
- Weather: The month view opens on the current month instead of the previous one. Press space or `n` to return to it.
- Weather, tides: The bottom row says `v switch view` when there is room for it.

## 2.11.0 — 2026-10-24

Much of this release is about what linecast does when things go wrong. When the network is slow or stops answering, or a service is down, linecast gives up sooner and says what it couldn't load, instead of showing an empty view or a misleading message. A view that failed to load tries again by itself, and when a server refuses a request, maps and radar wait before asking again instead of asking on every mouse movement.

The Sun and the Moon are now computed the same way in every view. Sunrise and sunset agree across weather, tides, maps, and sunshine, and the moon and sky views agree on when the Moon is up.

Changes you may notice:

- Sunshine: Sunrise, sunset, and the Sun's height are more accurate, so times may differ by a minute or two from the last version.
- Moon and sky: The Moon, stars, and planets count as up from the moment they rise, and both views give the Moon the same altitude. In `sky --json` the Sun is up from sunrise.
- Moon: South of the equator, the Harvest Moon is the full moon nearest the March equinox, which begins autumn there, and the Hunter's Moon is the one after it. The other traditional names, such as the Snow Moon and the Strawberry Moon, follow North American seasons and are no longer given there.
- Weather: The month view's temperature colors are easier to tell apart, and its departure legend says the numbers are measured from the average. The departure view gives each day's average departure at the right, in blue or red, instead of its low and high. Press `m` to switch between temperatures and departures; `c` still works. Reported by [@nkh](https://github.com/nkh) in [#141](https://github.com/ashuttl/linecast/issues/141).
- Weather: The dashboard's "above avg" and "below avg", and the averages in `--json`, are taken over the two weeks around the date, as the year and month views take theirs, so the three agree and the average no longer jumps by a few degrees from one day to the next. On 29 February, the average draws on all ten years instead of the two or three leap days.
- Weather: `--oneline` gives the humidity or the dew point, by name, only when the dashboard's header does: when the air is very damp, very dry, or muggy. It no longer always ends in "💧32%", which read as a chance of rain.
- Location: Every view names a saved location by the name it was saved under, when linecast is in the language it was saved in.
- Location: The location menu's search lists towns and cities before the businesses and landmarks in them, so "New York City" starts with New York.
- Location: `linecast location Kyoto` sets the location, as `linecast location set Kyoto` does, and a name of several words needs no quotes.
- Command line: A search that finds nothing, with `linecast location search`, `--search`, or `tides --search`, says so on stderr and exits with status 1, as `--location` and `--station` do. `--json` with `--oneline` is an error instead of printing the JSON alone, and a mistyped command such as `linecast wether` suggests the nearest one.
- Help: `--emoji` and `--month-temperature` are no longer listed, since `--icons emoji` and `--month` do the same. Both still work. Radar's `--help` explains `--layer`, `--layers`, and `--theme` more clearly, and `linecast calendar` names every language that brings its own calendar, including Arabic and Hebrew.
- Doctor: A saved setting that linecast can't read, such as `"units": "metrik"`, is marked "(ignored)" on the settings line. A service that is limiting requests or failing is no longer reported as ok.
- Completions: Shell completion treats a short name such as `sunshine` as linecast's only when `linecast link` created it or an alias points it at linecast, so another program with the same name keeps its own completions. Reported by [@jmote](https://github.com/jmote) in [#20](https://github.com/ashuttl/linecast/issues/20).

Fixes:

- Offline and slow networks: When the network stops answering, moon, sunshine, and sky open sooner, the live map opens at once, and tides, radar, and maps give up sooner.
- Offline and slow networks: Radar says it is unavailable instead of showing an empty map with "0% echo", which read as clear skies. Tides says it couldn't load the tides, in your language, instead of saying there is no station nearby, and weather says the forecast couldn't be fetched as soon as it knows. `tides --print` with `--month`, `--year`, or `--makeup` exits with an error instead of printing an empty view.
- Offline and slow networks: Tides' month and year views try again after a failed download instead of staying empty until linecast is restarted, and the globe fills in clouds it couldn't download shortly afterwards. When a tile server refuses or the network is down, maps and radar's temperature and wind layers wait a moment before asking again.
- Offline and slow networks: Predictions for Canadian and Queensland stations still show offline the day after they were fetched, and NOAA predictions saved from an earlier run show at once instead of after a wait for each month.
- Clock changes: Tides' day chart and month view no longer jump at the hour the clocks change, and the day chart shows the repeated hour twice in autumn. Canadian stations' month views no longer run an hour ahead in spring.
- Clock changes: Sunshine's day view and `--oneline` are no longer an hour off between midnight and 2 a.m. on the night the clocks change. On Windows, moon and sky times for a date past a clock change use that date's offset instead of today's.
- Midnight sun and polar night: Weather's chart no longer shows a sunrise or sunset at midnight, or darkens under the midnight sun, and the month views of weather and tides no longer show a midnight sunrise. `weather --json` gives those days no sunrise or sunset, as `sunshine --json` does.
- Weather: Changing the precipitation units no longer shows the last forecast's millimeters as inches, or its inches as millimeters.
- Tides: Stations from TICON-4 show night shading, and at every station the shading begins and ends at sunset and sunrise, where it could be up to half an hour off. At stations measured from mean sea level, such as the global tide model's, the month view no longer highlights every low as a minus tide.
- Tides: `--station` accepts the Canadian Hydrographic Service's five-digit codes, such as 00490 for Halifax, and NOAA IDs that begin with letters, such as TEC1603 for Troy, New York. `--search` finds any NOAA station by its ID, and `--station` takes a name as `--nearby` lists it, such as "PORTLAND, ME".
- Tides: With a TideCheck key, each station uses one request a day of your allowance, whichever views you open, instead of up to four. Queensland's year view loads much faster.
- Radar: The newest NEXRAD frame no longer stays empty when the Iowa Environmental Mesonet is late to publish it. While a frame loads, the frame nearest it in time stands in.
- Radar: Dragging the map across the edge of the lower 48 no longer freezes the view, or leaves it blank on the way back when a radar source has stopped sending tiles.
- Radar: For a location set somewhere else, such as `--location Tokyo`, frame times and warning expiries are in that place's time, as sky and sunshine show it, instead of your computer's.
- Maps: Fixed a crash when the map zooms far out while moving only a short way, such as pressing `n` near home at street zoom after starting on the globe. The live map reaches places beyond 80 degrees of latitude, such as Alert, Nunavut.
- Maps: Panning east across the 180th meridian keeps the map on screen, and flicking the map several times in a row loads one view at a time, so the motion stays smooth. The globe's clouds are cleared from the cache after a day, even if radar is never opened.
- Moon: In a small month grid, each new, quarter, and full moon shows its phase on the day it falls.
- Sky: `--at` with something below the horizon says when it rises, instead of framing an empty sky: in the live view's search panel, where you can press Enter to go to that moment, or on its own line with `--print`. A misspelled name gets a suggestion.
- Sunshine: In a narrow window, the line under the arc leaves out the change in day length, then the day length, instead of running past the edge and cutting off the sunset. Below 30 columns, the view fits the window.
- Location: Place names ending in "UK" or "USA", such as `--location "London, UK"`, are found, and so are names typed without commas, such as "portland maine" or "Kyoto Japan". "Portland ME" is Portland, Maine, not a park in Oregon.
- Location: A misspelled name, or the name of a café, is looked up as the location menu looks it up instead of finding nothing. Coordinates off the planet, such as `100,200`, are refused with the ranges latitude and longitude run in. A damaged location cache no longer stops every command with an error.
- Language: The Romanian forecast in words says "101 grade" rather than "101 de grade", as Romanian counts 101 to 119 like 1 to 19. In Icelandic, sunshine's day counts take the singular after 21, 31, and every other number ending in 1 but 11, as in "eftir 21 dag".
- Live views: Resizing the window resizes the view even with `COLUMNS` and `LINES` exported in the shell. A view left open does far less work while it waits.
- Live views: Quitting with Ctrl-C while a frame is drawing no longer leaves some terminals frozen for a moment, and quitting as a download finishes no longer prints an error afterwards. The help panel in weather and tides starts the location menu's rows in lower case, like the rest.
- Print: A command run in the background, such as `linecast moon --oneline &`, no longer stops with "Stopped (tty output)". Output is UTF-8 even where the locale asks for another encoding, instead of ending in an error.

## 2.10.3 — 2026-10-20

- Units: `linecast wind` sets the unit for wind speeds in weather and radar: km/h, m/s, mph, or knots, whatever the other units and the language. `--wind-units` sets it for one run. Suggested by [@nkh](https://github.com/nkh) in [#135](https://github.com/ashuttl/linecast/issues/135).
- Radar: With the temperature or wind layer on, hover over the map to read the temperature or wind speed there. The header adds the wind at the center of the view.
- Radar: With the temperature layer on, the faint edges of rain and cloud fade into the temperature colors rather than the background.

## 2.10.2 — 2026-10-15

- Weather: Official alerts in Australia, from the Bureau of Meteorology, matched to your forecast district. Flood, marine, and tsunami warnings are not shown.

## 2.10.1 — 2026-10-09

- Weather: The forecast paragraph mentions sharp changes in the highs ahead: “It will get up to 86° tomorrow afternoon. Cooler on Sunday, then warmer again on Monday.”
- Weather: Warnings from Met Éireann show again in Ireland after a change to the Met Éireann API URLs.
- Weather: Warnings for Croatia's inland counties are matched to your location by region, as the coastal ones are.
- Tides: Fixed daylight shading and measured water at Canadian stations on Linux systems without the legacy time zone names, such as Debian 13.

## 2.10.0 — 2026-10-03

Weather gains a month view of hourly temperatures, with sunrise and sunset and a comparison with the ten-year average. Browse the past ten years and the current year so far, and hover to see how warm or cold an hour was for the time of year.

Tides gain month and year views and a view of what moves the tide. The month helps you find low water in daylight; the year compares predictions with measurements where available. “What moves the tide here” shows how the Sun and Moon shape the tides through a month, a year, and the Moon's long cycle. Coverage expands to Japan, Norway, and about 1,200 more gauges around the world.

The Moon has a new layout, with its phase, rise and set times, and calendar information around a centered disc. linecast now speaks Hungarian and Slovak, with experimental Hebrew and Modern Standard Arabic alongside Persian.

New this version:

- Weather: Hover over a daily temperature bar for an hourly graph. The forecast makes rain, snow, and wind easier to pick out, and the temperature colors distinguish more extreme heat and cold.
- Weather: `--prose` prints the forecast paragraph in your chosen language and units. Add `--oneline` to include the current conditions above it.
- Tides: The hourly chart shows up to 72 hours in wider terminals. Predictions from the global model are available beyond the coming week.
- Tides: Station search accepts names without accents: `tromso` finds Tromsø.
- Moon: `--month` opens the calendar; `--grid` still works. `--calendar icelandic` adds the old Icelandic calendar and its named days and moons, and is the default in Icelandic.
- Views: Press `t` to hide the surrounding text in moon, sunshine, and maps, or start with `--no-text`. Sunshine keeps the location and clock; maps also hides the crosshairs.
- Maps: `--view now` opens a slowly rotating globe with daylight and clouds, with text and labels hidden. Press `r` to stop or resume rotation.
- Print: `--width` and `--height` size a static view in columns and rows or percentages of the terminal, including for shell startup greetings.
- Language: Greek and Turkish capitals follow local spelling, more languages use sentence case for Moon phases, and Japanese maps use kana place names.

Fixes:

- Clock changes: Corrected tide times, Moon phase dates and countdowns, and tomorrow's sunrise and sunset in `sunshine --json` around daylight saving changes.
- Sunshine and Moon: Corrected rise and set information at high latitudes, including polar night and midnight sun. Hebrew and Islamic calendar dates no longer change at noon during polar night.
- Sunshine and sky: Corrected the Sun's seasonal height and the names for dawn and dusk south of the equator.
- Weather: Corrected rain and snow amounts in the forecast and the last 24 hours. The forecast keeps the snow total when snow turns to rain, and distinguishes blowing snow from falling snow.
- Weather: Showers separated by a dry spell are no longer described as lasting through the day. Temperatures just below zero no longer read “-0°”.
- Weather: Alert times keep their minutes on the 12-hour clock, and Canadian alerts show their times on Python 3.10.
- Weather: Missing historical data no longer appears as dry months or produces misleading rainfall comparisons in the year view.
- Weather: A problem fetching alerts no longer prevents the forecast from opening; it reports that alerts are unavailable.
- Moon: Corrected Blue Moon identification and the Moon's age. Countdowns in their last day show hours and minutes.
- Moon: Calendar dates and observances are easier to read, and phases stay beside the right dates in short windows. Nerd Font phase icons show correctly on light backgrounds.
- Sunshine and sky: `sunshine --oneline` shows the correct Moon phase near new and full moons. `sky --oneline` follows the chosen `--culture`.
- Tides: Fixed gaps in charts for places with very small tides. TideCheck charts show the full predicted curve.
- Tides: Fixed failures to find tides near Vancouver's Second Narrows. Station searches can continue when one tide service fails.
- Tides: High and low tide times remain legible over the chart, and wave and swell information fits narrow windows.
- Maps and radar: Fixed missing areas near the 180th meridian, including Fiji and the Aleutians, and directions across it opening on the whole planet.
- Maps: Street and terrain views recover from failed downloads, and a damaged map tile no longer blanks the whole street view.
- Maps: City names stay more stable while the globe rotates. Search no longer repeats a city or misses a result when Enter is pressed before suggestions arrive.
- Maps: Directions say when no route exists between two places. Printed routes keep your location marker in the right place.
- Maps and radar: Corrected keyboard help and restored radar's `A` key for alerts. The mouse wheel moves through an open radar theme menu, and invalid `--zoom` values give a clear error.
- Language: Fixed crashes and incorrectly ordered or unjoined letters in right-to-left place names and printed output.
- Language: Thai text keeps its vowel and tone marks, and Chinese, Japanese, and Korean labels fit correctly. Map elevations and tide summaries follow the chosen language.
- Language: Language selection respects `LC_ALL` and `LANGUAGE`, and saved settings accept codes such as `zh_Hant` and `es-419`.
- Live views: Fixed footer flicker on mouse hover in tmux and inconsistent colors after a terminal theme change.
- Live views: Ctrl-Z returns control to the shell, `fg` resumes the view, and Ctrl-C quits promptly during loading or printing. Pressing Esc while moving the mouse no longer moves the sky unexpectedly.
- Location: Coordinates beginning with a minus sign work on Python 3.13 and older. Moon, sunshine, and sky can open with a saved location offline, place names remain available, and Canadian tides keep their last predictions.
- Settings and storage: Setting commands leave unreadable configuration files intact and preserve links to files in a dotfiles repository. Old cached data is removed automatically to limit disk use.
- Tools: `linecast link` explains when its destination is unwritable. `linecast doctor` now checks the airport reports and the weather alert service for your country.

## 2.9.3 — 2026-09-30

- Tides: A TideCheck key can be kept in `config.json`, under `tidecheck_key`, as well as in the `LINECAST_TIDECHECK_KEY` environment variable.

## 2.9.2 — 2026-09-27

- Weather: Fixed the year view showing only the last week for places ahead of UTC, such as Sydney, for part of each day.

## 2.9.1 — 2026-09-27

- Weather: Fixed a bug that could leave the year view showing the previous place's year after changing location, most often after searching for a new place.

## 2.9.0 — 2026-09-27

Weather can show the year so far: each day's high and low against the last ten years, and each month's precipitation against its average. The forecast in words says when snow, ice, and rain change over, and takes what is falling now from a nearby station.

New this version:

- Weather:
  - `--year`, or `v` in the live view, shows the year so far, [après Tufte](https://www.edwardtufte.com/notebook/new-york-city-weather-chart/): each day's high and low against the average and the extremes of the last ten years, and each month's precipitation as a running total against its average. The chart highlights where the temperature went above or below the average, and `c` switches it to the temperature colors from the main weather view or to plain.
  - The forecast in words says when snow changes to rain, when rain or snow changes to freezing rain, and when freezing rain changes back, without calling an hour's flip between rain and snow a change. After snow changes to rain, the snow total is given for when the snow stops.
  - The forecast in words says what is falling now before what it turns into, and no longer leaves out heavy drizzle turning to rain: "Heavy drizzle now, becoming rain soon, ending around 11:00."
  - Where the current conditions come from a nearby weather station, the forecast in words takes what is falling now from the same report, so it agrees with the header.
  - In the US, where a nearby airport station measures precipitation, the forecast in words gives what its rain gauge caught in the last 24 hours in place of the model's estimate.
  - Where there is room, the daily forecast gives each day's date and names its weather beside the icon, and "Today" is spelled out.
  - The daily forecast gives a snowy day's snowfall rather than the water it melts to: "Snow 3.5″", not "Snow 0.50″".
  - In Canada, the humidex and the wind chill take the place of the feels-like temperature, in English and French, as Environment Canada reports them.
  - The credit line is shorter, and says when and where the current conditions were observed: "Observed at 7:51a from Portland Intl Jetport, 4 mi away." The help panel keeps the full credits.
  - An alert already in effect gives only its end time.
  - Conditions are named in sentence case in English and Indonesian: "Light showers", not "Light Showers".
  - `--json` adds `narrative`, the paragraph under the graph as the view reads it, and marks a forecast from an earlier day as `stale`. Each hour now carries humidity, dew point, gusts and snowfall.
- Language:
  - French sets the percent sign off with a space ("40 %"), names the Moon's phases in sentence case, and uses the standard term for snow grains, "neige en grains".
  - Canadian French calls the mouse wheel a "roulette", gives the chance of rain as a "probabilité", and names the Blackfoot sky culture "Pieds-Noirs". French for France keeps "Blackfoot", because there "pieds-noirs" means the European settlers of colonial Algeria and their descendants.
  - The maps give route distances in the language's own units in Persian, Russian, Ukrainian, and Thai: "۲۴۰ متر", not "۲۴۰ m".
  - The translations are now in one file per language, with notes on what each string is for, so a translation is easier to correct or add. CONTRIBUTING.md explains how.
- Install: For machines without a package manager, each release on GitHub has all of linecast in one file, `linecast.pyz`. It runs with Python 3.10 or newer and says when a newer release is out. Suggested by [@sobjey9](https://github.com/sobjey9) in [#89](https://github.com/ashuttl/linecast/issues/89).

Fixes:

- Weather: Fixed a unit-conversion bug that showed snow amounts in imperial units at about two-fifths of the real amount, both in the forecast and in the last 24 hours, and could leave light snow out of the forecast entirely.
- Weather: Fixed the word order of an alert's end time in Japanese, Korean, Finnish, and Turkish: "日 20:00まで", not "まで 日 20:00", and "Paz 20:00'ye kadar", with the dative ending that the time takes when it's read aloud.
- Weather: Fixed a bug that could drop the label from the week's lowest temperature in the daily forecast at some window widths.
- Tides, moon, maps, sky: Fixed a bug that showed tide and wave heights, the Moon's age and countdowns, route distances, and star magnitudes with a decimal point in languages that write a decimal comma, such as "9.8′" for "9,8′" in Czech.

## 2.8.0 — 2026-09-25

linecast speaks Persian, its first right-to-left language, as an experiment. It also speaks Hong Kong Chinese, and has regional forms of Portuguese, Spanish, and French. The maps curve into the globe as you zoom out and glide as you move them. The forecast in words says more, and reads more naturally.

New this version:

- Language:
  - **Experimental:** Persian (`fa`). Weather, tides, sunshine, and the Moon read from the right, dates are in the Solar Hijri calendar, and numbers are in Persian digits. It works in Ghostty, Alacritty, and foot, but not well in the Mac's Terminal or iTerm2, and a native reader has not checked it yet. [docs/languages.md](https://github.com/ashuttl/linecast/blob/main/docs/languages.md) has the details.
  - In Persian, the Moon counts down to Nowruz and the year's festivals, and sunshine lists the times Iranian prayer timetables print.
  - Hong Kong Chinese (`zh-HK`), with the Hong Kong Observatory's words for the weather.
  - Regional variants for Portugal, Spain, and Canada: `pt-PT`, `es-ES`, and `fr-CA`. Spanish is now Latin American throughout.
  - Keys work with a non-Latin keyboard layout switched on, such as Persian, Russian, Greek, Hebrew, or Korean.
- Weather:
  - The forecast in words says more about what is coming and what is unusual, and should read more naturally in every language. If it reads oddly in yours, please open an [issue](https://github.com/ashuttl/linecast/issues).
  - Current conditions come from the nearest airport's report when one is close and recent.
  - Cloud cover is described on the National Weather Service's five-step scale, or the local weather service's terms.
  - In Canada, air quality is on Environment Canada's AQHI scale.
  - Wind is in metres per second in the languages whose forecasts give it that way.
  - In Japan and Ireland, only the warnings for your own area are shown.
  - When the alert service can't be reached, a line says so.
- Maps:
  - The street and terrain maps curve into the globe as you zoom out, and city names stay the same all the way.
  - The view moves smoothly: zooms ease, drags coast, and `w a s d` pan.
  - Panning and turning the globe are faster, especially over ssh.
  - The previous street view stays on screen while the next loads. Contributed by [@N30Yang](https://github.com/N30Yang) in [#117](https://github.com/ashuttl/linecast/pull/117).
  - City lights on the night side, from NASA's Black Marble.
  - Where a place has no name in your language, a local name in your script comes before the Latin one.
- Radar: Press `A` to hide or show the US warning outlines.
- Tides: Click the station name or press `l` to change location, as in weather.
- Moon, sky, maps, radar: Circles look round in wide and narrow fonts alike.
- Help: `--help` fits the terminal and groups flags into sections.
- Docs: The README is shorter, with the details in `docs/`. Old GitHub links to the pages that moved there no longer work.

Fixes:

- Maps, weather, sky, radar: Names in Hebrew, Arabic, Persian, and Urdu read right to left, with Arabic letters joined, instead of backwards.
- Weather: An alert's times are when its weather begins and ends, not when the bulletin was issued.
- Weather: Warnings are matched more precisely in MeteoAlarm countries, near Japan's prefecture borders, and in Croatia.
- Weather: The 24-hour rain total no longer counts an extra hour.
- Sky, moon: The stars line up with the Moon and planets. They had been about a third of a degree off.
- Moon: Equinox and solstice times are no longer a minute late.
- Maps: Zooming the globe no longer flashes a blank disk.
- Tides: A free TideCheck key stays within its fifty requests a day.
- Radar: The NEXRAD cache no longer grows without limit.
- Install: The curl quick-start accepts `sky`.
- Security: A TideCheck key is never sent to another server, text from a service can't send control sequences to the terminal, and a malformed map tile can't use excess memory.

## 2.7.0 — 2026-09-19

linecast speaks Turkish, Esperanto, Russian, Romanian, Czech, Greek, Swahili, and Chinese in the traditional script, twenty-eight languages in all, and sunshine can read the day in the halachic, Roman, Edo, Islamic, or Swahili hours. Weather lets you change location from inside the view.

New this version:

- Language: linecast speaks Turkish, Esperanto, Russian, Romanian, Czech, Greek, and Swahili. `linecast language tr`, `eo`, `ru`, `ro`, `cs`, `el`, or `sw`, or a terminal locale in one of them, puts every view in that language, and the sky names its constellations in each and its brightest stars where the language has its own names. Turkish search takes a dotless ı or a dotted i alike, so `yildiz` finds Yıldız, and Esperanto search takes the x-system, so `gxemeloj` finds Ĝemeloj. (If your terminal is set to the `eo` locale, please [reach out](https://github.com/ashuttl/linecast/discussions). I want to hear about it.)
- Language: linecast speaks Chinese in the traditional script. `linecast language zh-Hant`, or a Taiwan, Hong Kong, or Macau terminal locale, puts every view in traditional characters, with the Chinese calendar and the Chinese sky as `zh` has them. `zh` is the simplified script, as before.
- Language: More of each view reads in the display language: place names in weather and sky, units written as the language writes them, the Moon's almanac counsel, the tides footer, and Hong Kong's weather warnings in Chinese.
- Sunshine: The day can be read in a tradition's hours beside the civil clock. `linecast hours` saves a choice and `sunshine --hours` sets it for one run. HOURS.md describes each system and what it is checked against. Suggested by [@ylub](https://github.com/ylub) in [#95](https://github.com/ashuttl/linecast/discussions/95).
  - `halachic` reads the sha'ot zmaniyot and the zmanim from alot hashachar to tzeit, and `halachic-mga` reads them by the Magen Avraham.
  - `roman` reads the twelve horae and four vigiliae of Rome.
  - `japanese` reads the six koku of the Edo day and night, 明六つ to 暮六つ.
  - `islamic` reads the prayer times, Fajr to Isha, by the convention of the country shown or a named one, and counts down the fast in Ramadan. In Turkish the prayers are named as the Diyanet prints them, İmsak to Yatsı.
  - `swahili` reads Swahili time, saa moja at seven in the morning and seven at night, and is on by default in Swahili.
- Weather: Change location from the top-right menu, with search suggestions and the ten most recent places. Recent places are kept between runs and can be cleared, and the displayed place can be saved as the default for every view.
- Weather: The hourly graph defaults to `--temp-range auto`: the typical-year climate scale when there is room for it, and the forecast's own range when that scale would exceed 5°C (9°F) per row. Resizing the terminal reconsiders; `climate`, `forecast`, and `world` behave as before.
- Weather: The UV index appears under the hourly chart from UV 3, where sun protection is advised, rather than from UV 6. Suggested by [@GigaHanBaoBao](https://github.com/GigaHanBaoBao) in [#115](https://github.com/ashuttl/linecast/issues/115).
- Weather: The wind and UV readings under the hourly chart share a line when they would not overlap, so the chart gets a row more. In a short window the UV labels go first, then the wind row, then the cloud strip.
- Weather: The rain sentence says when the rain turns heavier: "Light drizzle becoming heavy rain around 23h, ending overnight", not just "Light drizzle ending overnight".
- Location: A typed place is named as the geocoder found it, such as "Tobermory, Ontario", rather than by the district around the point, and a region named for its city is no longer repeated: "Busan, South Korea", not "Busan, Busan, South Korea".
- Sky: The Chinese sky names its brightest stars in Chinese, such as 北极二, and names 星宿, 龟, and 平 among the asterisms.
- Maps: Street maps open faster, and panning to a new area no longer reconnects to the tile server each time. Contributed by [@N30Yang](https://github.com/N30Yang) in [#117](https://github.com/ashuttl/linecast/pull/117).
- Live views: The hint that points to the `?` panel reads `? help` rather than `? keys`, in every language. A hover chip goes away once the mouse has been still for a few seconds.
- Docs: The README is available in [Japanese](README.ja.md), and CONTRIBUTING.md says how a change gets into a release.

Fixes:

- Weather: A forecast from an earlier day is no longer read as today's. The historical comparison in the header, and the JSON's today and upcoming forecasts, use the current date, and the comparison is left off when the cached forecast no longer covers today.
- Weather: The day after the clocks change reads by the clock there. Sunrise, sunset, the hours, and the day and night tint of the hourly chart all ran an hour off.
- Weather: Startup waits at most 30 seconds for data providers and keeps whatever has arrived, and Ctrl-C exits cleanly while loading. A gap in the forecast or an odd answer from a warning feed no longer ends the view in an error, and a missing current temperature is left off rather than shown as 0°.
- Weather: The hourly graph's climate scale arrives reliably after a change of location, and scrolling back from either end of the chart responds immediately, even after extra wheel or arrow-key input at the limit.
- Weather: The prose forecast wraps its lines more naturally.
- Live views: Input that arrives while the terminal is busy drawing is painted once it is free, rather than waiting for the next input. Quitting with Ctrl-C no longer leaves the shell without echo or with stray text on the command line.
- Sky, maps: On Windows, Ctrl-C closes an open search field, and a second quits. It did nothing before. Found by [@cygnostik](https://github.com/cygnostik) in [#114](https://github.com/ashuttl/linecast/issues/114).
- Maps: Editing a search clears the old suggestions and cancels a pending Enter, so a changed query cannot send the map to an unintended place, and a result without coordinates no longer makes the whole search unavailable. Search remembers the selected language when a provider fails.
- Maps: Overlapping search and directions requests keep their rate limits, including after the computer wakes from sleep.
- Downloads: An incomplete compressed response no longer replaces cached data, and a response in several gzip members is read in full.
- Radar, maps, tides: A stale or damaged cache file is fetched again rather than kept, a damaged street tile is skipped rather than failing the view, and a failed prefetch waits before trying again.
- Radar: A location near the poles no longer fails to open.
- Tides: The header shows the range only when the window holds both a high and a low; a station with one low a day printed a negative range. A Canadian or TideCheck station whose details could not be fetched no longer ends the view in an error, and a place name in the header keeps the capitals its language gives it, such as "préfecture d'Osaka".
- Moon: On a short window, the month grid is no longer cut off.
- Settings: A hand-edited config.json that is not valid is ignored rather than breaking every command, and `--location` and `linecast location set` refuse coordinates that are out of range, such as 91,0.
- Language: A Norwegian terminal locale, nb_NO or nn_NO, puts linecast in Norwegian.
- Units: `WEATHER_UNITS` applies to the weather command alone, as the README says.
- Completion: Fixes to completion in bash, zsh, and nushell.
- Print: Piping `--print` into `head` ends quietly.

## 2.6.1 — 2026-09-16

- Completion: The bash and zsh completion scripts load again. Both have been failing since 2.5.0 due to flags with hyphens.
- Weather: The ten-year climate archive behind the "warmer than usual" line and the hourly graph's scale downloads at a quarter of its former size, as do the forecast and air quality. Every download now asks the server to compress its answer.

## 2.6.0 — 2026-09-15

- Weather: The hourly graph now keeps one scale from day to day: the range of a typical year where you are, taken from the hottest and coldest day of each of the past ten years. A hot day reaches the top of the graph and a cold one the bottom, and the graph no longer rescales each time the forecast changes. Until now the forecast's own high and low always touched the edges, so a mild day looked like a heat wave. `--temp-range forecast` fits the graph to the forecast the old way, and `--temp-range world` uses one scale everywhere, -40 to 50°C. Contributed by [@db48x](https://github.com/db48x) in [#94](https://github.com/ashuttl/linecast/pull/94).
- Weather: The hourly graph labels the top and bottom of its temperature axis, in dim type at the edge where the curve leaves room.
- Weather: The now line and the midnight dividers no longer darken the cloud strip and the precipitation bar where they cross them. They pass behind, so a darker cell always means less cloud or a fainter chance of rain. The line under the mouse still shows through.
- Weather: In Japanese, drizzle is 霧雨 at every intensity, and the sentence about rain continuing or ending reads more naturally.

## 2.5.2 — 2026-09-14

- Live views: Quitting no longer leaves the terminal's colour replies on the shell's command line. linecast waits for the terminal to finish answering, at startup and on the way out, before it hands the terminal back.
- Live views: Scrolling or dragging faster than the terminal can draw no longer queues up frames that keep playing after you stop. Each frame waits until the terminal has drawn the one before it, and the input that arrives meanwhile goes into the next frame.

## 2.5.1 — 2026-09-14

- Live views: The last letter of the `? keys` hint is back. A row that reached the last column lost its final character to the clear that follows each frame, so the weather view's hint read "? key" since 2.5.0.
- Weather: A sunrise or sunset time in the hourly chart's header keeps a space between itself and the day name or the temperature range beside it, instead of running into them.

## 2.5.0 — 2026-09-14

linecast speaks Ukrainian and Vietnamese, twenty languages in all, and the Moon keeps a Vietnamese calendar. The weather chart shows how much rain to expect and how cloudy it will be, and every view fills the window.

New this version:

- Language: linecast speaks Ukrainian and Vietnamese. `linecast language uk` or `linecast language vi`, or a terminal locale in either, puts every view in that language, and the sky names its constellations and best-known stars in it.
- Moon: A Vietnamese calendar. `linecast calendar vietnamese` reads the lunar date, solar term, and festivals at Vietnam's own meridian, so Tết falls on the day Vietnam keeps it. It is the default in Vietnamese.
- Moon: The calendar opens the week on the day the country's printed calendars do, judged by your location rather than the display language: Monday in most of the world, Sunday in the United States, Canada, Japan, Korea, and others, Saturday in Egypt and the Gulf. `linecast week sunday` saves a choice, and `moon --week-start` sets it for one run.
- Moon: The sunlit ground fades toward the terminator, as it does in a photograph, instead of stopping at a hard edge, and the unlit limb no longer shows a faint rim. The new Moon is dark all the way round, a thin crescent tapers to nothing at its horns, and the full Moon runs bright to its edge.
- Weather: The precipitation bar below the hourly chart shows how much rain to expect, not how likely it is. Likelihood shows as opacity: a faint bar means rain is unlikely that hour. The bar is only as tall as the wettest hour can fill, so a week of drizzle takes one row and the temperature curve gets the rest.
- Weather: A strip of cloud cover sits above the precipitation bar.
- Weather: Hover over the hourly chart for the hour's rain and cloud cover, and over the daily chart for the day's detail.
- Weather: The live view says where its data comes from. The bottom row credits Open-Meteo for the forecast and names the service the alerts come from, such as Met Éireann in Ireland, and the `?` panel lists both. The credit is in the display language, and a service is named as it names itself: 気象庁 in Japanese, Deutscher Wetterdienst in German.
- Weather: `weather --json` names the sources in a `sources` field and gives each hour's cloud cover.
- Weather: In the morning the prose opens with how today compares to yesterday. From mid-afternoon it compares tomorrow to today, after the sentence about how the air feels now.
- Weather: The dashboard fits a short or narrow window better. The daily rows drop the words "Rain" and "Wind" sooner as the window narrows, and share one column when no day has both. A short window gives up its spacing rows before anything else, and a tall one gets a blank row above the credit.
- Weather: The prose under the chart is in the full text color, and the now and midnight lines run the full height of the hourly chart.
- Sky: Search finds a star by its designation as it is typed: "alpha cen", "alpha centauri", and "alpha crucis" all find the star, with or without the component number.
- Weather, tides, moon, sky, sunshine: The views use every column of the window. Text and graphs used to start one column in and stop one short of the right edge; now they run edge to edge, and the help hint sits in the last column.
- Help panel: The key column is in the display language too: wheel, space, hover, click, drag, and enter are translated, and the column widens to fit.

Fixes:

- Moon: The calendar shades the unlit side of each day's Moon as darkly as the main view does.
- Maps: With `--from` and `--to` and no `--location`, the map opens on the whole route instead of your own location.
- Weather: The prose explains why the air feels warmer or cooler than the thermometer only when the two are six degrees Fahrenheit or three Celsius apart. A smaller gap goes unremarked.

## 2.4.0 — 2026-09-10

A new view, `linecast sky`, draws the night sky from where you stand and knows the constellations of twenty-two traditions. Every live view now has a `?` help panel, and `w` `a` `s` `d` pan.

New this version:

- Sky: `linecast sky` shows the sky above you: the stars, the constellation figures and their names, the planets, the Moon at its phase, the Sun, and the Milky Way once the sky is dark. Drag to look around, zoom with `+` and `-`, scroll through time, and press `p` to watch the night pass. `--json` and `--oneline` say what is up. Use `linecast sky --location "auckland"` to see the sky from another location.
- Sky: `/` searches by name for a star, a planet, a constellation, or an asterism such as the Big Dipper or Orion's Belt, and the view flies to it. If it is below the horizon, the panel says when and where it rises, and Enter again moves the clock to that moment. `--at Orion` opens on one.
- Sky: `t` chooses among the constellations and star names of twenty-two traditions, from the Chinese lunar mansions to the Hawaiian star lines and H. A. Rey's figures. `--culture` and `linecast culture` pick one to open on, and Chinese comes with the language. CULTURES.md lists the sources.
- Sky: With the Hawaiian culture, the horizon carries the navigators' star compass, thirty-two houses from Hikina round to Komohana, and directions are given by house.
- Sky: Zooming in reveals fainter stars, from a catalog of nearly 117,000, and the galaxies, nebulae and clusters of the Messier list as faint glows. The pointer names them, and `/` finds them.
- Sky: `m` turns toward the Moon when it is up. The Sun and the Moon are cut by the skyline as they rise and set.
- Every live view has a `?` help panel that lists its controls in the display language, and a `? keys` hint points to it.
- Sky, maps and radar: `w` `a` `s` `d` pan the view. Maps moves daylight and directions to `S` and `D`; radar moves wind and satellite to `W` and `S`.

## 2.3.3 — 2026-09-07

- A line the terminal draws wider than linecast measured it no longer breaks the view. Views are painted a row at a time with the terminal's line wrapping off, so such a line is cut off at the right edge instead of wrapping and pushing the rest of the view, and the top line, off the screen.
- linecast asks the terminal how wide it draws emoji, Nerd Font icons and Indic conjuncts rather than assuming, and lays its rows out to the answer. `linecast doctor` shows what the terminal said. The question waits longer for an answer over SSH, as the question about the terminal's palette now does too.
- Weather: Warnings that share a line of badges now break between badges, instead of a badge splitting across two lines, and a click opens the warning under the pointer.
- Weather: The dashboard fits the window it is given. In a narrow terminal the prose wraps and the forecast rows give up their detail columns; in a short one the prose goes first and then the days furthest out, so the conditions line no longer scrolls off the top.
- Weather: The prose under the graph says why the air feels warmer or cooler than the thermometer reads, naming whichever of the humidity, the wind, the dry air or the sun accounts for most of it.
- Weather: The prose under the graph reads as prose. The sentences are punctuated and share a line where the terminal is wide enough for them, instead of taking one each.
- Weather: In Japanese, Chinese, Korean and Thai, the prose under the graph speaks of rain still to come as expected rather than certain, and the Japanese line comparing one day with the next reads as a forecast rather than a description.
- Weather: The rain in the last 24 hours, and the rain named beside a day in the forecast, now appear at the same amount of rain in millimetres as in inches. Small amounts in inches are given to a hundredth rather than a tenth.
- Sunshine: In the zones east of the date line that keep UTC+13 or +14 — Samoa, Tonga, Kiritimati — `--json` dated sunrise, sunset and solar noon a day late and named the wrong next event. The day and year views there now name sunrise, solar noon and sunset when the moment is one of them, rather than passing over it.

## 2.3.2 — 2026-09-05

The Moon sits among its real stars, shows earthshine on its night side, and turns when dragged. linecast speaks the terminal's language, and `linecast language` saves one. The help page is sorted by view, and a pinned sunshine location reads as a world clock.

New this version:

- Moon: The stars are the real sky around the Moon, from the Yale Bright Star Catalogue. Scrolling through time turns them with the night, and the Moon keeps its place among its constellations.
- Moon: The night side shows the maria faintly in earthshine, most at a thin crescent and not at all near full. It is darker than the sky around it now, as it looks in life, with the halo outlining the disc.
- Moon: Drag the disc to turn the Moon over, light and dark with it, and bring the far side round. The stars sweep past as it turns. Let go and it settles back to the face it really shows.
- Moon: In a terminal too narrow for the info column, the phase and the status sit in the top corners of the sky and the rest runs along the bottom, with the disc between. The day of the month comes before the illumination.
- Sunshine: The corner that names the place gives its time too, in both the day and year views, with the day of the week when it is not your own. A pinned location reads as a world clock.
- linecast speaks the terminal's language when it is one of the eighteen it knows, read from `LANG` the way other command-line tools read it. It spoke English until asked. `linecast language en` keeps English.
- `linecast language fr` saves the language for every run, the way `linecast units` and `linecast clock` save theirs. `--lang` still picks one for a single run.
- `linecast` on its own sorts the commands into the six views, the settings, and housekeeping, and ends with the moon's phase tonight.

Fixes:

- Weather: Alert details stay legible when a live view follows the terminal from a dark theme to a light one.
- Weather: An alert drops off the board once it expires. One kept from an earlier fetch could stay listed for as long as its provider was unreachable.
- Weather: MeteoAlarm warnings for Transnistria and Gagauzia in Moldova, and for five more Dutch coastal waters, reach the place they name. The region data is refreshed to MeteoAlarm's July 2026 list.
- Moon: A Japanese calendar chip names the evening by its lunar day instead of giving it a conflicting generic phase name.
- Cache files are now readable only by the user who owns them.

## 2.3.1 — 2026-09-03

- Weather: A forecast from an earlier day no longer passes as today's. When a newer one cannot be fetched, the view says which day the forecast is from and how to retry, the daily list names that day instead of calling it today, and `r` asks for a fresh one in live mode.

## 2.3.0 — 2026-09-02

The moon follows traditional calendars: Chinese, Japanese, Korean, and Thai by language; Hebrew, Islamic, Hawaiian, Samoan, CHamoru, and the Old Farmer's Almanac by choice. It has a month view. Thai is the eighteenth language. Street maps get route shields, sunrise and sunset times are more accurate, and every European alert now applies to the ground it covers.

New this version:

- Moon: In Chinese, Japanese, and Korean the panel follows the traditional calendar: the lunar date beside the phase name (农历七月二十, 旧暦7月20日, 음력 7월 20일), the solar term in progress and the date of the next, and the coming festival (中秋节, 추석, 十五夜). In Japanese the headline names the night by the old calendar's day: 十六夜, 立待月, 居待月, 寝待月, 更待月.
- Moon: In Thai the panel follows the Thai lunar calendar: the waxing or waning day in Thai numerals (แรม ๔ ค่ำ เดือน ๙), the year's animal, the next วันพระ, and the coming festival, มาฆบูชา through ลอยกระทง.
- Moon: In Chinese, Japanese, Korean, or Thai (`--lang zh`, `ja`, `ko`, `th`) the matching calendar comes with the language. In any other language, `--calendar chinese`, `japanese`, `korean`, or `thai` shows one of them, with the customary English names ("Mid-Autumn Festival Sep 25"). The calendars below belong to no language and are chosen the same way. `--calendar none` turns any of them off, `linecast calendar` saves the choice, and `linecast doctor` shows it.
- Moon: `--calendar hawaiian` follows the Kaulana Mahina. Each night is named (Hilo, Hoaka, Māhealani, Muku) with its anahulu, and the month begins on the first night the crescent can be seen over Hawaiʻi, as in the Western Pacific Regional Fishery Management Council's calendars. The panel also gives the night's traditional fishing counsel, quoted from the Council's educational materials and credited on screen.
- Moon: `--calendar samoan` and `--calendar chamorro` follow the Council's American Samoa and Guam calendars: thirty named nights, counted from the first evening the crescent can be seen over Pago Pago or Hagåtña. `--calendar refaluwasch` is the CNMI calendar, which sets the Refaluwasch name beside the CHamoru one on the nights tradition names.
- Moon: `--calendar islamic` follows the Umm al-Qura calendar: the Hijri date beside the phase (23 Ramadan 1447 AH), turning at sunset, the coming month, and the next observance from Islamic New Year through Eid al-Adha, with "begins at sunset" the day before. Month starts follow Saudi Arabia's civil rule; a country's announced dates may differ by a day.
- Moon: `--calendar hebrew` follows the Hebrew calendar: the date beside the phase (20 Elul 5786), turning at sunset, the coming month, and the next holiday from Rosh Hashanah through Tisha B'Av, with "begins at sunset" the day before. A location in Israel keeps one day of Yom Tov, anywhere else two. `--json` carries the date in Hebrew letters too (כ׳ אלול תשפ״ו).
- Moon: `--calendar almanac` reads the moon the way the Old Farmer's Almanac does: the light or dark of the moon, gardening counsel for it, and the day's solunar periods. The almanac's full-moon names (Harvest, Blue, and the rest) show here and in the plain English view.
- Moon: `--json` reports the active calendar in a `calendar` block, or null when none is shown. `--oneline` adds the lunar date after the rise and set times (· 20 Elul 5786, · 旧暦7月22日), or the night's name in place of the phase where the calendar names nights.
- Moon: `v` in live mode flips between the disc and a month of phases. Each day is a small shaded disc, with today and the principal phases marked; a calendar in force sets its months in the title, its festivals on the days, and, for Hebrew and Islamic, its date in the corner of each cell. Scroll to page through months, hover a day for its phase, moonrise, and moonset, and click one to open it in the disc view. `linecast moon --grid` opens on the month.
- Sunshine: `v` switches between the day and year views, the same key as in maps and moon. `y` still works.
- Thai is the eighteenth language. `--lang th` puts the whole app in Thai.
- Maps: Route shields name their network (I-95, US-1, ME-128, M6, A38) and take the sign's color where there is one: interstates and motorways blue, US routes white, UK primary routes green. A shield appears at most twice per view.
- Maps: Exit numbers are bracketed and drawn in the ramp's dimmer ink, so they no longer pass for route numbers. A numbered road also shows its name at close zooms.
- Maps: Major cities are named in capitals, going by the city's own population rather than its metro area's, and national and state capitals get a star instead of a dot.
- Maps: Street maps shade built-up ground, so towns and cities read as settlement even where no one has mapped the land use.
- Maps: With daylight on, the header names what the sun is over ("sun over North Pacific Ocean") instead of the elevation at the centre of the view. Pointing at the terrain still reads the elevation there.
- Maps and radar: The header starts with the place name instead of the app's name.
- Weather: A line on the hourly chart marks the current time, so now stays visible after scrolling away from it (thanks [@ebrannin-bw](https://github.com/ebrannin-bw) for [#49](https://github.com/ashuttl/linecast/issues/49)).
- Sunshine: The year view fills the window with the sky, and the month labels sit on it. The sunrise/sunset line, which described only today, is gone; the pop-up gives those times for any day.
- Sunshine: The year view's daylight is hazier near sunrise and sunset, whiter low in the sky and bluer as the sun climbs.
- Radar: The marangai theme's top bands match MetService's legend more closely: heavy rain stays in the reds, and the possible-hail run of purple, white, green, and pink starts around 45 dBZ.

Fixes:

- Weather: The last MeteoAlarm feeds are matched by geometry: Bulgaria, Romania, France, Hungary, Belgium, North Macedonia, and Czechia. Every European alert now applies to the ground it covers.
- Weather: Alerts in Switzerland show again. The Swiss feed had grown past the size linecast would read, so the board showed a quiet day.
- Weather and tides: The live views no longer freeze on a slow network. Refreshes load in the background while the view keeps drawing what it has.
- Weather: The header names small towns correctly. It could show the timezone city ("New York") instead of the place itself.
- Sunshine: Sunrise and sunset times are more accurate. They could be ten or more minutes out in spring and autumn, most at high latitudes. The sky in both views and the globe's day/night edge sharpen with them.
- Sunshine: Languages with different words for morning and evening twilight now use the right one: świt and zmierzch in Polish, gryning and skymning in Swedish, aube and crépuscule in French. The evening word was used around the clock.
- Sunshine: The Polish and Finnish names for nautical twilight use the standard terms (żeglarski, nauttinen), and the Italian names for morning twilight are the customary short ones (alba astronomica, nautica, civile).
- Sunshine: The Swedish, Danish, and Norwegian "days ago" phrases begin with their preposition: för 3 dagar sedan, for 3 dage siden.
- Sunshine: The year view's month axis in French tells June from July (jun, jul). Both had truncated to "jui".
- Moon: The Korean phase names use the everyday words: 상현달, 보름달, 그믐달, with the gibbous phases as 차오르는 달 and 기우는 달.
- Tides: The Indonesian view names the wave and swell lines in Indonesian (gelombang, alun) instead of English.
- Radar: Frames that arrive incomplete are fetched again instead of drawn, since the missing parts looked like clear weather. A source that cannot serve its tiles falls back to the next.
- Chart and map labels in scripts with combining marks, Thai for one, keep those marks.
- Shell completions offer the `calendar` command and its choices.
- The hover pop-ups in weather, tides, radar, and the sunshine year view sit clear of the mouse pointer instead of underneath it (thanks [@ebrannin-bw](https://github.com/ebrannin-bw) for [#48](https://github.com/ashuttl/linecast/issues/48)).

## 2.2.2 — 2026-09-02

- Weather: Alerts across Europe now match the ground they cover. Most MeteoAlarm feeds name a warning's region by code rather than by outline, and linecast now carries the outline for every code, so a warning for a county reaches that county and nobody else. Matching by area name, which went wrong in Poland (issue #57), remains only where a feed carries neither.

## 2.2.1 — 2026-09-02

- Weather: Alerts in Poland no longer bury the forecast. Warsaw was getting every warning in the country, 419 of them, because the Polish word for province matched them all (issue #57). Words that name a tier rather than a place are now set aside in every MeteoAlarm language, along with any word that matches most of a country.
- Weather: A warning filed county by county, word for word the same across a province, now shows once, naming the reader's own county.
- Weather: The board keeps at most eight alerts, gravest first, whatever a feed sends.

## 2.2.0 — 2026-08-31

Sunshine has a year view. The Moon's phases and times are more accurate, and official weather alerts now reach India, New Zealand, and six more European countries.

New this version:

- Sunshine: `--year` draws a column of sky for each day of the year, with sunrise and sunset as the edge between night and day: blue by day, navy by night, a soft band of twilight between. A marker sits on the current day and time, and in live mode `y` switches between the day and the year.
- Sunshine: Pointing at a day in the year view shows its sunrise, sunset, and day length, and the sky at the time under the pointer: daylight, one of the twilights, night, or sunrise, sunset, and solar noon themselves when the pointer is near them. The times keep the clock that day will keep, named when it differs from today's (`06:36 EST`).
- Sunshine: The year is drawn in the location's current UTC offset, so the edge stays smooth. `--dst` plots each day in its own offset instead, and the clock changes show as steps.
- Sunshine: Where the sun does not rise or set, both views now say which it is, midnight sun or polar night, instead of a sunrise and sunset that were both solar noon. `--json` already reported this as `polar`.
- Sunshine: The info line names the sky at the moment shown: daylight, a twilight, night, or sunrise, sunset, and solar noon as they pass.
- Moon: Phases, illumination, and the Moon's age come from where the Moon actually is, not from an average month. New and full moons now land within a quarter of an hour of the published times, where they could be most of a day out, and the evening's phase is the one the almanac names. Moonrise and moonset improve with them.
- Moon: The lit edge now faces the Sun. It was drawn square to the Moon's poles, as much as a half turn out.
- Moon: The disc is drawn at the tilt you would see from your latitude and the Moon's place in your sky, and it turns through the night. It used to be flipped over south of the equator and left at that.
- Weather: Official alerts in India, from SACHET, the national warning system: IMD weather warnings, flood bulletins, and state nowcasts. They show in English; `--lang hi`, or another Indian language code, uses the alert's own text in that language where the source wrote one. The rest of the app stays in English.
- Weather: In India, air quality is the CPCB's National AQI, the number official bulletins report, with its category (Good to Severe), instead of the US index. `--json` adds `india_aqi` and its category.
- Text in scripts that stack marks on their letters, Devanagari, Thai, Arabic, now measures the width the terminal gives it, so an alert in one of them lines up instead of pushing the layout about. linecast asks the terminal once how it draws a conjunct and its vowel sign, since terminals disagree.
- Weather: Official alerts in New Zealand, from MetService, matched to your spot by each warning's own polygon.
- Weather: Alerts now also cover Ukraine, Israel, Bosnia and Herzegovina, Moldova, Montenegro, and North Macedonia, through MeteoAlarm.
- Maps: Near the poles, where the satellites cannot see, the clouds carry the satellite picture onward, matching its cloudiness, brightness, and grain, instead of switching to a forecast model. The globe looks more natural zoomed all the way out with clouds on.
- Maps: Street tiles fall back to the OpenStreetMap US Tileservice when OpenFreeMap doesn't answer. The credit line names whichever source drew the map.
- Maps: `LINECAST_ELEVATION_URL` accepts a full tile URL template, for elevation hosts with their own path shape.
- Location: IP geolocation and place-name search each have a second source, asked when the first doesn't answer.
- Radar: `--source` pins one frame source, `librewxr`, `rainviewer`, or `iem`, instead of choosing by location, for comparing what each shows over the same spot.

Fixes:

- Sunshine: On a light terminal theme the night sky is dark and the day light, in both views, and the sun keeps its white centre and warm glow. The night used to be the page, and the sun turned dark against the daytime sky.
- Moon: On a light terminal theme the sky is dark and the Moon is light, instead of a dark disc on the page.
- Maps: On a terminal taller than it is wide, zooming all the way out keeps the whole globe on screen. It used to fit the height and run the planet off both sides.
- Weather: The high and low inside a day's temperature bar turn white where the bar is dark, instead of vanishing into the cold end of the scale.
- Weather: The wind and UV readings under the hourly chart hold still while the chart scrolls, and no longer pick up a stray digit: a 22mph wind could read 220.
- Radar: The themes drawn in the terminal's own palette (terminal, dusk, ember, ink, marangai) survive a fallback to RainViewer instead of dropping to its blue scheme.
- Debug: A provider record that could not be parsed shows up in the `--debug` transcript, with a count, instead of being dropped in silence.

## 2.1.0 — 2026-08-28

New this version:

- Moon: The disc now shows the real lunar surface, from NASA's Lunar Reconnaissance Orbiter imagery, instead of a sketch of the maria.
- Moon: The star field mixes star shapes and brightnesses, so the sky reads as stars of different magnitudes rather than a scatter of identical blocks.
- Moon: Moonrise and moonset lead with how long until they happen, then the clock time: "Moonrise in 6h 29m (20:59)". A time on a later day names the day in the same parentheses.
- Moon: When the Moon is up, the altitude line also names the compass direction to look in. `--json` gains `azimuth_deg`.
- Maps: The globe draws inland water. The Great Lakes, the Caspian, Baikal, and every other lake big enough to see are water at planet zoom, in both the terrain and street views, with a shoreline.
- Maps: City lights belong to the terrain view. The street view no longer lights its cities, flat or on the globe; its fills stay a little brighter at night to make up for it.
- Maps: Better style consistency between street maps in flat mode and globe mode.
- Maps: With sunlight and shadows on, street map coastlines and roads dim on the night side.
- Maps: The tile cache no longer grows without limit. Tiles from a superseded edition of the map are dropped and the rest kept under 256 MB, least recently seen first. `LINECAST_MAPS_CACHE_MB` sets another size, and `linecast doctor` shows what the tiles are using.

Fixes:

- Maps: Near the poles, as you zoom out, the map switches to the globe sooner. Flat maps of Antarctica used to run off the edge of the world.
- Weather: A severe European alert now shows only where it applies. A MeteoAlarm feed covers a whole country, so a flood warning for a single river gauge was reaching everyone in it.
- Weather: The daily forecast keeps its rows on one line in Japanese, Chinese, and Korean. Double-width labels were measured by character count and pushed the last rows off the edge.
- Tides: The header names the place instead of its coordinates. Where only the global model covers, a tide table for the wrong hemisphere used to look like any other.
- Live views: Taking a screenshot with cmd-ctrl-shift-4 on a Mac no longer kills the view and leaves the shell echoing mouse movements. Ctrl-\ now quits cleanly as well.

## 2.0.0 — 2026-08-26

linecast 2.0 runs on Windows, installs a single `linecast` command, and picks its defaults from your location. Upgrading from 1.x, four things change unless you say otherwise; each has a one-line fix below.

Major changes this version:

- Windows: linecast now runs in Windows Terminal. Windows installs `tzdata` and `truststore`; macOS and Linux remain dependency-free.
- Install (breaking): The six short commands (`weather`, `sunshine`, `moon`, `tides`, `radar`, `maps`) are no longer installed, because their names collide with other programs. Use `linecast <command>`, or run `linecast link` once to put the six names back as links to the `linecast` binary (it skips any name something else owns; `--remove` undoes it). A shell alias works too.
- Units: Metric is now the default everywhere except the United States, going by the saved location or the machine's IP. `linecast units metric|imperial|auto` saves a choice, `LINECAST_UNITS` and `--metric`/`--imperial` override it per run, and radar and maps follow the same setting instead of guessing from the interface language.
- Clock: The default follows the country instead of the interface language: 12-hour in the United States, Canada, Australia and the other places that write 6:50 pm, 24-hour everywhere else. A French speaker in the US now gets 12-hour; an English speaker in France, 24-hour. `linecast clock 12|24|auto` saves a choice, `LINECAST_CLOCK` and `--12h`/`--24h` override it per run, and sunshine follows the same preference as the other views.
- Icons: linecast no longer assumes a Nerd Font. Terminals known to bundle its glyphs use them, other interactive terminals use emoji, and piped output uses plain Unicode. `linecast icons nerd` restores the full set for a terminal whose font linecast cannot see; `--icons nerd|emoji|plain` and `LINECAST_ICONS` choose per run, and `linecast doctor` previews all three.

Other changes:

- Settings: `linecast units`, `linecast clock` and `linecast icons` now say which setting is in force and where it came from.
- Cache and settings: JSON is read as UTF-8 on every platform. A saved location or cached response with a non-ASCII name no longer appears lost on Windows.
- Drawing: Emoji in alerts and map labels wrap at their real display width. Sunshine and moon no longer get colored rings on 256- or 16-color terminals, and sunrise and sunset use plain arrows in every icon set.
- Moon: The full-screen layout follows the terminal. A wide window floats the details beside a taller moon; a small one shortens or drops lines before they can wrap, and every size fills the screen while keeping stars out from under the text.
- Moon: The next full moon is given its traditional Almanac name — Harvest Moon, Wolf Moon, Blue Moon and the rest. The last line gives the day of the year and counts down to the next equinox or solstice; `--json` has the same fields.
- Tides: Queensland stations now show the future. Maritime Safety Queensland's predicted datasets cover the whole calendar year, replacing the monitoring feed that ended at the present and left the curve flat. Coverage grows from about two dozen sites to nearly eighty gauges; a saved station from before resolves to the nearest new gauge.
- Tides: The footer names the station's data source — NOAA, CHS, Queensland Open Data, Hong Kong Observatory, TideCheck, or Open-Meteo's tide model — and the location pill drops its "(model)" suffix. The header and marine line fit correctly with emoji, and an unfamiliar timezone shows its UTC offset instead of plain UTC.
- Tides: `--station` and `TIDE_STATION` accept a TideCheck station ID such as `fes2022-lisbon` without spending a search request. `linecast tides --nearby`, `--search`, and `linecast doctor` show how many of the day's 50 free-tier requests have been used; `LINECAST_TIDECHECK_PAID=1` hides the tally.

## 1.17.0 — 2026-08-25

- Tides: Hong Kong has its own tide stations now. Thirteen Hong Kong Observatory stations join the list, picked automatically for a location in Hong Kong or by code with `--station CCH`. Thanks to ErwinTATP.
- Weather: Alerts in Hong Kong come from the Hong Kong Observatory's warnings -- rainstorm, tropical cyclone signals, thunderstorm and the rest -- instead of the mainland service. Thanks to ErwinTATP.
- Doctor: `linecast doctor` shows which build is running, where the settings file and the cache live and whether the cache can be written, what the terminal supports, which preferences are in force and where each came from, and whether every provider answers. `--json` prints the same report for a bug report; `--offline` skips the probes.
- Debug: `--debug` now reports every fallback a command takes -- a provider that did not answer, a cache file that could not be read, a tile that would not decode -- as one line naming the provider, the host and what was shown instead. URLs in the debug output are reduced to scheme, host and path; the query string is never printed. The same redaction applies to URLs quoted by an exception or traceback.
- Live: A background task that crashes under a live view no longer scrawls a traceback across the screen. One line after the view closes says it happened; `--debug` prints the traceback in full. A failed request in `weather` or `tides` now shows what did arrive instead of ending the command with a traceback.
- Installer: The `curl | sh` quick start with no arguments works again on Debian and Ubuntu, where the script had been exiting without running anything.
- Installer: When nothing but `python3` is available, `get.sh` keeps its environment in a private per-user directory instead of a shared path under `/tmp`, and picks up new releases once a day.
- Cache: On macOS the cache now lives in `~/Library/Caches/linecast`; an existing `~/.cache/linecast` stays in use. `LINECAST_CACHE_DIR` and `LINECAST_CONFIG_DIR` put the cache and the settings file wherever you like, and `XDG_CACHE_HOME` is honored.
- Cache: A cache directory that cannot be written or read no longer stops a command; the data is fetched and shown without being kept. `linecast units` and `linecast location` say in one line when the settings file cannot be saved, instead of printing a traceback.
- Weather: In live mode, `o` opens the alert on screen. After the view refreshed its alerts it could open the wrong one, or none.
- Plumbing: A map of the code for contributors in ARCHITECTURE.md, a lint check in CI, and type annotations on the modules that talk to the network. The live views share one model now; nothing changes on screen. Python 3.14 is tested, and a release ships the exact wheel that CI installed and smoke-tested.

## 1.16.1 — 2026-08-24

- Plumbing: Fix for a failing macOS test

## 1.16.0 — 2026-08-24

- Security (also released as 1.15.2): every network response is read in chunks against a hard size cap (8 MiB for JSON, 16 MiB otherwise), refused early when the declared Content-Length is oversized, and gzipped vector tiles decompress against the same cap. A broken or hostile server can no longer balloon linecast's memory or its emitted output.

- Maps: Fixed a bug that could have caused rendering the globe to fail until the user interacted with it.
- Maps: The globe's first frame draws in about a second and a half instead of five or more.
- Maps: A fresh install draws its first globe without a network connection.
- Radar and maps launch faster.
- Maps: Terrain color accounts for climate as well as elevation, using the Köppen-Geiger classification, so deserts read as sand and dry plateaus as stone. Applies to the terrain view and the globe.
- Maps: `l` hides borders, coastlines, and rivers along with the labels, in the terrain view and on the globe.
- Maps: With the sun on, the globe's atmosphere glow fades into night along with the ground beside it.
- Weather: The climate archive behind the above-or-below-average note is downloaded once a week instead of once a day.
- Weather: In live mode, a failed air-quality or climate-average fetch no longer retries the network on every mouse movement.
- Completions: The tides, sunshine, and moon completions now offer `--location`, tides also `--emoji`, and sunshine `--lang`. The scripts are generated from the commands' own option definitions, so they can't fall behind again.
- Completions: fish's `linecast completion` now offers nu and nushell, and the unknown-shell message lists them.
- Maps: Dragging and spinning the globe is more than twice as fast, and hovering over it no longer re-places its city labels on every repaint.
- Maps: Panning and zooming the terrain view is about three times faster, and a view on a cold cache no longer waits for each tile source in turn.
- Tides: Opening the tide chart is much faster the first time each day, and the cache directory stops gaining new files every day. Old per-day cache files left by earlier versions are cleaned up on the next run.
- Radar: The frame on screen is fetched before the rest of the animation window, so a fresh view fills in sooner.
- Radar: Local color themes draw faster, and switching between them no longer waits on the network.
- Radar: Refreshing the frame list happens in the background, so a slow connection can't pause playback.
- Requests to the same server reuse one connection instead of opening a fresh one each time, so tile pyramids and the forecast's several calls arrive sooner.
- Every command starts a little faster.
- Radar: Quitting the live view no longer waits for the rest of the animation window to download, and a one-shot render fetches only the frame it shows.
- Radar and maps: Fixed a bug where a download finishing as the view closed could corrupt a cached tile.
- Maps: Fixed a bug where dragging the globe could leave the view blank until the next repaint.

## 1.15.1 — 2026-08-23

- Maps: the cloud layer now covers the poles. The satellite mosaic ends near the 72nd parallels; poleward, Open-Meteo model cloud cover fills in, fading in where the mosaic fades out, so a pole-centered globe no longer shows a ring of falsely clear sky.

## 1.15.0 — 2026-08-22

- Live views follow the terminal theme: switch your terminal's colors while weather, radar, maps, sunshine, moon or tides is open and the view re-inks itself in the new palette, no restart. On Omarchy the switch is picked up at once; elsewhere within a couple of seconds.

## 1.14.0 — 2026-08-22

- Radar: five color themes drawn in linecast itself rather than on the tile server — `terminal`, now the default, draws rain in your terminal's own palette; `dusk`, `ember` and `ink` are ramps that adapt to a light or dark background; `marangai` follows MetService New Zealand's stepped bands. They read reflectivity from LibreWXR's grayscale scheme, so snow is colored separately. The theme picker lists these above the server's schemes.
- Radar: the footer says when the frames come from a precipitation model rather than radar — everywhere outside North America, Europe and a few East Asian networks.

- Sunshine: the solar arc is drawn in braille, and the horizon is a dotted braille hairline that dissolves into daylight — it shows only where the sky is dark. The half-blocks now render only the sky.
- Sunshine: once the sun is up, the glow centers on its height in the plot rather than staying at the horizon.

- README: a Lineage section. A videotex terminal draws the weather, sometime in the 1980s.
- Screenshots: the sunshine pair and the hero desktop, reshot with the braille arc.

- Quick try with nothing but curl: `curl -sL .../get.sh | sh` is in the README.
- get.sh: without a terminal to reclaim, fall back to `--print` instead of failing.

## 1.13.0 — 2026-08-20

- Nushell completions: `linecast completion nu`. The project's first outside contribution — thank you, @kurokirasama.
- A changelog. Release notes now ship with each tag and GitHub Release.

## 1.12.0 — 2026-08-20

- Tides: subordinate stations work, drawn from NOAA's high/low predictions, and are matched correctly when picking the nearest station.
- Tides: `--print` output no longer contains escape codes.
- Sunshine, moon, and tides honor the location flag and its clock.
- Weather: the fetch spinner gives up instead of spinning forever.
- Radar: cached frames older than a day are deleted.
- Live mode: signals and exit codes pass through cleanup.
- The COLUMNS and LINES environment variables are respected.
- Cache files are written atomically.
- Packaging: screenshots are no longer shipped in the sdist.
- CI: tests also run on Python 3.11 and macOS.

## 1.11.0 — 2026-08-19

- Units: a preferred unit system can be saved in the config file.
- README: a screenshot of the globe and a table of keys.
