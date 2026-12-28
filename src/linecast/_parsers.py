"""Every command's flags: the argparse parser each command's main() reads.

The view commands' parsers share base_parser, which lays their help
pages out in sections; the settings and housekeeping commands build
their own beside their code, from VersionAction here and _commands'
formatter.  The shell completions are read from these parsers
(_completion.py), which is why they live together rather than in each
command's package: listing a command's flags does not import the
command.  Nothing imports this module until a command parses its
arguments, so `linecast` alone loads no argparse.

The help, the descriptions and the section titles are keys of the CLI
table (cli_i18n), read by the help formatter only when a page is
printed; a help built from code (a list of choices) has its fill
registered beside it (_commands.fill)."""

import argparse
import re
import sys

from linecast._commands import BLURB, fill, formatter_class, parser_class
from linecast._config import SETTING
from linecast._i18n import LANGUAGE_CODES, VARIANTS


class VersionAction(argparse.Action):
    """`--version` that looks the package version up only when asked.

    argparse's stock action wants the string at parser-build time, which
    would resolve importlib.metadata on every run of every command.
    """

    def __init__(self, option_strings, dest, **kwargs):
        super().__init__(option_strings, dest=argparse.SUPPRESS,
                         default=argparse.SUPPRESS, nargs=0,
                         help="version_flag")

    def __call__(self, parser, namespace, values, option_string=None):
        from linecast import __version__
        # `linecast weather --version` is linecast's version; a parser
        # under another name (a symlink's) says whose it is.
        if parser.prog.split()[0] == "linecast":
            sys.stdout.write(f"linecast {__version__}\n")
        else:
            sys.stdout.write(f"{parser.prog} (linecast {__version__})\n")
        parser.exit()


def _say(key, **kwargs):
    """A line of the CLI table in the run's language, for an error."""
    from linecast._runtime import cli_lang
    from linecast.cli_i18n import cs
    return cs(key, cli_lang(), **kwargs)


def _choices(*items):
    """The fill for a help whose first line is its choices, typed as
    they are and joined by the language's "or"."""
    def kwargs_for(lang):
        from linecast.cli_i18n import or_list
        return {"choices": or_list(items, lang)}
    return kwargs_for


def zoom_degrees(text):
    """A --zoom: degrees of latitude, a finite number above zero.  The
    views divide by it."""
    try:
        value = float(text)
    except ValueError:
        value = float("nan")
    if not 0 < value < float("inf"):
        raise argparse.ArgumentTypeError(_say("zoom_invalid", value=repr(text)))
    return value


def print_dimension(text):
    """A positive cell count or a percentage of the terminal dimension."""
    if re.fullmatch(r"[0-9]+", text) and int(text) > 0:
        return text
    if (re.fullmatch(r"[0-9]+(?:\.[0-9]+)?%", text)
            and 0 < float(text[:-1]) <= 100):
        return text
    raise argparse.ArgumentTypeError(_say("dimension_invalid"))


def wind_units(text):
    """A --wind-units: km/h, m/s, mph, or kn, or another way of typing
    one (kmh, ms, knots)."""
    unit = SETTING["wind"].read(text)
    if unit is None:
        from linecast._runtime import cli_lang
        from linecast.cli_i18n import or_list
        lang = cli_lang()
        raise argparse.ArgumentTypeError(_say(
            "wind_units_invalid", choices=or_list(SETTING["wind"].choices, lang),
            value=repr(text)))
    return unit


class ViewParser(parser_class()):
    """Shared view flags, including output modes implied by sizing."""

    def parse_args(self, args=None, namespace=None):
        ns = super().parse_args(args, namespace)
        if getattr(ns, "prose", False) and ns.json_mode:
            self.error(_say("flags_together", first="--prose", second="--json"))
        if ns.oneline and ns.json_mode:
            # the JSON was printed and the line dropped without a word
            self.error(_say("flags_together", first="--oneline", second="--json"))
        if ns.width is not None or ns.height is not None:
            if getattr(ns, "prose", False):
                self.error(_say("size_flags_together", flags="--prose"))
            if ns.oneline or ns.json_mode:
                from linecast._runtime import cli_lang
                from linecast.cli_i18n import or_list
                self.error(_say("size_flags_together",
                                flags=or_list(("--oneline", "--json"), cli_lang())))
            ns.print_mode = True
        return ns


