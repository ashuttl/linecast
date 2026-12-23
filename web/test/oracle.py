"""What the Python says, for check.mjs to hold the JavaScript to.

    PYTHONPATH=src python web/test/oracle.py > oracle.json
"""

import json
import random
import sys
from datetime import date, datetime, timedelta, timezone

from linecast.astro import ephemeris as e
from linecast.astro.seasons import season_event_utc
from linecast.sky.planets import PLANETS, planet_position
from linecast.sky.scene import Scene
from linecast.terminal import theme
from linecast.tides import ticon
from linecast.tides.harmonic import Tide

UTC = timezone.utc
random.seed(1802)


def ms(t):
    return None if t is None else t.timestamp() * 1000


def main():
    out = {"sky": [], "days": [], "phases": [], "seasons": [], "tides": [], "inks": []}
    for _ in range(300):
        t = datetime(2000, 1, 1, tzinfo=UTC) + timedelta(seconds=random.randrange(50 * 31557600))
        lat, lng = random.uniform(-80, 80), random.uniform(-180, 180)
        scene = Scene(t, lat, lng)
        out["sky"].append({
            "t": ms(t), "lat": lat, "lng": lng, "sun": e.sun_ra_dec(t), "moon": e.moon_ra_dec(t),
            "gmst": e.gmst_deg(t), "sunAlt": [scene.sun_alt, scene.sun_az],
            "moonAlt": [scene.moon_alt, scene.moon_az], "phase": e.moon_phase_frac(t),
            "lit": e.moon_illuminated_fraction(t), "limb": e.moon_bright_limb_deg(t),
            "axis": e.moon_axis_deg(t), "par": e.moon_parallactic_deg(t, lat, lng),
            "subsolar": e.subsolar_point(t), "frame": scene.catalogue,
            "planets": [planet_position(p, t) for p in PLANETS]})
    for _ in range(80):
        day = date(2026, 1, 1) + timedelta(days=random.randrange(720))
        lat = random.uniform(-75, 75)
        rise, sset = e.sunrise_sunset(day, lat, 0.0, UTC)
        mr, ms_ = e.moon_events_for_local_date(day, lat, 0.0, UTC)
        out["days"].append({"noon": ms(datetime(day.year, day.month, day.day, 12, tzinfo=UTC)),
                            "lat": lat, "rise": ms(rise), "set": ms(sset),
                            "crosses": e.sun_crossings(day, lat, 0.0, UTC) != (None, None),
                            "moonrise": ms(mr), "moonset": ms(ms_)})
    for i in range(30):
        t = datetime(2026, 1, 3, tzinfo=UTC) + timedelta(days=17.3 * i)
        out["phases"].append([ms(t), ms(e.next_moon_phase_utc(t, 0.0)),
                              ms(e.next_moon_phase_utc(t, 0.5, backwards=True))])
    out["seasons"] = [[y, i, ms(season_event_utc(y, i))]
                      for y in (2025, 2026, 2030) for i in range(4)]
    for station in random.sample(ticon.stations(), 25):
        tide = Tide(station["constants"], station["z0"])
        t0 = datetime(2026, 12, 22, tzinfo=UTC)
        out["tides"].append({
            "constants": station["constants"], "z0": station["z0"], "from": ms(t0),
            "heights": [tide.height(t0 + timedelta(hours=7.7 * k)) for k in range(30)],
            "turns": [[ms(t), h, k] for t, h, k in tide.extremes(t0, t0 + timedelta(days=3))]})
    tokyo = json.loads(sys.argv[1]) if len(sys.argv) > 1 else None
    if tokyo:
        theme._apply(tokyo["fg"], tokyo["bg"], tokyo["ansi"])
        from linecast.sunshine import palette, year
        from linecast.sky import palette as skyp
        from linecast.weather import style
        out["inks"] = {
            "near": palette.SKY_NEAR_HORIZON, "far": palette.SKY_FAR_HORIZON,
            "zenith": palette.SKY_ZENITH, "dial": year._dial_stops(), "temp": style.TEMP_COLORS,
            "star": skyp.STAR_RGB, "haze": skyp.HAZE_RGB, "milky": skyp.MILKY_RGB,
            "chart": [style.CHART_BG_NIGHT_RGB, style.CHART_BG_DAY_RGB],
            "themed": [[c, theme.themed(c)] for c in (
                (96, 138, 92), (190, 178, 104), (12, 22, 48), (120, 170, 194), (182, 144, 110),
                (0, 94, 182), (252, 83, 112), (255, 253, 5))]}
    json.dump(out, sys.stdout)


if __name__ == "__main__":
    main()
