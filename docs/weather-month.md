# The weather month view

Press `v` in weather to cycle forecast → month → year. The month opens on the current month, with the hours still to come left blank. Open it directly with:

```sh
linecast weather --month
linecast weather --month-departure
linecast weather --month --print
```

`--month-departure` starts with the comparison colors. All accept the usual location, language, units, clock, and print-sizing flags. The month has no `--json`, `--oneline`, or `--prose` output.

| Control | Action |
| --- | --- |
| `v` | Next view: forecast, month, year |
| `m` | Temperature or departure from the hourly average |
| ← / → or scroll | Previous or next month |
| Page Up / Page Down | Next or previous year |
| Home / End | First or last month |
| Space / `n` | Current month |
| Hover | Temperature, baseline average, and difference at that time |
| `r` | Retry or refresh the hourly archive, using a fresh cache when available |
| `p` or click the place | Change location |
| `?` | Help |

Days run down the chart and local clock hours across it. In a short terminal, each row holds two days, with the first in the upper half and the second in the lower half; hovering reads both. The numbers at the right are the lowest and highest hourly temperatures in the row. When the chart shows departures, the number at the right is how far the row ran from its average, the mean of its hours' departures, in whole degrees and in the departure colors; it shows in windows from 60 columns wide, the two temperatures from 74. The braille lines mark sunrise and sunset, and the diamond marks now when viewing the current month. Legend temperatures are rounded to whole degrees; hover keeps tenths.

Temperature colors are the ones the forecast uses. Within each month they run from faint at the coldest hour to strong at the warmest, so a month whose temperatures stay close together still shows its warm and cold spells.

Departure colors compare each hour with its average across the ten complete years before this year, using the same local clock hour and the seven dates either side. Blue is cooler than that average, red warmer. These are Open-Meteo's historical model estimates. The baseline is identified by its years and is not a station's official climate normal.

The archive loads in the background on the first visit, with the usual loading indicator if it takes a moment. The ten baseline years and this year so far are cached per location, so browsing months or switching colors needs no further download. The baseline cache lasts a week; the current year refreshes after three hours or on a new local day. A failed request uses the cached data when available.

Recent hours the archive has not reached are filled from Open-Meteo's forecast API, covering the previous seven days and today up to the now marker. Hover identifies these as “Recent model estimate.” They refresh hourly or on a new local day, give way to archive values when available, and never enter the ten-year average. Future hours stay blank and do not affect the legend or the numbers at the right. Other missing hours stay blank too. A spring clock-change gap stays empty; a repeated autumn hour is the average of both readings and is identified on hover.

The view needs at least 54 columns and 23 rows. More height gives each day its own row; more width leaves room for the temperature extremes and a single legend line. See [Where the numbers come from](sources.md#weather) for the archive.
