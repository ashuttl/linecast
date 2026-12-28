<div align="center">

# linecast

**Weather, tides, the sun, the moon, maps, and a planetarium, in your terminal. The Old Farmer's Almanac meets Minitel.**

[![Tests](https://github.com/ashuttl/linecast/actions/workflows/test.yml/badge.svg)](https://github.com/ashuttl/linecast/actions/workflows/test.yml)
[![PyPI](https://img.shields.io/pypi/v/linecast)](https://pypi.org/project/linecast/)
[![Python](https://img.shields.io/pypi/pyversions/linecast)](https://pypi.org/project/linecast/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

<a href="https://terminaltrove.com/linecast/" title="linecast on Terminal Trove, the $HOME of all things in the terminal"><img src="https://cdn.terminaltrove.com/media/badges/tool_of_the_week/svg/terminal_trove_tool_of_the_week_green_on_dark_grey_bg.svg" alt="Terminal Trove Tool of The Week" height="36"></a>

English | [日本語](README.ja.md)

</div>

![linecast tiled on an Omarchy desktop: the weather in Westbrook, Maine, and its year so far, the radar over Portland, the tide at Portland, and a year of daylight in Reykjavík in Icelandic](screenshots/hero.png)

Seven live terminal apps built on free public data. Pure Python, no accounts or API keys required. Colors come from your terminal theme, and the mouse works. Runs on macOS, Linux, and Windows, over SSH, and in tmux.

| Command | Shows |
| --- | --- |
| `linecast weather` | Current conditions and forecasts, official alerts for 46 countries, and month and year views of past weather |
| `linecast sunshine` | The sun's path today, and daylight through the year |
| `linecast moon` | The Moon's phase as you see it, with rise, set, and a month calendar |
| `linecast sky` | A planetarium: stars, constellations, planets, and the Milky Way over you |
| `linecast tides` | Local tides through the day, month, and year, and what moves them |
| `linecast radar` | Animated weather radar for the whole world |
| `linecast maps` | Street maps, terrain, directions, and a globe with live daylight and clouds |

**[Install](#install) · [Using it](#using-it) · [The apps](#the-apps) · [Settings](#settings) · [Contributing](#contributing)**

## Install

linecast needs Python 3.10 or newer. On Windows, use Windows Terminal. Choose one way to install:

Homebrew:

```sh
brew install linecast
```

uv:

```sh
uv tool install linecast
```

To try it without installing, with uv:

```sh
uvx linecast weather
```

With curl, if you have Python 3.10 or newer:

```sh
curl -sL https://raw.githubusercontent.com/ashuttl/linecast/main/get.sh | sh
```

`pipx` and `pip` work too, and there are community packages in the [AUR](https://aur.archlinux.org/packages/linecast) and [nixpkgs](https://search.nixos.org/packages?channel=unstable&show=linecast).

For a portable copy, download `linecast.pyz` from the latest [release](https://github.com/ashuttl/linecast/releases/latest) and run `python3 linecast.pyz weather`. On macOS or Linux, you can also make it executable with `chmod +x linecast.pyz` and put it on your PATH as `linecast`. It checks weekly for a newer release; use a package manager if you want it to manage updates.

### First run

If you installed linecast, open the live forecast:

```sh
linecast weather
```

Press `p` or click the place name to change location, then `/` to search. Press `?` for the keys and `q` to quit. Without a saved location, linecast guesses from your IP address, which can be off on a VPN or over SSH.

To use a location for one run:

```sh
linecast weather --location "quebec"
```

To save a location for every view, see [Settings](#settings).

## Using it

Every command opens live. Press `?` for the keys and `,` for the language, the units, and other settings, or add `--print` for one static frame. Weather, sunshine, moon, sky, and tides also offer `--json` for raw data and `--oneline` for a status bar. `linecast weather --prose` prints the forecast paragraph; add `--oneline` to include the current conditions above it.

For a shell startup greeting, try `linecast moon --width 80 --height 20` or `linecast weather --width 100% --height 50%`. Sizes are in columns and rows, or percentages of the terminal, and imply `--print`. See [print sizing](docs/configuration.md#print-sizing) for details.

```sh
linecast weather --location "quebec"
linecast sky --culture hawaiian
linecast sunshine --year
linecast maps --from "portland, maine" --to "portland head light" --profile bike
linecast maps --view now
```

Month, year, and tide makeup views also work with `--print`. They have no `--json`, `--oneline`, or `--prose` output.

linecast takes its colors from your terminal's color scheme. If you change the scheme while an app is open, the app redraws itself in the new colors. This is the same desktop through ten Omarchy themes:

![the same desktop through ten Omarchy themes, light and dark, each app taking up the new colors as the theme changes](screenshots/themes.gif)

The colors don't have to come from an Omarchy theme. This is linecast in [Sosumi](https://github.com/ashuttl/sosumi), which makes the [Herdr](https://herdr.dev) terminal app look like Mac OS 9:

![the weather in Westbrook, Maine, the tide at Portland, and the sunrise, in three panes of a Mac OS 9 window: Platinum grey, a bitmap font, a menu bar above, and palettes of spaces and agents beside it](screenshots/sosumi.png)

Inside tmux, this needs tmux 3.6 or newer. Older versions don't pass the terminal's colors on, and linecast uses its own fixed palette instead. A change of scheme also comes through tmux only if the terminal reports it to tmux; if yours doesn't, detach and reattach to bring in the new colors. `linecast doctor` says which palette is in use.

## The apps

The [gallery](docs/gallery.md) shows each one in more of its states.

### Weather

An hourly chart on the scale of a typical year where you are, so a mild day looks mild, with a forecast in words. Click an alert to read it. Press `v` to cycle through the forecast, month, and year views.

Press `p` or click the place name to change location, and `/` to search for a new one. The menu keeps your ten most recent places, and can save the one on screen as the default for every view.

The month shows hourly temperatures, with days down the chart and hours across it. Sunrise and sunset trace the changing daylight. Press `m` to compare each hour with the ten-year average, and hover for the numbers. Open it with `--month`, or start with the comparison using `--month-departure`.

It opens on the current month, with the hours still to come left blank. Scroll or use the arrows to browse the past ten years and the current year so far; space or `n` returns to the current month. See [the month view](docs/weather-month.md) for how to read it.

![weather dashboard](screenshots/weather.png)

Reykjavík in Icelandic, and Kyoto in Japanese:

<p>
  <img src="screenshots/weather-reykjavik.png" width="49%" alt="the weather in Reykjavík, in Icelandic">
  <img src="screenshots/weather-kyoto.png" width="49%" alt="the weather in Kyoto, in Japanese">
</p>

The year so far, [après Tufte](https://www.edwardtufte.com/notebook/new-york-city-weather-chart/), shows each day's high and low against the last ten years, and each month's precipitation against its average. Open it with `--year`. Press `c` to switch between comparison colors, temperature colors, and plain.

The year view for Westbrook, Maine:

![the weather year view for Westbrook, Maine, with the chip for a week in May](screenshots/weather-year.png)

### Sunshine

The sun on its arc through dawn, day, and dusk. Press `v` for the whole year. In either view, `t` hides the text except the location and current time; `--no-text` starts that way. `--hours` reads the day in [traditional hours](docs/hours.md): halachic, Roman, Japanese, Islamic, or Swahili.

Dawn and afternoon on the June solstice:

<p align="center">
  <img src="screenshots/sunshine-dawn.png" width="49%" alt="sunshine at dawn on the June solstice">
  <img src="screenshots/sunshine-day.png" width="49%" alt="sunshine at 2:30 in the afternoon on the June solstice">
</p>

The year in Reykjavík, in Icelandic:

![the year view for Reykjavík, in Icelandic, with the pointer on the December solstice](screenshots/sunshine-year.png)

Polar night and midnight sun, at 78° north and 78° south:

<p align="center">
  <img src="screenshots/sunshine-year-arctic.png" width="49%" alt="the year view for Longyearbyen, Svalbard">
  <img src="screenshots/sunshine-year-antarctic.png" width="49%" alt="the year view for Vostok Station, Antarctica">
</p>

### Moon

The phase as you see it, with the real stars behind. Drag to see the far side; press `v` for the month, or open on it with `--month`. `--calendar` adds a [traditional calendar](docs/calendars.md) and its festivals.

![full Moon](screenshots/moon.png)

Okinawa after the mid-autumn full moon, in Japanese, and the month around it:

<p align="center">
  <img src="screenshots/moon-okinawa.png" width="49%" alt="the moon over Okinawa in Japanese: 十六夜, the sixteenth night of the eighth month">
  <img src="screenshots/moon-calendar.png" width="49%" alt="the month calendar for September 2026 in Japanese, with 十五夜 on the 25th and the pointer on it">
</p>

Press `t` to hide the text and show only the Moon, or launch with `--no-text`. You can drag the Moon to turn it, and when you let go, it turns back to how it looks from where you are:

![the Moon alone among the stars, dragged round by the pointer until it is nearly dark, then let go, rolling back to a waxing gibbous](screenshots/moon-spin.gif)

### Sky

The sky over you, now or at any hour: the 8,404 stars the naked eye can see, and nearly 117,000 as you zoom in. Drag to look around, `/` to find a star or planet, `c` to choose among 22 [sky cultures](docs/cultures.md).

![Orion on a January evening over Westbrook, Maine, with Jupiter in Gemini](screenshots/sky.png)

The whole August sky, and a January evening drawn the Hawaiian way:

<p>
  <img src="screenshots/sky-allsky.png" width="49%" alt="the whole August sky at once, the horizon closed into a circle, the Milky Way across it">
  <img src="screenshots/sky-hawaiian.png" width="49%" alt="the same January sky in the Hawaiian tradition, with the star compass along the horizon">
</p>

Press `-` a few times and the view lies back until the horizon closes into a circle overhead, with the whole sky inside it, the way the almanacs print it. Press `space` to play time forward. This is an August afternoon and night over Westbrook, Maine, at an hour a second:

![the whole sky from an August afternoon into the night: the Sun and a half Moon crossing, the sunset turning the sky pink, the stars and the Milky Way coming out, and the sky turning](screenshots/sky-time.gif)

### Tides

Tides from national and regional services in the US, Canada, Queensland, Hong Kong, Japan, and Norway, with about 1,200 additional gauges and global predictions elsewhere. `--nearby` lists stations. Press `p` or click the station name to change location, and `/` to search for a new one.

![tide chart](screenshots/tides.png)

Press `v` for the month, showing the tides through each day and the lowest low water in daylight. Press it again for the year, comparing predictions with measured water levels where available. Open directly with `linecast tides --month` or `linecast tides --year`:

<p align="center">
  <img src="screenshots/tides-month.png" width="49%" alt="October 2026 at Portland, Maine: the high water as two slanting bands a day, sunrise and sunset as dotted lines down the month, and each day's lowest low water in daylight at the right">
  <img src="screenshots/tides-year.png" width="49%" alt="2026 at Portland, Maine: each day's predicted range as a band, the gauge's highest and lowest water traced over it, and the pointer on the middle of June, where the water measured 12.4 feet and passed the flood stage">
</p>

Press `v` once more, or start with `linecast tides --makeup`, to see what moves the tide: how the Sun and Moon shape its daily rhythm through the month, the year, and the Moon's long cycle. The year and makeup views require a source with year-round predictions. [About the tides](docs/tides.md) explains what it shows.

![what moves the tide at Portland, Maine: a table of five causes and the height of each, beside strips for the twice-a-day and once-a-day parts through October 2026, the year 2026, and 2016 to 2034](screenshots/tides-makeup.png)

### Radar

The last hour and the next, with US warnings on top. `v` switches to satellite, `c` changes the colors. Press `1` for temperature or `2` for wind, and hover over the map to read them. Press `p` or click the place name to change location, and `/` to search for a new one. Real radar comes from wherever it is published openly: North America, Europe, and parts of East and Southeast Asia. Everywhere else a precipitation model fills in, and it looks like one.

![animated radar forecast](screenshots/radar.gif)

### Maps

Streets or terrain; press `v` to switch, `/` to search, `r` for directions. Zoom out to the globe, and press `1` for daylight and `2` for clouds. Press `t` to hide the header, footer, and crosshairs and fill the terminal with the map; `--no-text` starts that way. `f` toggles map labels independently.

`linecast maps --view now` opens a full-terminal globe with daylight and clouds, text and labels hidden, slowly rotating. Press `t` to restore the header and footer, `f` for labels, or `space` to stop or resume rotation. Zoom in to the ground and the text and labels come back on their own; the daylight and clouds belong to the planet and fade out as you zoom in past continental scale.

<p align="center">
  <img src="screenshots/maps-street.png" width="49%" alt="street map of Portland, Maine">
  <img src="screenshots/maps-terrain.png" width="49%" alt="terrain map of New Zealand, with the seafloor around it">
</p>

The map decides what to say at every zoom. At block level it names the shops; at city scale, the cove and the bridge; at the state, only the highways and the towns. Zoomed in to a town, the terrain map carries the street map's roads and names over the relief:

<p>
  <img src="screenshots/maps-zoom-blocks.png" width="32%" alt="Portland, Maine, at block level">
  <img src="screenshots/maps-zoom-city.png" width="32%" alt="Portland, Maine, at city scale">
  <img src="screenshots/maps-zoom-state.png" width="32%" alt="southern Maine">
</p>

The globe in daylight, and with the hour's clouds:

<p>
  <img src="screenshots/maps-globe.png" width="49%" alt="the globe as it is right now: live daylight, the terminator, and the city lights beyond it">
  <img src="screenshots/maps-globe-clouds.png" width="49%" alt="the same globe with this hour's clouds">
</p>

## Settings

Press `,` in any live view to change the settings it uses. A choice lasts until you quit unless you save it as the default.

From the shell, run a setting alone to see it, with a value to save it, or with `auto` to reset it.

| Setting | Values | For one run |
| --- | --- | --- |
| `linecast location` | `set "Portland, Maine"`, `set 44.54,-68.42`, `search NAME` | `--location` |
| `linecast language` | one of the [supported languages](docs/languages.md) | `--lang` |
| `linecast units` | `metric`, `imperial` | `--metric`, `--imperial` |
| `linecast wind` | `km/h`, `m/s`, `mph`, `kn` | `--wind-units` |
| `linecast clock` | `12`, `24` | `--12h`, `--24h` |
| `linecast dewpoint` | `off`, `on` | `--dewpoint` |
| `linecast week` | `monday`, `sunday`, `saturday` | `--week-start` |
| `linecast calendar` | `chinese`, `hebrew`, `islamic`, … | `--calendar` |
| `linecast culture` | `chinese`, `hawaiian`, `norse`, … | `--culture` |
| `linecast hours` | `halachic`, `roman`, `japanese`, … | `--hours` |
| `linecast icons` | `nerd`, `emoji`, `plain` | `--icons` |
| `linecast dates` | `gregorian`, `solar-hijri` | |
| `linecast digits` | `latin`, `native` | |

The same apps in other languages and traditions: the weather in Montréal in Canadian French, October in Reykjavík with the Icelandic calendar, the Moon over Hilo with the Hawaiian calendar and over Okinawa in Japanese, and the January sky with Hawaiian star names and the star compass along the horizon:

![a second desktop: the weather in Montréal in Canadian French, October 2026 in Icelandic with the pointer on Fyrsti vetrardagur, the Moon over Hilo on the night of Akua, the Moon over Okinawa on 十六夜, and the sky facing south with the Hawaiian star compass along the horizon](screenshots/languages.png)

Without a saved location, linecast guesses from your IP address, which can be far off on a VPN or over SSH.

Persian (`fa`), Urdu (`ur`), Hebrew (`he`), Arabic (`ar`), and Amharic (`am`) are experimental and need native-speaker review. Persian has been tested in Ghostty, Alacritty, and foot, but does not display well in the Mac's Terminal or iTerm2. Urdu, Hebrew, and Arabic still need testing across terminals. See [languages](docs/languages.md#persian-and-right-to-left-text) for details.

Environment variables, and the optional TideCheck key for more tide stations, are in [docs/configuration.md](docs/configuration.md), and data sources and credits in [docs/sources.md](docs/sources.md).

### Extras

```sh
linecast link                       # add weather, moon, … as short commands
source <(linecast completion zsh)   # shell completion: bash, zsh, fish, nu
linecast doctor                     # when something looks wrong
```

## Contributing

Questions and ideas are welcome in [Discussions](https://github.com/ashuttl/linecast/discussions), and pull requests too; see [CONTRIBUTING.md](CONTRIBUTING.md).

## Lineage

<p align="center">
  <img src="screenshots/minitel-terminatel-258.jpg" width="380" alt="3615 LINECAST">
</p>

<p align="center"><em>Prior art.</em></p>

A Telic-Alcatel videotex terminal draws the weather, circa 1990. Photograph from the collection at [minitel-alcatel.fr](https://www.minitel-alcatel.fr/).

## License

[MIT](LICENSE)