def base_parser(prog, description, units=None, clock=False, json=False,
                temperature_scale=False, wind=False, oneline=True, prose=False,
                location_help="location_help"):
    """A view command's parser, with its help page in sections.

    --location opens the first section, "options", with *location_help*
    under it, and the command adds its own flags after it.  The flags
    every view shares follow in sections of their own, made here because
    argparse prints sections in the order they are made.  *units* is the
    pair of help strings for --metric and --imperial; *temperature_scale*
    adds --celsius and --fahrenheit beside them, and *wind* adds
    --wind-units, for the views that give wind speeds; *clock* adds --24h and
    --12h; *json* adds --json to the output section; *oneline* offers
    --oneline, for the views that have a line to give; *prose* offers
    --prose, for weather's forecast paragraph.  The help strings are
    keys of the CLI table.
    """
    p = ViewParser(prog=prog, usage="%(prog)s [options]",
                   description=description, add_help=False,
                   formatter_class=formatter_class(),
                   epilog="view_epilog")
    title = {(True, True): "group_units_clock_language",
             (True, False): "group_units_language",
             (False, True): "group_clock_language",
             (False, False): "group_language"}[(bool(units), clock)]
    locale = p.add_argument_group(title)
    if units:
        metric_help, imperial_help = units
        g = locale.add_mutually_exclusive_group()
        g.add_argument("--metric", action="store_true", help=metric_help)
        g.add_argument("--imperial", action="store_true", help=imperial_help)
    if temperature_scale:
        locale.add_argument("--celsius", action="store_true", help="celsius_help")
        locale.add_argument("--fahrenheit", action="store_true", help="fahrenheit_help")
    if wind:
        locale.add_argument("--wind-units", metavar="UNIT", type=wind_units,
                            choices=SETTING["wind"].choices, default=None,
                            help=fill("wind_units_help", _wind_choices))
    if clock:
        # explicit dest: "12h" is not a Python identifier
        g = locale.add_mutually_exclusive_group()
        g.add_argument("--24h", dest="clock", action="store_const", const="24",
                       default=None, help="clock_24_help")
        g.add_argument("--12h", dest="clock", action="store_const", const="12",
                       help="clock_12_help")
    locale.add_argument("--lang", metavar="CODE", default=None,
                        help=fill("lang_help", lambda lang: {
                            "codes": ", ".join(LANGUAGE_CODES),
                            "variants": ", ".join(VARIANTS)}))
    looks = p.add_argument_group("group_icons_colors")
    looks.add_argument("--icons", choices=SETTING["icons"].choices, default=None,
                       help="icons_help")
    # the same as --icons emoji: still taken, not offered
    looks.add_argument("--emoji", action="store_true", help=argparse.SUPPRESS)
    looks.add_argument("--classic-colors", action="store_true", help="classic_colors_help")
    # the old name, still taken, not offered
    looks.add_argument("--legacy-colors", action="store_true",
                       help=argparse.SUPPRESS)
    output = p.add_argument_group("group_output")
    output.add_argument("--print", dest="print_mode", action="store_true", help="print_help")
    output.add_argument("--width", type=print_dimension, metavar="COLS|PERCENT%",
                        help="width_help")
    output.add_argument("--height", type=print_dimension, metavar="ROWS|PERCENT%",
                        help="height_help")
    # live is the default in a terminal; the flag is still taken
    output.add_argument("--live", action="store_true", help=argparse.SUPPRESS)
    if oneline:
        output.add_argument("--oneline", action="store_true", help="oneline_help")
    else:
        p.set_defaults(oneline=False)
    if prose:
        output.add_argument("--prose", action="store_true", help="prose_help")
    if json:
        output.add_argument("--json", dest="json_mode", action="store_true", help="json_help")
    else:
        p.set_defaults(json_mode=False)
    other = p.add_argument_group("group_other")
    other.add_argument("-h", "--help", action="help", default=argparse.SUPPRESS,
                       help="help_flag")
    other.add_argument("--version", action=VersionAction)
    other.add_argument("--debug", action="store_true", help="debug_flag")
    # Last to be added, so the completions list it where they always
    # have; first in "options", which is where the help prints it.
    p.add_argument("--location", metavar="PLACE", default=None, help=location_help)
    return p


def refuse_view_flag(parser, flag, runtime, describes="today"):
    """End the run with a usage error when *flag*, which opens on another
    view (--year, --month), comes with --json, --oneline or --prose. Those give
    one moment and have no form of the other view, so the pair is a
    mistake worth naming rather than a flag to drop on the floor.
    *describes* is the moment they give: "today" or "now"."""
    from linecast.cli_i18n import cs
    for field, mode in (("json_mode", "--json"), ("oneline", "--oneline"),
                        ("prose", "--prose")):
        if getattr(runtime, field, False):
            parser.error(cs(f"view_flag_refused_{describes}", runtime.lang,
                            flag=flag, mode=mode))


# What the weather temperature graph spans; the first is the default.
TEMP_RANGES = ("auto", "climate", "forecast", "world")


def _wind_choices(lang):
    from linecast.cli_i18n import cs, or_list
    return {"choices": or_list(("km/h", "m/s", "mph", cs("kn_knots", lang)), lang)}


def weather_parser():
    p = base_parser("linecast weather", BLURB["weather"],
                      units=("weather_metric_help", "weather_imperial_help"),
                      temperature_scale=True, wind=True, clock=True, json=True,
                      prose=True)
    p.add_argument("--search", metavar="QUERY", default=None, help="search_help")
    p.add_argument("--temp-range", dest="temp_range",
                    choices=TEMP_RANGES, default=TEMP_RANGES[0],
                    help="weather_temp_range_help")
    p.add_argument("--dewpoint", action="store_true", help="weather_dewpoint_help")
    p.add_argument("--no-shading", action="store_true", help="weather_no_shading_help")
    views = p.add_mutually_exclusive_group()
    views.add_argument("--year", action="store_true", help="weather_year_help")
    views.add_argument("--month", dest="month", action="store_const",
                       const="temperature", help="weather_month_help")
    # the same as --month: still taken, not offered
    views.add_argument("--month-temperature", dest="month", action="store_const",
                       const="temperature", help=argparse.SUPPRESS)
    views.add_argument("--month-departure", dest="month", action="store_const", const="departure",
                       help="weather_month_departure_help")
    return p


def tides_parser():
    p = base_parser("linecast tides", BLURB["tides"],
                      units=("tides_metric_help", "tides_imperial_help"),
                      clock=True, json=True, location_help="tides_location_help")
    p.add_argument("--station", default=None, help="tides_station_help")
    p.add_argument("--search", metavar="QUERY", nargs="?", const="", default=None,
                    help="tides_search_help")
    p.add_argument("--nearby", action="store_true", help="tides_nearby_help")
    views = p.add_mutually_exclusive_group()
    views.add_argument("--month", dest="view", action="store_const", const="month",
                       default="day", help="tides_month_help")
    views.add_argument("--year", dest="view", action="store_const", const="year",
                       help="tides_year_help")
    views.add_argument("--makeup", dest="view", action="store_const", const="makeup",
                       help="tides_makeup_help")
    return p


def sunshine_parser():
    p = base_parser("linecast sunshine", BLURB["sunshine"], clock=True, json=True)
    p.add_argument("--no-text", action="store_true", help="sunshine_no_text_help")
    p.add_argument("--year", action="store_true", help="sunshine_year_help")
    p.add_argument("--dst", action="store_true", help="sunshine_dst_help")
    # the traditions alone; the conventions within islamic are on
    # `linecast hours --help`
    p.add_argument("--hours", metavar="SYSTEM", choices=SETTING["hours"].choices, default=None,
                    help=fill("sunshine_hours_help", _choices(
                        "halachic", "halachic-mga", "roman", "japanese", "islamic",
                        "swahili", "none")))
    return p


def moon_parser():
    p = base_parser("linecast moon", BLURB["moon"], clock=True, json=True)
    p.add_argument("--no-text", action="store_true", help="moon_no_text_help")
    p.add_argument("--month", action="store_true", help="moon_month_help")
    # the old name, still taken, not offered
    p.add_argument("--grid", dest="month", action="store_true",
                    help=argparse.SUPPRESS)
    calendars = SETTING["calendar"].choices
    p.add_argument("--calendar", metavar="NAME", choices=calendars, default=None,
                    help=fill("moon_calendar_help", _choices(*calendars)))
    p.add_argument("--week-start", choices=SETTING["week"].choices, default=None,
                    help="moon_week_start_help")
    return p


def sky_parser():
    p = base_parser("linecast sky", BLURB["sky"], clock=True, json=True)
    p.add_argument("--facing", metavar="DIRECTION", default=None, help="sky_facing_help")
    p.add_argument("--at", metavar="OBJECT", default=None, help="sky_at_help")
    p.add_argument("--fov", metavar="DEGREES", type=float, default=None, help="sky_fov_help")
    cultures = SETTING["culture"].choices
    p.add_argument("--culture", metavar="NAME", choices=cultures, default=None,
                    help=fill("sky_culture_help", _choices(*cultures)))
    return p


def radar_parser():
    p = base_parser("linecast radar", BLURB["radar"],
                      units=("radar_metric_help", "radar_imperial_help"),
                      wind=True, clock=True, oneline=False)
    p.add_argument("--search", metavar="QUERY", default=None, help="search_help")
    p.add_argument("--zoom", metavar="DEGREES", type=zoom_degrees, default=6.0,
                    help="radar_zoom_help")
    from linecast.radar.sources import THEMES
    p.add_argument("--theme", metavar="NAME", default=None,
                    help=fill("radar_theme_help", _choices(*THEMES)))
    p.add_argument("--layer", default=None,
                    help=fill("radar_layer_help", _choices("radar", "satellite")))
    p.add_argument("--layers", default=None,
                    help=fill("radar_layers_help", _choices("temp", "wind", "temp,wind")))
    p.add_argument("--source", metavar="NAME", default=None, help="radar_source_help")
    return p


def maps_parser():
    p = base_parser("linecast maps", BLURB["maps"],
                      units=("maps_metric_help", "maps_imperial_help"),
                      oneline=False)
    p.add_argument("--no-text", action="store_true", help="maps_no_text_help")
    p.add_argument("--search", metavar="QUERY", default=None, help="search_help")
    # the default is per view and resolved in maps.main(): a street map
    # opens on a neighbourhood, terrain on a region
    p.add_argument("--zoom", metavar="DEGREES", type=zoom_degrees, default=None,
                    help="maps_zoom_help")
    p.add_argument("--view", choices=("street", "terrain", "now"),
                    default="street", help="maps_view_help")
    p.add_argument("--to", metavar="PLACE", default=None, help="maps_to_help")
    p.add_argument("--from", dest="from_", metavar="PLACE", default=None,
                    help="maps_from_help")
    p.add_argument("--profile", metavar="MODE", default="car",
                    help=fill("maps_profile_help", _choices("car", "bike", "foot")))
    return p


def doctor_parser():
    """`linecast doctor` has none of the view flags, so it is not a
    base_parser; --version is the same action."""
    p = parser_class()(
        prog="linecast doctor", formatter_class=formatter_class(),
        description="doctor_description")
    p.add_argument("--version", action=VersionAction)
    p.add_argument("--offline", action="store_true", help="doctor_offline_help")
    p.add_argument("--json", dest="json_mode", action="store_true", help="doctor_json_help")
    p.add_argument("--debug", action="store_true", help="debug_flag")
    return p
