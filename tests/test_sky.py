"""The sky view: where things are, how the view is laid out, what it says."""

import math
import re
import sys
from datetime import datetime, timedelta, timezone
from unittest.mock import patch
from zoneinfo import ZoneInfo

import pytest

from conftest import assert_snapshot

from linecast import _location
from linecast.astro.ephemeris import mat_apply
from linecast.sky import view as sky
from linecast.sky.planets import PLANETS, planet_position, planet_positions
from linecast._runtime import RuntimeConfig
from linecast.terminal.textwidth import visible_len
from linecast.sky.scene import (
    FOV_MAX, FOV_MIN, Scene, View, alt_az_of, camera_matrix, compass_marks,
    compass_point, default_view, focal_length, horizontal_matrix, horizontal_vector,
    project, star_compass, unproject,
)
from linecast.sky.view import parse_facing, render

TZ = timezone(timedelta(hours=-4))
LAT, LNG = 43.68, -70.32   # Westbrook, Maine
NIGHT = datetime(2026, 9, 5, 22, 0, tzinfo=TZ)
NOON = datetime(2026, 9, 5, 13, 0, tzinfo=TZ)


def _strip(text):
    return re.sub(r"\x1b\[[^a-zA-Z]*[a-zA-Z]", "", text)


def _runtime(**overrides):
    kwargs = dict(live=False, icons="emoji", lang="en", oneline=False)
    kwargs.update(overrides)
    return RuntimeConfig(**kwargs)


def _utc(*args):
    return datetime(*args, tzinfo=timezone.utc)


def _hours(ra_deg):
    return ra_deg / 15.0


# ---------------------------------------------------------------------------
# The planets
# ---------------------------------------------------------------------------
class TestPlanets:
    """Against the published oppositions and elongations, to a few
    arcminutes — the precision the source promises."""

    def test_mars_at_its_2025_opposition(self):
        ra, dec, mag, _dist = planet_position("mars", _utc(2025, 1, 16))
        assert abs(_hours(ra) - 7.94) < 0.03
        assert abs(dec - 25.1) < 0.3
        assert abs(mag - (-1.4)) < 0.3

    def test_saturn_at_its_2025_opposition(self):
        ra, dec, mag, _dist = planet_position("saturn", _utc(2025, 9, 21))
        assert abs(_hours(ra) - 23.97) < 0.05
        assert abs(dec - (-3.0)) < 0.4
        assert abs(mag - 0.6) < 0.3

    def test_uranus_and_neptune_at_their_2025_oppositions(self):
        ra, dec, mag, _dist = planet_position("uranus", _utc(2025, 11, 21))
        assert abs(_hours(ra) - 3.82) < 0.05
        assert abs(dec - 19.8) < 0.3
        assert abs(mag - 5.6) < 0.2
        ra, dec, mag, _dist = planet_position("neptune", _utc(2025, 9, 23))
        assert abs(_hours(ra) - 0.08) < 0.05
        assert abs(dec - (-1.0)) < 0.3
        assert abs(mag - 7.8) < 0.2

    def test_venus_at_greatest_elongation(self):
        from linecast.astro.ephemeris import sun_ra_dec
        when = _utc(2025, 6, 1)
        ra, dec, mag, _dist = planet_position("venus", when)
        sun_ra, sun_dec = sun_ra_dec(when)
        r1, d1, r2, d2 = (math.radians(v) for v in (ra, dec, sun_ra, sun_dec))
        sep = math.degrees(math.acos(
            math.sin(d1) * math.sin(d2) + math.cos(d1) * math.cos(d2) * math.cos(r1 - r2)))
        assert abs(sep - 45.9) < 0.5
        assert mag < -4.0

    def test_every_planet_answers(self):
        positions = planet_positions(_utc(2026, 9, 5))
        assert set(positions) == set(PLANETS)
        for ra, dec, mag, dist in positions.values():
            assert 0.0 <= ra < 360.0 and -30.0 < dec < 30.0
            assert -5.0 < mag < 9.0 and 0.2 < dist < 32.0


# ---------------------------------------------------------------------------
# The geometry
# ---------------------------------------------------------------------------
class TestGeometry:
    def test_the_pole_stands_at_the_latitude(self):
        m = horizontal_matrix(123.0, 43.7)
        e, n, u = mat_apply(m, (0.0, 0.0, 1.0))
        alt, az = alt_az_of((e, n, u))
        assert abs(alt - 43.7) < 1e-6 and abs(az) < 1e-6

    def test_the_meridian_point_is_due_south(self):
        lst = 80.0
        m = horizontal_matrix(lst, 43.7)
        v = (math.cos(math.radians(lst)), math.sin(math.radians(lst)), 0.0)
        alt, az = alt_az_of(mat_apply(m, v))
        assert abs(az - 180.0) < 1e-6
        assert abs(alt - (90.0 - 43.7)) < 1e-6

    def test_the_camera_is_orthonormal_and_right_is_along_the_horizon(self):
        for az, alt in ((0.0, 0.0), (180.0, 30.0), (250.0, 89.0), (90.0, 90.0)):
            c = camera_matrix(az, alt)
            rows = [c[0:3], c[3:6], c[6:9]]
            for i in range(3):
                for j in range(3):
                    dot = sum(rows[i][k] * rows[j][k] for k in range(3))
                    assert abs(dot - (1.0 if i == j else 0.0)) < 1e-9
            assert abs(rows[0][2]) < 1e-9      # right has no up-component
            forward = horizontal_vector(az, alt)
            assert all(abs(a - b) < 1e-9 for a, b in zip(rows[2], forward))

    def test_looking_south_the_east_is_left(self):
        c = camera_matrix(180.0, 20.0)
        x, _y, _z = mat_apply(c, horizontal_vector(120.0, 20.0))
        assert x < 0.0

    def test_project_and_unproject_agree(self):
        f = focal_length(78.0, 110.0)
        for v in ((0.0, 0.0, 1.0), (0.3, -0.2, 0.93), (-0.6, 0.5, 0.62)):
            n = math.sqrt(sum(a * a for a in v))
            v = tuple(a / n for a in v)
            px, py = project(v, f, 39.0, 23.0)
            back = unproject(px, py, f, 39.0, 23.0)
            assert all(abs(a - b) < 1e-9 for a, b in zip(v, back))

    def test_the_field_spans_the_width(self):
        f = focal_length(78.0, 110.0)
        edge = math.radians(55.0)
        px, _py = project((math.sin(edge), 0.0, math.cos(edge)), f, 39.0, 23.0)
        assert abs(px - 78.0) < 1e-6

    def test_behind_the_viewer_is_not_placed(self):
        assert project((0.0, 0.0, -1.0), 40.0, 39.0, 23.0) is None

    def test_parse_facing(self):
        assert parse_facing("N") == 0.0
        assert parse_facing("sw") == 225.0
        assert parse_facing("270") == 270.0
        assert parse_facing(" 400 ") == 40.0
        assert parse_facing(None) is None
        with pytest.raises(ValueError):
            parse_facing("up")


# ---------------------------------------------------------------------------
# Precession
# ---------------------------------------------------------------------------
def _angle_between(a, b):
    """Arcseconds between two (ra, dec) pairs in degrees."""
    def vec(ra, dec):
        ra, dec = math.radians(ra), math.radians(dec)
        c = math.cos(dec)
        return (c * math.cos(ra), c * math.sin(ra), math.sin(dec))
    dot = sum(p * q for p, q in zip(vec(*a), vec(*b)))
    return math.degrees(math.acos(max(-1.0, min(1.0, dot)))) * 3600.0


def _precessed(ra, dec, centuries):
    from linecast.astro.ephemeris import precession_matrix
    m = precession_matrix(centuries)
    x, y, z = (math.cos(math.radians(dec)) * math.cos(math.radians(ra)),
               math.cos(math.radians(dec)) * math.sin(math.radians(ra)),
               math.sin(math.radians(dec)))
    v = (m[0] * x + m[1] * y + m[2] * z,
         m[3] * x + m[4] * y + m[5] * z,
         m[6] * x + m[7] * y + m[8] * z)
    return (math.degrees(math.atan2(v[1], v[0])) % 360.0,
            math.degrees(math.asin(max(-1.0, min(1.0, v[2])))))


class TestPrecession:
    """The catalogue is J2000; the sky it is drawn against is of date."""

    def test_the_matrix_is_the_identity_at_the_epoch(self):
        from linecast.astro.ephemeris import precession_matrix
        assert precession_matrix(0.0) == pytest.approx(
            (1.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 1.0), abs=1e-15)

    def test_sirius_and_polaris_land_where_pyephem_puts_them(self):
        # Reference places for the mean equinox of 2026 January 1.5 TD
        # (JD 2461042.0), from pyephem 4.2.1: ephem.Equatorial of the
        # J2000 place converted to that epoch, which is precession alone,
        # without nutation or aberration. A minute of arc is the
        # tolerance; the two agree to hundredths of a second.
        centuries = (2461042.0 - 2451545.0) / 36525.0
        cases = [
            ("Sirius", 101.2872, -16.7161, 101.577715, -16.744792),
            ("Polaris", 37.9546, 89.2641, 46.462694, 89.371594),
        ]
        for name, ra, dec, want_ra, want_dec in cases:
            got = _precessed(ra, dec, centuries)
            off = _angle_between(got, (want_ra, want_dec))
            assert off < 60.0, f"{name}: off by {off:.1f} arcsec"
            # And it has actually moved. How far depends on where a star
            # stands: the rotation is about the pole of the ecliptic, so
            # Sirius, well away from it, goes further than Polaris.
            moved = _angle_between((ra, dec), got)
            assert moved > 500.0, f"{name}: moved only {moved:.0f} arcsec"

    def test_meeus_worked_example(self):
        """Theta Persei to 2028 November 13.19 TD, Meeus example 21.b.

        The book's starting place is the J2000 one already carried
        forward by proper motion, which precession knows nothing about,
        so that is where this starts too.
        """
        centuries = (2462088.69 - 2451545.0) / 36525.0
        ra = (2.0 + 44.0 / 60.0 + 12.975 / 3600.0) * 15.0
        dec = 49.0 + 13.0 / 60.0 + 39.90 / 3600.0
        want = ((2.0 + 46.0 / 60.0 + 11.331 / 3600.0) * 15.0,
                49.0 + 20.0 / 60.0 + 54.54 / 3600.0)
        assert _angle_between(_precessed(ra, dec, centuries), want) < 1.0

    def test_the_round_trip_returns_the_star(self):
        from linecast.astro.ephemeris import precess_from_j2000, precess_to_j2000
        moment = NIGHT.astimezone(timezone.utc)
        ra, dec = precess_from_j2000(101.2872, -16.7161, moment)
        assert _angle_between(precess_to_j2000(ra, dec, moment),
                              (101.2872, -16.7161)) < 0.01

    def test_the_scene_draws_the_catalogue_where_it_belongs(self):
        """Wired in: a star's place in the scene's frame differs from the
        same star read as if its J2000 coordinates were of date.

        Precession turns the sky about the pole of the ecliptic, so a
        star that many degrees from that pole moves by the turn times the
        sine of the angle: a third of a degree along the ecliptic in
        2026, less near its pole. Every bright star must be off by its
        own share of it, which is what says the matrix is in the frame
        and not something else.
        """
        from linecast.astro.ephemeris import alt_az_deg
        from linecast.sky.catalogue import equatorial_vector, star_vectors, stars
        moment = NIGHT.astimezone(timezone.utc)
        scene = Scene(moment, LAT, LNG)
        # The J2000 pole of the ecliptic, and the general precession in
        # longitude over the 26.7 centuries-hundredths since (Meeus, 21.1).
        pole = equatorial_vector(math.radians(270.0), math.radians(90.0 - 23.4393))
        turn = 5029.0966 * 0.26678 + 1.11113 * 0.26678 ** 2
        offsets = []
        for i, (ra, dec, _mag, _bv) in enumerate(stars()[:40]):
            vector = star_vectors()[i]
            alt, az = alt_az_of(mat_apply(scene.catalogue, vector))
            was_alt, was_az = alt_az_deg(math.degrees(ra), math.degrees(dec),
                                         moment, LAT, LNG)
            moved = _angle_between((az, alt), (was_az, was_alt))
            beta = math.acos(max(-1.0, min(1.0, sum(p * q for p, q
                                                    in zip(vector, pole)))))
            assert abs(moved - turn * math.sin(beta)) < 5.0, (i, moved)
            offsets.append(moved / 3600.0)
        # And the largest of them is the whole of it, a third of a degree:
        # several cells at the closest zoom, a quarter of one at the widest.
        assert 0.36 < max(offsets) < 0.38, max(offsets)


# ---------------------------------------------------------------------------
# The scene
# ---------------------------------------------------------------------------
class TestScene:
    def test_sun_and_moon_agree_with_the_ephemeris(self):
        from linecast.astro.ephemeris import (
            _moon_altitude_deg, moon_azimuth_deg, sun_alt_az_deg,
        )
        moment = NIGHT.astimezone(timezone.utc)
        scene = Scene(moment, LAT, LNG)
        alt, az = sun_alt_az_deg(moment, LAT, LNG)
        assert abs(scene.sun_alt - alt) < 1e-9 and abs(scene.sun_az - az) < 1e-9
        # The Moon sits below its geocentric place by its parallax.
        geocentric = _moon_altitude_deg(moment, LAT, LNG)
        assert 0.3 < geocentric - scene.moon_alt < 1.1
        assert abs(scene.moon_az - moon_azimuth_deg(moment, LAT, LNG)) < 1e-9

    def test_night_is_dark_and_noon_is_not(self):
        night = Scene(NIGHT.astimezone(timezone.utc), LAT, LNG)
        noon = Scene(NOON.astimezone(timezone.utc), LAT, LNG)
        assert night.darkness == 1.0 and night.eye_limit == 6.5
        assert noon.darkness == 0.0 and noon.eye_limit < -3.0

    def test_dawn_is_morning_on_both_sides_of_the_equator(self):
        # 05:20 and 18:55 in Sydney and in Westbrook, the Sun below the
        # horizon each time
        for lat, lng, tz in ((-33.87, 151.21, ZoneInfo("Australia/Sydney")), (LAT, LNG, TZ)):
            dawn, dusk = (Scene(datetime(2026, 9, 28, h, m, tzinfo=tz).astimezone(timezone.utc),
                                lat, lng) for h, m in ((5, 20), (18, 55)))
            assert dawn.sun_alt < 0 and dusk.sun_alt < 0
            assert dawn.morning() and not dusk.morning(), lat

    def test_planets_are_sorted_brightest_first(self):
        scene = Scene(NIGHT.astimezone(timezone.utc), LAT, LNG)
        mags = [p[4] for p in scene.planets]
        assert mags == sorted(mags)

    def test_default_view_faces_the_moon_when_it_is_up(self):
        # 04:30: a waning crescent high in the east.
        moment = datetime(2026, 9, 5, 4, 30, tzinfo=TZ).astimezone(timezone.utc)
        scene = Scene(moment, LAT, LNG)
        assert scene.moon_alt > 5.0
        view = default_view(scene, 100, 30)
        assert abs(view.az - scene.moon_az) < 1e-6

    def test_default_view_faces_south_with_nothing_up(self):
        # A day before the full moon of 28 August 2026, the Moon is far
        # below the horizon at midday, and by day no planet is looked for
        noon = datetime(2026, 8, 27, 13, 0, tzinfo=TZ)
        scene = Scene(noon.astimezone(timezone.utc), LAT, LNG)
        assert scene.moon_alt < -50.0 and scene.darkness == 0.0
        assert default_view(scene, 100, 30).az == 180.0

    def test_facing_flag_wins(self):
        scene = Scene(NIGHT.astimezone(timezone.utc), LAT, LNG)
        view = default_view(scene, 100, 30, facing=45.0, fov=60.0)
        assert view.az == 45.0 and view.fov == 60.0


class TestUpByOneRule:
    """The Moon and the Sun are up, in the sky and in the moon and
    sunshine views alike, from the moment they rise: their upper limb
    above the horizon, lifted by refraction. Portland's Moon rose at
    15:59:50 on 22 October 2026; until 16:05 the moon view said it was
    up and the sky said it was not, a degree lower."""

    PORTLAND = (43.66, -70.26)
    ET = ZoneInfo("America/New_York")

    def test_the_moon_and_the_sky_agree_minute_by_minute(self):
        from linecast.moon.json import build_payload as moon_payload
        from linecast.moon.phase import upcoming_moon_events
        from linecast.sky.json import build_payload as sky_payload
        start = datetime(2026, 10, 22, 15, 50, tzinfo=self.ET)
        rise, _set = upcoming_moon_events(start, *self.PORTLAND)
        for minute in range(20):
            now = start + timedelta(minutes=minute)
            moon = moon_payload(now, *self.PORTLAND, _runtime(), location="Portland",
                                calendar="none")
            sky_moon = sky_payload(now, *self.PORTLAND, _runtime(), location="Portland")["moon"]
            assert moon["up_now"] == sky_moon["up"] == (now > rise), now
            assert moon["altitude_deg"] == sky_moon["altitude"], now

    def test_the_sky_says_the_sun_is_up_from_sunrise(self):
        from linecast.astro.ephemeris import sunrise_sunset
        from linecast.sky.json import build_payload as sky_payload
        rise, sset = sunrise_sunset(datetime(2026, 10, 22).date(), *self.PORTLAND, self.ET)
        for moment, up in ((rise - timedelta(seconds=30), False),
                           (rise + timedelta(seconds=30), True),
                           (sset - timedelta(seconds=30), True),
                           (sset + timedelta(seconds=30), False)):
            sun = sky_payload(moment, *self.PORTLAND, _runtime(), location="Portland")["sun"]
            assert sun["up"] is up, moment

    def test_the_search_times_the_moonrise_the_moon_view_prints(self):
        from linecast.moon.phase import upcoming_moon_events
        from linecast.sky.search import Target, next_rising
        start = datetime(2026, 10, 22, 12, 0, tzinfo=self.ET)
        rise, _set = upcoming_moon_events(start, *self.PORTLAND)
        moon = Target("moon", "Moon", None, ["moon"], -20.0)
        found, _az = next_rising(
            moon, lambda t: Scene(t.astimezone(timezone.utc), *self.PORTLAND), start)
        assert abs((found - rise).total_seconds()) < 60


class TestPointsUpByOneRule:
    """A star or a planet is up, in every part of the sky, from its
    rising by the almanacs' rule: on the horizon as it is seen, its
    geometric altitude 34′ below 0. At Portland, Jupiter rose at about
    01:17 on 23 October 2026; at 01:19 it is 0.27° below the true
    horizon, and the sky said it was not up until 01:20:35."""

    PORTLAND = (43.66, -70.26)
    ET = ZoneInfo("America/New_York")
    JUST_RISEN = datetime(2026, 10, 23, 1, 19, tzinfo=ET)

    def _scene(self, moment=None):
        return Scene((moment or self.JUST_RISEN).astimezone(timezone.utc), *self.PORTLAND)

    def test_the_rule_is_the_refracted_horizon(self):
        from linecast.astro.ephemeris import POINT_RISE_ALTITUDE_DEG
        from linecast.sky.scene import point_up
        assert POINT_RISE_ALTITUDE_DEG == pytest.approx(-0.5667, abs=1e-4)
        assert point_up(-0.5) and point_up(0.0) and not point_up(-0.6)

    def test_jupiter_just_risen_is_up_everywhere(self):
        from linecast.sky.json import build_payload as sky_payload
        from linecast.sky.oneline import sky_oneline
        from linecast.sky.search import Target
        from linecast.sky.view import _whats_up
        scene = self._scene()
        alt = next(p[2] for p in scene.planets if p[0] == "jupiter")
        assert -0.567 < alt < 0.0
        payload = sky_payload(self.JUST_RISEN, *self.PORTLAND, _runtime(), location="Portland")
        jupiter = next(p for p in payload["planets"] if p["name"] == "jupiter")
        assert jupiter["up"] and jupiter["visible"]
        assert "Jupiter" in _whats_up(scene, _runtime())
        line = _strip(sky_oneline(self.JUST_RISEN, *self.PORTLAND, _runtime()))
        assert "Jupiter" in line and "-0°" not in line
        target = Target("planet", "Jupiter", "jupiter", ["jupiter"], -10.0)
        assert target.up(scene)

    def test_a_bright_star_just_risen_is_in_the_json(self):
        # Sirius at 00:26, 0.29° below the true horizon.
        from linecast.sky.json import build_payload as sky_payload
        moment = datetime(2026, 10, 23, 0, 26, tzinfo=self.ET)
        names = [s["name"] for s in sky_payload(moment, *self.PORTLAND, _runtime(),
                                                location="Portland")["bright_stars"]]
        assert "Sirius" in names

    def test_the_search_times_the_rising_by_the_same_rule(self):
        from linecast.sky.scene import point_up
        from linecast.sky.search import Target, next_rising
        start = datetime(2026, 10, 23, 0, 0, tzinfo=self.ET)
        jupiter = Target("planet", "Jupiter", "jupiter", ["jupiter"], -10.0)
        found, _az = next_rising(jupiter, self._scene, start)

        def alt(moment):
            return next(p[2] for p in self._scene(moment).planets if p[0] == "jupiter")

        assert point_up(alt(found)) and not point_up(alt(found - timedelta(seconds=20)))
        assert alt(found) < 0.0


# ---------------------------------------------------------------------------
# The frame
# ---------------------------------------------------------------------------
def _frame(now, cols, rows, lang="en", **kwargs):
    runtime = _runtime(lang=lang)
    scene = Scene(now.astimezone(timezone.utc), LAT, LNG)
    view = kwargs.pop("view", None) or default_view(scene, cols, rows, 103.0, 110.0)
    with patch("linecast.sky.view.get_terminal_size", return_value=(cols, rows)):
        out = render(now, LAT, LNG, runtime, view, location_label="Westbrook",
                     today=now.date(), **kwargs)
    return out


class TestFrame:
    def test_snapshot_80x24(self):
        assert_snapshot("sky_80x24.txt", _strip(_frame(NIGHT, 80, 24)))

    def test_night_frame_names_what_is_there(self):
        out = _strip(_frame(NIGHT, 100, 30))
        assert "Saturn" in out and "●" in out
        assert "PISCES" in out          # a figure with room is named
        assert " E " in out or "E\n" in out   # the compass under the horizon
        assert "facing E" in out and "110° wide" in out
        assert "Westbrook · 22:00" in out
        assert "night" in out
        assert out.count("·") > 40      # the faint stars

    def test_fills_the_terminal(self):
        out = _strip(_frame(NIGHT, 80, 24, fullscreen=True))
        lines = out.split("\n")
        assert len(lines) == 24
        assert all(len(line) <= 80 for line in lines)

    def test_daylight_holds_no_stars(self):
        out = _strip(_frame(NOON, 100, 30))
        body = "\n".join(out.split("\n")[:-1])
        assert "✦" not in body and "✱" not in body and "+" not in body
        assert "daylight" in out

    def test_figures_can_be_switched_off(self):
        scene = Scene(NIGHT.astimezone(timezone.utc), LAT, LNG)
        view = default_view(scene, 100, 30, 103.0, 110.0)
        with_figures = _strip(_frame(NIGHT, 100, 30, view=view))
        without = _strip(_frame(NIGHT, 100, 30, view=view._replace(figures=0)))
        braille = re.compile(r"[⠀-⣿]")
        assert braille.search(with_figures)
        assert not braille.search(without)
        assert "PISCES" not in without

    def test_zoomed_in_names_more_stars(self):
        scene = Scene(NIGHT.astimezone(timezone.utc), LAT, LNG)
        wide = _strip(_frame(NIGHT, 100, 30, view=View(103.0, 30.0, 110.0, 2)))
        close = _strip(_frame(NIGHT, 100, 30, view=View(103.0, 30.0, 30.0, 2)))
        names = sky.star_names()
        proper = {n for n, _d in names.values() if n}
        assert sum(1 for n in proper if n in close) >= sum(1 for n in proper if n in wide)
        assert scene.eye_limit == 6.5

    def test_the_dome_puts_north_at_the_top(self):
        out = _strip(_frame(NIGHT, 100, 30, view=View(180.0, 90.0, 236.0, 2)))
        lines = out.split("\n")
        top = next(i for i, line in enumerate(lines) if re.search(r"\bN\b", line))
        bottom = next(i for i, line in enumerate(lines) if re.search(r"\bS\b", line))
        assert top < bottom
        assert "overhead" in out

    def test_scrubbed_shows_the_way_back(self):
        out = _strip(_frame(NIGHT, 100, 30, offset_minutes=120))
        assert "space to return to now" in out

    def test_playing_shows_the_rate(self):
        out = _strip(_frame(NIGHT, 100, 30, speed=86400.0))
        assert "▶ 1d/s" in out

    def test_pointer_on_a_planet_names_it(self):
        plain = _strip(_frame(NIGHT, 100, 30).split("\x00")[0])
        row, col = next((r, line.index("●") + 1)
                        for r, line in enumerate(plain.split("\n")) if "●" in line)
        out = _frame(NIGHT, 100, 30, mouse_pos=(col, row + 1))
        body, floating = out.split("\x00")
        chip = re.sub(r"\x1b\[[0-9;]*m", "", floating)
        assert "Saturn" in chip and "mag" in chip and "° · " in chip

    def test_pointer_on_nothing_shows_nothing(self):
        out = _frame(NIGHT, 100, 30, mouse_pos=(50, 2))
        # Either no chip, or a chip for whatever star happens to be there.
        assert "\x00" not in out or "mag" in out

    def test_french(self):
        out = _strip(_frame(NIGHT, 100, 30, lang="fr"))
        assert "Saturne" in out and "vers E" in out and "POISSONS" in out

    def test_greek_capitals_drop_the_accent(self):
        # Greek writes its capitals without the tonos: ΑΝΔΡΟΜΕΔΑ, where
        # str.upper gives ΑΝΔΡΟΜΈΔΑ
        out = _strip(_frame(NIGHT, 100, 30, lang="el"))
        assert "ΑΝΔΡΟΜΕΔΑ" in out and "ΥΔΡΟΧΟΟΣ" in out
        assert not any(ch in out for ch in "ΆΈΉΊΌΎΏ")

    def test_thai_labels_keep_their_marks(self):
        # Thai writes vowels and tone marks over and under their letters;
        # given cells of their own, they were written over by the next
        # letter, and "ตะวันออก" read "ตะวนออก".
        out = _strip(_frame(NIGHT, 100, 30, lang="th"))
        body = "\n".join(out.split("\n")[:-1])
        assert "ดาวเสาร์" in body and "กลุ่มดาวปลา" in body and "ตะวันออก" in body
        assert all(visible_len(line) <= 100 for line in out.split("\n"))


class TestPrinted:
    def test_print_measures_the_terminal_before_it_draws(self, monkeypatch):
        from linecast.sky import live as sky_live
        from linecast.terminal import live as _live, textwidth
        calls = []
        monkeypatch.setattr(sys, "argv", ["linecast-sky", "--print",
                                          "--location", f"{LAT},{LNG}"])
        monkeypatch.setattr(sky, "location_tzinfo", lambda lat, lng: ZoneInfo("America/New_York"))
        monkeypatch.setattr(textwidth, "calibrate_from_terminal", lambda: calls.append("measure"))
        monkeypatch.setattr(sky_live, "place_name", lambda *a, **k: "Westbrook")
        monkeypatch.setattr(sky, "render", lambda *a, **k: calls.append("draw") or "frame")
        monkeypatch.setattr(_live, "print_frame", calls.append)
        sky.main()
        assert calls == ["measure", "draw", "frame"]

    def test_at_a_thing_not_up_says_when_it_rises(self, monkeypatch, capsys):
        # framed below the horizon, it was an empty sky that said nothing
        from linecast.sky import live as sky_live
        from linecast.terminal import live as _live, textwidth

        class Night(datetime):
            @classmethod
            def now(cls, tz=None):
                return NIGHT.astimezone(tz)
        monkeypatch.setattr(sky, "datetime", Night)
        monkeypatch.setattr(sky, "location_tzinfo", lambda lat, lng: ZoneInfo("America/New_York"))
        monkeypatch.setattr(textwidth, "calibrate_from_terminal", lambda: None)
        monkeypatch.setattr(sky_live, "place_name", lambda *a, **k: "Westbrook")
        monkeypatch.setattr(sky, "render", lambda *a, **k: "frame")
        monkeypatch.setattr(_live, "print_frame", lambda text: None)
        for at, said in (("Orion", "Orion rises at "), ("Vega", "")):
            monkeypatch.setattr(sys, "argv", ["linecast-sky", "--print", "--at", at,
                                              "--location", f"{LAT},{LNG}"])
            sky.main()
            assert capsys.readouterr().err.startswith(said)

    def test_a_named_place_is_looked_up_once(self, monkeypatch):
        from linecast import _geocode
        from linecast.terminal import live as _live, textwidth
        asked, drawn = [], []
        monkeypatch.setattr(sys, "argv", ["linecast-sky", "--print", "--location", "Portland"])
        monkeypatch.setattr(_geocode, "geocode_first",
                            lambda query, lang="en": asked.append(query)
                            or (43.66, -70.26, "Portland, Maine"))
        monkeypatch.setattr(_location, "country_for_defaults", lambda *a: None)
        monkeypatch.setattr(sky, "location_tzinfo", lambda lat, lng: ZoneInfo("America/New_York"))
        monkeypatch.setattr(textwidth, "calibrate_from_terminal", lambda: None)
        monkeypatch.setattr(sky, "render", lambda *a, **k: drawn.append(k) or "frame")
        monkeypatch.setattr(_live, "print_frame", lambda text: None)
        sky.main()
        assert asked == ["Portland"]
        assert drawn[0]["location_label"] == "Portland"


# ---------------------------------------------------------------------------
# The catalogue
# ---------------------------------------------------------------------------
class TestCatalogue:
    def test_stars_are_brightest_first(self):
        mags = [s[2] for s in sky.stars()]
        assert mags == sorted(mags)
        assert mags[0] < -1.0 and mags[-1] <= 6.5 and len(mags) > 8000

    def test_the_famous_names_are_there(self):
        proper = {n for n, _d in sky.star_names().values()}
        for name in ("Sirius", "Vega", "Polaris", "Betelgeuse", "Antares", "Canopus"):
            assert name in proper
        assert sky.star_names()[0] == ("Sirius", "α CMa")

    def test_the_stars_have_their_names_in_the_language(self):
        from linecast._i18n import LANGUAGE_CODES
        assert sky.star_names("ja")[0] == ("シリウス", "α CMa")
        assert sky.star_names("pl")[0] == ("Syriusz", "α CMa")
        assert sky.star_names("uk")[0] == ("Сіріус", "α CMa")
        assert sky.star_names("vi")[0] == ("Sao Thiên Lang", "α CMa")
        assert sky.star_names("eo")[0] == ("Siriuso", "α CMa")
        polaris = next(i for i, (n, _d) in sky.star_names().items() if n == "Polaris")
        assert sky.star_names("tr")[polaris] == ("Kutup Yıldızı", "α UMi")
        assert sky.star_names("ru")[polaris] == ("Полярная звезда", "α UMi")
        assert sky.star_names("ro")[polaris] == ("Steaua Polară", "α UMi")
        assert sky.star_names("cs")[polaris] == ("Polárka", "α UMi")
        assert sky.star_names("ru")[0] == ("Сириус", "α CMa")
        assert sky.star_names("cs")[0] == ("Sirius", "α CMa")
        # Hungarian and Slovak keep the IAU name where their Wikipedias
        # title a star by an older one (Deneb Kaitos for Diphda).
        assert sky.star_names("hu")[polaris] == ("Sarkcsillag", "α UMi")
        assert sky.star_names("hu")[0] == ("Szíriusz", "α CMa")
        assert sky.star_names("sk")[polaris] == ("Polárka", "α UMi")
        assert sky.star_names("sk")[0] == ("Sírius", "α CMa")
        diphda = next(i for i, (n, _d) in sky.star_names().items() if n == "Diphda")
        assert sky.star_names("sk")[diphda] == ("Diphda", "β Cet")
        # Welsh names the pole star, the dog star and Capella, and keeps
        # the IAU names otherwise.
        assert sky.star_names("cy")[polaris] == ("Seren y Gogledd", "α UMi")
        assert sky.star_names("cy")[0] == ("Seren y Ci", "α CMa")
        assert sky.star_names("cy")[diphda] == ("Diphda", "β Cet")
        # Persian names the stars as fa.wikipedia titles them, and writes
        # the zero-width non-joiner the query service drops.
        assert sky.star_names("fa")[0] == ("شباهنگ", "α CMa")
        assert sky.star_names("fa")[polaris] == ("جدی", "α UMi")
        betelgeuse = next(i for i, (n, _d) in sky.star_names().items() if n == "Betelgeuse")
        assert sky.star_names("fa")[betelgeuse] == ("ابط\u200cالجوزا", "α Ori")
        vega = next(i for i, (n, _d) in sky.star_names().items() if n == "Vega")
        assert sky.star_names("zh")[vega] == ("织女一", "α Lyr")
        assert sky.star_names("zh-Hant")[vega] == ("織女一", "α Lyr")
        # The traditional script names every star the simplified does, the
        # steps of 三台 with their 台 and the terrace 漸臺 with its 臺.
        hant = sky.star_names("zh-Hant")
        assert all(hant[i][0] for i, (n, _d) in sky.star_names("zh").items() if n)
        sheliak = next(i for i, (n, _d) in sky.star_names().items() if n == "Sheliak")
        talitha = next(i for i, (n, _d) in sky.star_names().items() if n == "Talitha")
        assert hant[sheliak][0] == "漸臺二" and hant[talitha][0] == "上台一"
        assert sky.star_names("en") is sky.star_names()
        assert sky.star_names("xx") == sky.star_names()
        polaris = next(i for i, (n, _d) in sky.star_names().items() if n == "Polaris")
        assert sky.star_names("th")[polaris][0] == "ดาวเหนือ"
        for code in LANGUAGE_CODES:
            # Every language keeps every star, and a translated name is
            # never the designation again.
            names = sky.star_names(code)
            assert set(names) == set(sky.star_names())
            assert all(proper != desig for proper, desig in names.values() if proper)

    def test_swahili_uses_sourced_constellation_names_and_catalogue_fallbacks(self):
        records = {r["id"]: r for r in sky.constellations()}
        assert sky.record_name(records["Cru"], "sw") == "Msalaba wa Kusini"
        assert sky.record_name(records["Sco"], "sw") == "Ng'e"
        assert sky.record_name(records["UMa"], "sw") == "Ursa Major"
        assert sky.star_names("sw")[0] == ("Sirius", "α CMa")

    def test_the_constellations_have_their_names_in_every_language(self):
        from linecast._i18n import LANGUAGE_CODES
        ursa = next(r for r in sky.constellations() if r["id"] == "UMa")
        assert ursa["name"] == "Ursa Major"
        for code in LANGUAGE_CODES:
            # Indonesian charts print the Latin names, as the IAU does.
            # Swahili keeps Latin where a local name has not been verified.
            # In Latin the IAU's names are the language's own.
            # Wikidata has no Amharic label for a constellation
            # (test_sky_names).
            if code not in ("en", "id", "sw", "la", "am"):
                assert sky.record_name(ursa, code) != ursa["name"], code
        assert sky.record_name(ursa, "pl") == "Wielka Niedźwiedzica"
        assert sky.record_name(ursa, "cy") == "Yr Arth Fawr"
        assert sky.record_name(ursa, "lt") == "Didieji Grįžulo Ratai"
        assert sky.record_name(ursa, "tl") == "Ursa Mayor"
        # Catalan Wikipedia titles its articles "Constel·lació del Burí",
        # and the bake keeps the name; Irish Wikidata writes "an tIolar"
        # as mid-sentence, and the chart starts it with a capital.
        by_id = {r["id"]: r for r in sky.constellations()}
        assert sky.record_name(by_id["Cae"], "ca") == "Burí"
        assert sky.record_name(by_id["Aql"], "ga") == "An tIolar"
        assert sky.record_name(by_id["Car"], "ga") == "An Chíle"
        # Welsh names the zodiac and a few others in Welsh, and keeps the
        # Latin where its sources do.
        records = {r["id"]: r for r in sky.constellations()}
        assert sky.record_name(records["Leo"], "cy") == "Y Llew"
        assert sky.record_name(records["CMa"], "cy") == "Y Ci Mawr"
        assert sky.record_name(records["Dra"], "cy") == "Draco"
        assert sky.record_name(ursa, "uk") == "Велика Ведмедиця"
        assert sky.record_name(ursa, "vi") == "Đại Hùng"
        assert sky.record_name(ursa, "eo") == "Granda Ursino"
        assert sky.record_name(ursa, "tr") == "Büyükayı"
        assert sky.record_name(ursa, "ru") == "Большая Медведица"
        assert sky.record_name(ursa, "ro") == "Ursa Mare"
        assert sky.record_name(ursa, "cs") == "Velká medvědice"
        assert sky.record_name(ursa, "sk") == "Veľká medvedica"
        # Hungarian takes off Wikidata's "csillagkép" and writes the
        # figures from myth as its charts do.
        assert sky.record_name(ursa, "hu") == "Nagy Medve"
        perseus = next(r for r in sky.constellations() if r["id"] == "Per")
        assert sky.record_name(perseus, "hu") == "Perszeusz"
        assert sky.record_name(perseus, "sk") == "Perzeus"
        assert sky.record_name(ursa, "fa") == "دب اکبر"
        cassiopeia = next(r for r in sky.constellations() if r["id"] == "Cas")
        assert sky.record_name(cassiopeia, "fa") == "ذات\u200cالکرسی"
        assert sky.record_name(ursa, "zh") == "大熊座"
        assert sky.record_name(ursa, "zh-Hant") == "大熊座"
        coma = next(r for r in sky.constellations() if r["id"] == "Com")
        assert sky.record_name(coma, "zh") == "后发座"
        assert sky.record_name(coma, "zh-Hant") == "后髮座"
        assert all(r["names"].get("zh-Hant") for r in sky.constellations())
        assert sky.record_name(ursa, "en") == ursa["name"]

    def test_the_constellations(self):
        records = sky.constellations()
        assert len(records) == 89   # Serpens in two parts
        orion = next(r for r in records if r["id"] == "Ori")
        assert orion["gen"] == "Orionis" and orion["lines"]
        assert sky.record_name(orion, "ja") == "オリオン座"
        assert sky.record_name(orion, "no") == "Orion"

    def test_the_milky_way_raster(self):
        raster = sky.milky_way()
        assert len(raster) == sky.MILKY_WAY_W * sky.MILKY_WAY_H
        # Bright toward the galactic centre, dark at the poles.
        w, h = sky.MILKY_WAY_W, sky.MILKY_WAY_H

        def at(ra, dec):
            col = int(w / 2.0 - ra * w / 360.0) % w
            return raster[min(h - 1, int((90.0 - dec) * h / 180.0)) * w + col]

        # Bright in the bulge about the galactic centre (the centre itself
        # is behind dust), dark at the galactic poles, and the Great Rift
        # in Cygnus darker than the star cloud beside it.
        assert max(at(266.4 + dra, -28.9 + ddec)
                   for dra in (-6, -3, 0, 3, 6) for ddec in (-6, -3, 0, 3, 6)) > 150
        assert at(192.9, 27.1) < 20 and at(12.9, -27.1) < 20
        assert at(305.0, 40.0) < at(310.0, 45.0)

    def test_the_moon_view_shares_the_stars(self):
        from linecast.moon.stars import _load_stars
        assert _load_stars()[0] == sky.stars()[0][:2]


# ---------------------------------------------------------------------------
# The words
# ---------------------------------------------------------------------------
class TestStrings:
    def test_every_language_has_every_key(self):
        from linecast._i18n import LANGUAGE_CODES
        from linecast.sky.i18n import _SKY_STRINGS
        keys = set(_SKY_STRINGS["en"])
        for code in LANGUAGE_CODES:
            assert set(_SKY_STRINGS[code]) == keys, code

    def test_every_culture_has_a_title_in_every_language(self):
        from linecast._i18n import LANGUAGE_CODES, VARIANTS
        from linecast.sky.catalogue import CULTURES
        from linecast.sky.i18n import _CULTURES
        CULTURE_TITLES = {}
        for code, names in _CULTURES.items():
            for short, title in names.items():
                CULTURE_TITLES.setdefault(short, {})[code] = title
        assert set(CULTURE_TITLES) == set(CULTURES)
        for short, titles in CULTURE_TITLES.items():
            # A regional variant names a culture only where its base does not
            # say it the same way (Hong Kong's 湯加 for Taiwan's 東加).
            assert set(LANGUAGE_CODES) <= set(titles) <= set(LANGUAGE_CODES) | set(VARIANTS), short
            for variant in set(titles) & set(VARIANTS):
                assert titles[variant] != titles[VARIANTS[variant]], (short, variant)
            for code, title in titles.items():
                assert title.strip() == title and 0 < len(title) <= 30, (short, code)

    def test_culture_title_follows_the_language(self):
        assert sky.culture_title("chinese") == "Chinese"
        assert sky.culture_title("chinese", "fr") != "Chinese"
        assert sky.culture_title("chinese", "zh") != "Chinese"
        assert sky.culture_title("chinese", "xx") == "Chinese"

    def test_oneline(self):
        from linecast.sky.oneline import sky_oneline
        line = _strip(sky_oneline(NIGHT, LAT, LNG, _runtime()))
        assert "Saturn E" in line
        noon = _strip(sky_oneline(NOON, LAT, LNG, _runtime()))
        assert noon   # the sky's name, or Venus

    def test_oneline_follows_the_culture_flag(self):
        # --culture hawaiian names directions by the star compass's houses
        from linecast.sky.oneline import sky_oneline
        iau = _strip(sky_oneline(NIGHT, LAT, LNG, _runtime()))
        hawaiian = _strip(sky_oneline(NIGHT, LAT, LNG, _runtime(), culture="hawaiian"))
        assert "Saturn" in hawaiian and hawaiian != iau

    def test_json(self):
        import json
        from linecast.sky.json import build_payload
        payload = build_payload(NIGHT, LAT, LNG, _runtime(), location="Westbrook")
        json.dumps(payload)
        assert set(payload) == {
            "schema_version", "generated_at", "timezone", "location", "view", "sun",
            "moon", "planets", "bright_stars", "limiting_magnitude",
        }
        assert payload["location"]["name"] == "Westbrook"
        assert {p["name"] for p in payload["planets"]} == set(PLANETS)
        saturn = next(p for p in payload["planets"] if p["name"] == "saturn")
        assert saturn["up"] and saturn["visible"] and saturn["compass"] == "E"
        assert payload["sun"]["sky"] == "night"
        assert all(s["up"] for s in payload["bright_stars"])


# ---------------------------------------------------------------------------
# The camera
# ---------------------------------------------------------------------------
class TestCamera:
    @pytest.mark.parametrize('key,daz,dalt', [
        ('w', 0, 1), ('a', -1, 0), ('s', 0, -1), ('d', 1, 0),
    ])
    def test_keyboard_pan_eases_in_the_requested_direction(self, monkeypatch, key, daz, dalt):
        from linecast.sky import live
        clock = [0.0]
        monkeypatch.setattr(live.time, 'monotonic', lambda: clock[0])
        wakes = []
        monkeypatch.setattr(live._live.Ticker, 'start', lambda self: wakes.append(True))
        app = live.SkyApp(lambda: NIGHT, LAT, LNG, _runtime(live=True))
        app.camera = cam = live.Camera(180, 30, 100)
        assert app.intercept('key:' + key) is False
        assert app.on_action(key) and wakes
        assert (cam.az, cam.alt) == (180, 30) and cam.moving()
        clock[0] = live.PAN_EASE / 2
        view = cam.view()
        assert view.az == pytest.approx(180 + daz * 8 * 0.875)
        assert view.alt == pytest.approx(30 + dalt * 8 * 0.875)
        clock[0] = live.PAN_EASE
        view = cam.view()
        assert view.az == pytest.approx(180 + daz * 8)
        assert view.alt == pytest.approx(30 + dalt * 8)
        assert not cam.moving() and app.minutes == 0

    def test_repeats_extend_the_pan_and_reversing_responds_immediately(self, monkeypatch):
        from linecast.sky import live
        clock = [0.0]
        monkeypatch.setattr(live.time, 'monotonic', lambda: clock[0])
        cam = live.Camera(180, 30, 100)
        cam.pan(1, 0)
        clock[0] += live.PAN_EASE / 2
        before = cam.view().az
        cam.pan(1, 0)
        assert cam.az == before  # retargeting must not snap
        clock[0] += live.PAN_EASE / 2
        assert cam.view().az > 188
        before = cam.az
        cam.pan(-1, 0)
        clock[0] += live.PAN_EASE / 2
        assert cam.view().az < before
        # A burst of repeat bytes cannot leave seconds of motion queued.
        for _ in range(100):
            cam.pan(1, 0)
        before = cam.az
        clock[0] += live.PAN_EASE + 0.01
        assert 0 < cam.view().az - before <= 16
        assert not cam.moving()

    def test_pan_scales_with_zoom_wraps_and_stops_at_the_edges(self, monkeypatch):
        from linecast.sky import live
        clock = [0.0]
        monkeypatch.setattr(live.time, 'monotonic', lambda: clock[0])
        cam = live.Camera(359, 89, 25)
        cam.pan(1, 1)
        clock[0] += live.PAN_EASE + 0.01
        assert cam.view().az == pytest.approx(1)
        assert cam.alt == 90
        cam.alt = 1
        cam.pan(0, -1)
        clock[0] += live.PAN_EASE + 0.01
        assert cam.view().alt == 0 and not cam.moving()

    def test_drag_and_flight_take_over_from_keyboard_motion(self, monkeypatch):
        from linecast.sky import live
        clock = [0.0]
        monkeypatch.setattr(live.time, 'monotonic', lambda: clock[0])
        cam = live.Camera(180, 30, 100)
        cam.pan(1, 0)
        cam.drag(5, 0)
        az = cam.az
        clock[0] += 1
        assert cam.view().az == az and not cam.moving()
        cam.release()
        cam.pan(1, 0)
        cam.fly_to(90, 20)
        clock[0] += 1
        assert (cam.view().az, cam.alt) == (90, 20)

    def test_stop_cancels_keyboard_motion(self, monkeypatch):
        from linecast.sky import live
        monkeypatch.setattr(live._live.Ticker, 'start', lambda self: None)
        app = live.SkyApp(lambda: NIGHT, LAT, LNG, _runtime(live=True))
        app.on_action('d')
        app.stop()
        assert not app.camera.moving()

    def _camera(self):
        from linecast.sky.live import Camera
        cam = Camera(180.0, 30.0, 110.0)
        cam.focal = focal_length(98.0, 110.0)
        return cam

    def test_a_drag_turns_the_view_under_the_pointer(self):
        cam = self._camera()
        cam.drag(10, 0)
        assert cam.az < 180.0          # the sky went right, the view turned left
        cam.drag(10, -4)
        assert cam.alt < 30.0          # the sky went up, the view looked down

    def test_dragging_past_the_horizon_settles_back(self):
        import time
        cam = self._camera()
        cam.drag(0, -40)               # the sky dragged up: far below the horizon
        assert cam.alt < 0.0
        cam.release()
        assert cam.moving()
        time.sleep(0.8)
        assert cam.view().alt == 0.0 and not cam.moving()

    def test_zoom_eases_and_clamps(self):
        import time
        cam = self._camera()
        assert cam.zoom(0.5)
        assert cam.moving()
        time.sleep(0.35)
        assert abs(cam.view().fov - 55.0) < 1e-6
        for _ in range(30):
            cam.zoom(0.5)
        time.sleep(0.35)
        assert cam.view().fov == FOV_MIN
        for _ in range(60):
            cam.zoom(2.0)
        time.sleep(0.35)
        assert cam.view().fov == FOV_MAX

    def test_zooming_all_the_way_out_lies_back(self):
        import time
        cam = self._camera()
        for _ in range(60):
            cam.zoom(2.0)
        time.sleep(0.7)
        assert cam.view().alt == 90.0

    def test_play_cycles_the_speeds(self):
        from linecast.sky.live import SPEEDS, SkyApp
        app = SkyApp(lambda: NIGHT, LAT, LNG, _runtime(live=True))
        seen = []
        for _ in range(len(SPEEDS) + 1):
            app.intercept("space")
            seen.append(app.speed)
        assert seen == [*SPEEDS, None]
        app.intercept("space")
        app.intercept("reset")
        assert app.speed is None and app.minutes == 0 and app.played == 0.0
        app.stop()

    def test_a_reset_mid_step_waits_for_the_step(self, monkeypatch):
        # The ticker's thread runs the clock on while the loop's resets
        # it.  A reset that landed as the step read the clock stopped
        # the clock under it: TypeError, and the ticker was gone.
        import threading
        from linecast.sky import live
        monkeypatch.setattr(live._live.Ticker, 'start', lambda self: None)
        loop = []

        class Racing(live.SkyApp):
            @property
            def played(self):
                if not loop and self.speed is not None:
                    loop.append(threading.Thread(target=self.intercept,
                                                 args=("reset",)))
                    loop[0].start()
                    loop[0].join(0.1)   # as far as it gets while the step runs
                return self.__dict__["_played"]

            @played.setter
            def played(self, value):
                self.__dict__["_played"] = value

        app = Racing(lambda: NIGHT, LAT, LNG, _runtime(live=True))
        app.intercept("space")
        app._play_mark -= 1.0
        app._step()
        loop[0].join()
        assert (app.minutes, app.played, app.speed, app._play_mark) == (0, 0.0, None, None)

    def test_the_wheel_scrubs_time(self):
        from linecast.sky.live import SkyApp
        app = SkyApp(lambda: NIGHT, LAT, LNG, _runtime(live=True))
        app.on_wheel(1, 10, 10)
        app.on_wheel(1, 10, 10)
        app.intercept("back")
        assert app.minutes == 15
        assert app.moment() == NIGHT + timedelta(minutes=15)


# ---------------------------------------------------------------------------
# The search
# ---------------------------------------------------------------------------
class TestSearch:
    def _pool(self, lang="en"):
        from linecast.sky.search import targets
        return targets(_runtime(lang=lang))

    def test_escape_and_quit_close_the_panel(self):
        # Ctrl-C on Windows arrives as 'quit'; `q` is a letter here
        from linecast.sky.search import SkySearch
        for action in ("escape", "quit"):
            panel = SkySearch(_runtime(), refresh=lambda: None)
            panel.start()
            panel.handle("char:v")
            assert panel.handle(action) is None
            assert not panel.open and panel.query == ""

    def test_finds_by_name_designation_and_constellation(self):
        from linecast.sky.search import search
        pool = self._pool()
        assert search("vega", pool)[0].label == "Vega · α Lyr"
        assert search("alpha lyr", pool)[0].label == "Vega · α Lyr"
        assert search("Orion", pool)[0].kind == "constellation"
        assert search("jup", pool)[0].key == "jupiter"
        assert search("moon", pool)[0].kind == "moon"
        assert search("xyzzy", pool) == []

    def test_finds_a_star_by_the_designation_as_it_is_typed(self):
        from linecast.sky.search import search
        pool = self._pool()
        # The component superscript is not on a keyboard, and the genitive
        # is how a chart names a star.
        for query in ("alpha centauri", "alpha cen", "α cen", "alpha1 cen"):
            assert search(query, pool)[0].label == "Rigil Kentaurus · α¹ Cen", query
        assert search("alpha lyrae", pool)[0].label == "Vega · α Lyr"
        assert search("alpha crucis", pool)[0].label == "Acrux · α¹ Cru"
        assert search("alpha bootis", pool)[0].label == "Arcturus · α Boo"
        assert search("61 cygni", pool)[0].kind == "star"

    def test_finds_asterisms_and_english_constellation_names(self):
        import math
        from linecast.sky.search import search
        from linecast.sky.catalogue import star_names, star_vectors
        pool = self._pool()
        dipper = search("big dipper", pool)[0]
        assert dipper.kind == "asterism" and dipper.label == "Big Dipper"
        assert search("plough", pool)[0] is dipper
        assert search("charles's wain", pool)[0] is dipper
        # Seven stars, centred among them: Dubhe and Alkaid both within
        # the spread, and the spread about the Dipper's real size.
        assert len(dipper.key["stars"]) == 7
        vectors = star_vectors()
        for name in ("Dubhe", "Alkaid"):
            i = next(i for i, (p, _d) in star_names().items() if p == name)
            dot = sum(a * b for a, b in zip(dipper.key["at"], vectors[i]))
            assert math.degrees(math.acos(dot)) <= dipper.spread + 1e-6
        assert 10.0 < dipper.spread < 16.0
        assert 30.0 < dipper.fov(90.0) < 60.0
        assert search("summer triangle", pool)[0].kind == "asterism"
        assert search("orion's belt", pool)[0].kind == "asterism"
        assert search("tres marías", pool)[0].label == "Orion's Belt"
        # The Pointers reach α Cen through its superscript, α¹ Cen.
        assert 3 in search("southern pointers", pool)[0].key["stars"]
        assert search("southern cross", pool)[0].key["id"] == "Cru"
        assert search("great bear", pool)[0].key["id"] == "UMa"
        # The display language's own name leads the label.
        pool_fr = self._pool("fr")
        french = search("grande casserole", pool_fr)[0]
        assert french.label == "Grande Casserole · Big Dipper"
        assert search("big dipper", pool_fr)[0] is french

    def test_asterisms_and_iau_english_names_follow_the_tradition(self):
        from linecast.sky.search import search, targets
        norse = targets(_runtime(), "norse")
        assert search("big dipper", norse)[0].kind == "asterism"
        assert search("southern cross", norse) == []
        snt = targets(_runtime(), "snt")
        assert search("southern cross", snt)[0].kind == "constellation"

    def test_whole_names_beat_prefixes_and_bright_beats_faint(self):
        from linecast.sky.search import search
        labels = [t.label for t in search("ori", self._pool())]
        assert labels[0] == "Orion"
        assert labels.index("Rigel · β Ori") < labels.index("Bellatrix · γ Ori")

    def test_the_display_language_names_work(self):
        from linecast.sky.search import search
        hits = search("Poissons", self._pool("fr"))
        assert hits and hits[0].key["id"] == "Psc"
        assert hits[0].label == "Poissons · Pisces"

    def test_a_thing_not_up_gets_its_rising(self):
        from linecast.sky.search import describe_rising, next_rising, search
        pool = self._pool()

        def scene_at(dt):
            return Scene(dt.astimezone(timezone.utc), LAT, LNG)

        orion = search("orion", pool)[0]
        assert orion.place(scene_at(NIGHT))[0] < 0.0
        rising = next_rising(orion, scene_at, NIGHT)
        assert rising is not None
        when, az = rising
        assert NIGHT < when < NIGHT + timedelta(hours=8)
        assert 45.0 < az < 135.0
        assert describe_rising(orion, rising, _runtime()).startswith("Orion rises at ")
        canopus = search("canopus", pool)[0]
        assert next_rising(canopus, scene_at, NIGHT) is None
        assert "never rises" in describe_rising(canopus, None, _runtime())

    @pytest.mark.parametrize("name, start, clock", [
        # Alphard rises in the hour the clocks go back over and repeat
        ("Alphard", datetime(2026, 10, 31, 22, 0), "01:10 EST"),
        # Altair rises just after the hour the clocks skip
        ("Altair", datetime(2026, 3, 7, 22, 0), "03:09 EDT"),
    ])
    def test_the_rising_is_timed_across_a_change_of_clock(self, name, start, clock):
        from linecast.sky.search import next_rising, search
        new_york = ZoneInfo("America/New_York")
        start = start.replace(tzinfo=new_york)

        def scene_at(dt):
            return Scene(dt.astimezone(timezone.utc), 40.71, -74.01)

        star = search(name, self._pool())[0]
        when, _az = next_rising(star, scene_at, start)
        assert when.strftime("%H:%M %Z") == clock
        before = when.astimezone(timezone.utc) - timedelta(seconds=20)
        assert star.up(scene_at(when)) and not star.up(scene_at(before))

    @pytest.mark.parametrize("name, start", [
        ("Alphard", datetime(2026, 10, 31, 22, 0)),   # the clocks go back
        ("Altair", datetime(2026, 3, 7, 22, 0)),      # the clocks go forward
    ])
    def test_the_jump_lands_after_the_rising_across_a_change_of_clock(self, name, start):
        from linecast.sky.live import SkyApp
        from linecast.sky.search import search
        start = start.replace(tzinfo=ZoneInfo("America/New_York"))
        app = SkyApp(lambda: start, 40.71, -74.01, _runtime(live=True))
        star = search(name, self._pool())[0]
        app.search.start()
        app.go_to(star)
        when, _target = app.search.jump
        app.jump()
        landed = app.moment()
        passed = landed.astimezone(timezone.utc) - when.astimezone(timezone.utc)
        assert abs(passed - timedelta(minutes=25)) <= timedelta(seconds=30)
        assert star.up(app.scene_at(landed))
        app.stop()

    def test_the_panel_flies_or_offers_the_moment(self):
        from linecast.sky.live import SkyApp
        app = SkyApp(lambda: NIGHT, LAT, LNG, _runtime(live=True))
        assert app.intercept("key:/") and app.search.open and app.text_mode()
        for ch in "orion":
            app.intercept(f"char:{ch}")
        assert app.search.results[0].label == "Orion"
        app.intercept("key:enter")
        assert app.search.open and "rises at" in app.search.note and app.search.jump
        app.intercept("key:enter")
        assert not app.search.open and app.minutes > 60
        alt, _az = app.search.pool()[0].place(app.scene_at(app.moment()))  # the Sun
        assert alt < 0.0   # still night when Orion is up
        app.intercept("key:/")
        for ch in "vega":
            app.intercept(f"char:{ch}")
        app.intercept("key:enter")
        assert not app.search.open and app.camera._fly is not None
        app.intercept("key:/")
        app.intercept("escape")
        assert not app.search.open
        app.stop()

    def test_at_flag_frames_the_target(self):
        from linecast.sky.search import search
        pool = self._pool()
        scene = Scene(NIGHT.astimezone(timezone.utc), LAT, LNG)
        saturn = search("saturn", pool)[0]
        alt, az = saturn.place(scene)
        view = default_view(scene, 100, 30, aim=(alt, az))
        assert abs(view.az - az) < 1e-9
        assert 18.0 <= search("orion", pool)[0].fov(110.0) <= 120.0

    def test_at_a_thing_not_up_opens_on_its_rising(self):
        from linecast.sky.live import SkyApp
        from linecast.sky.search import search
        app = SkyApp(lambda: NIGHT, LAT, LNG, _runtime(live=True))
        try:
            app.open_search_on("Orion", search("orion", self._pool())[0])
            assert app.search.open and app.search.query == "Orion"
            assert app.search.note.startswith("Orion rises at ") and app.search.jump
            app.intercept("key:enter")
            assert not app.search.open and app.minutes > 60
        finally:
            app.stop()

    def test_a_misspelled_name_is_offered_its_spelling(self):
        from linecast.sky.search import nearest_name, search
        pool = self._pool()
        assert search("betelgeuze", pool) == []
        assert nearest_name("Betelgeuze", pool).label.startswith("Betelgeuse")
        assert nearest_name("xyzzy", pool) is None

    def test_changing_result_dismisses_the_previous_rising_offer(self):
        from linecast.sky.live import SkyApp
        app = SkyApp(lambda: NIGHT, LAT, LNG, _runtime(live=True))
        try:
            app.intercept("key:/")
            for ch in "ori":
                app.intercept(f"char:{ch}")
            app.intercept("key:enter")
            assert app.search.jump[1].label == "Orion"

            app.intercept("back")
            selected = app.search.results[app.search.sel]
            assert selected.label == "Orion's Belt"
            assert app.search.note == "" and app.search.jump is None

            app.intercept("key:enter")
            assert app.minutes == 0
            assert app.search.open and app.search.jump[1] is selected
            assert "Orion's Belt" in app.search.note
        finally:
            app.stop()


# ---------------------------------------------------------------------------
# The sky cultures
# ---------------------------------------------------------------------------
class TestCultures:
    def test_every_choice_has_data_with_a_licence_and_credits(self):
        from linecast._config import SETTING
        from linecast.sky.catalogue import culture
        for short in SETTING["culture"].choices:
            if short == "none":
                continue
            record = culture(short)
            assert record is not None, short
            assert record["figures"] and record["title"], short
            assert "CC" in record["license"], short
            assert record["authors"], short

    def test_hawaiian_names_its_star_lines_and_stars(self):
        figures = sky.figures_for("hawaiian", "en")
        names = {f["name"] for f in figures}
        assert "Ke Ka o Makali’i" in names or "Ke Kā o Makaliʻi" in names
        stars_named = sky.names_for("hawaiian", "en")
        assert "Hokulei" in {n for n, _d in stars_named.values()}
        # No fallback: the IAU names stay out of this sky.
        assert "Vega" not in {n for n, _d in stars_named.values()}

    def test_chinese_speaks_chinese_to_chinese_readers(self):
        zh = {f["name"] for f in sky.figures_for("chinese", "zh")}
        en = {f["name"] for f in sky.figures_for("chinese", "en")}
        assert "毕宿" in zh and "Net" in en and "Net" not in zh
        # The three asterisms the index leaves without a native name
        # take theirs from the culture's translation.
        assert {"星宿", "龟", "平"} <= zh
        assert len(sky.figures_for("chinese", "zh")) == len(sky.figures_for("chinese", "en"))
        # Stellarium's index names the stars in English only; the bake
        # derives the Chinese name from the asterism and the ordinal.
        chinese = sky.names_for("chinese", "zh")
        english = {n for n, _d in sky.names_for("chinese", "en").values()}
        assert len(english) > 2000 and "Northern Pole II" in english
        # Every named star, in Chinese; an asterism both enclosures
        # keep, 三公, names its stars alike in each, as the sky does.
        assert len(chinese) == len(sky.names_for("chinese", "en"))
        chinese = {n for n, _d in chinese.values()}
        assert {"北极二", "庶子增二", "太子"} <= chinese
        assert not any(name.isascii() for name in chinese)
        modern = {n for n, _d in sky.names_for("chinese-modern", "zh").values()}
        assert "北极二" in modern

    def test_chinese_speaks_the_traditional_script_to_its_readers(self):
        # The same names in the traditional characters, for both Chinese
        # cultures; the English stays where it was, and another language
        # still gets the English.
        zh = {f["name"] for f in sky.figures_for("chinese", "zh")}
        hant = {f["name"] for f in sky.figures_for("chinese", "zh-Hant")}
        assert "毕宿" in zh and "畢宿" in hant and "毕宿" not in hant and "Net" not in hant
        assert len(hant) == len(zh)
        assert {"星宿", "龜", "平"} <= hant
        names = {n for n, _d in sky.names_for("chinese", "zh-Hant").values()}
        assert {"北極二", "庶子增二", "太子", "漸臺二", "三台一", "上台增一",
                "積屍增三", "鈇鉞一"} <= names
        assert len(names) == len({n for n, _d in sky.names_for("chinese", "zh").values()})
        assert not any(name.isascii() for name in names)
        modern = {n for n, _d in sky.names_for("chinese-modern", "zh-Hant").values()}
        assert "北極二" in modern
        assert "Net" in {f["name"] for f in sky.figures_for("chinese", "fr")}
        assert sky.culture_title("chinese", "zh-Hant") == "中國傳統"
        assert "Northern Pole II" in {
            n for n, _d in sky.names_for("chinese-modern", "en").values()}

    def test_a_culture_keeping_the_iau_figures_keeps_their_names(self):
        rey = sky.figures_for("rey", "fr")
        assert any(f["name"] == "Big Dipper" for f in rey)
        snt = sky.figures_for("snt", "fr")
        assert any(f["name"] == "Orion" for f in snt)
        # Ruelle: French names for French readers, the IAU's otherwise.
        assert any(f["name"] == "Orion" for f in sky.figures_for("ruelle", "en"))
        assert any("Orion" in f["name"] for f in sky.figures_for("ruelle", "fr"))
        assert any(n == "Vega" for n, _d in sky.names_for("snt", "en").values())

    def test_resolution_follows_flag_setting_language(self):
        from linecast import _config
        assert sky.resolve_culture("norse", "en") == ("norse", "flag")
        assert sky.resolve_culture(None, "zh") == ("chinese", "auto")
        assert sky.resolve_culture(None, "en") == (None, "auto")
        assert sky.resolve_culture("none", "zh") == (None, "flag")
        _config.write_config({"culture": "maori"})
        assert sky.resolve_culture(None, "zh") == ("maori", "config")
        _config.write_config({"culture": "none"})
        assert sky.resolve_culture(None, "zh") == (None, "config")

    def test_a_culture_draws_and_names_the_status(self):
        scene = Scene(NIGHT.astimezone(timezone.utc), LAT, LNG)
        view = default_view(scene, 100, 30, 103.0, 110.0)._replace(culture="hawaiian")
        out = _strip(_frame(NIGHT, 100, 30, view=view))
        assert "Hawaiian" in out
        assert "PISCES" not in out
        view = default_view(scene, 100, 30, 200.0, 110.0)._replace(culture="chinese")
        out = _strip(_frame(NIGHT, 100, 30, view=view, lang="zh"))
        assert sky.culture_title("chinese", "zh") in out

    def test_c_opens_the_traditions_on_the_current_one(self):
        from linecast.sky.live import SkyApp
        app = SkyApp(lambda: NIGHT, LAT, LNG, _runtime(live=True), culture="norse")
        assert app.intercept("key:c") is True
        assert app.picker.open
        assert app.picker.rows[app.picker.sel] == ("norse", "Norse")
        assert app.picker.rows[0] == (None, "IAU")
        titles = [t for _c, t in app.picker.rows[1:]]
        assert titles == sorted(titles, key=str.casefold)
        assert len(titles) == 22
        app.stop()

    def test_the_highlight_previews_and_enter_keeps_it(self):
        from linecast.sky.live import SkyApp
        app = SkyApp(lambda: NIGHT, LAT, LNG, _runtime(live=True))
        app.intercept("key:c")
        assert app.picker.sel == 0 and app.culture is None
        assert app.intercept("back") is True
        first = app.picker.rows[1][0]
        assert app.culture == first
        assert app.search.culture == first
        assert app.intercept("fwd") is True
        assert app.culture is None
        assert app.intercept("fwd") is True       # wraps to the last row
        last = app.picker.rows[-1][0]
        assert app.culture == last
        assert app.intercept("key:enter") is True
        assert not app.picker.open
        assert app.culture == last
        app.stop()

    def test_escape_puts_the_sky_back_and_c_keeps_what_is_shown(self):
        from linecast.sky.live import SkyApp
        app = SkyApp(lambda: NIGHT, LAT, LNG, _runtime(live=True), culture="maori")
        app.intercept("key:c")
        app.intercept("back")
        assert app.culture != "maori"
        assert app.intercept("escape") is True
        assert not app.picker.open and app.culture == "maori"
        app.intercept("key:c")
        app.on_wheel(-1, 0, 0)                     # wheel down moves down
        shown = app.culture
        assert shown != "maori"
        assert app.intercept("key:c") is True
        assert not app.picker.open and app.culture == shown
        app.stop()

    def test_the_open_panel_takes_every_key_and_the_drag(self):
        from linecast.sky.live import SkyApp
        app = SkyApp(lambda: NIGHT, LAT, LNG, _runtime(live=True))
        app.intercept("key:c")
        assert app.intercept("key:/") is True and not app.search.open
        assert app.intercept("key:f") is True
        assert app.on_drag(5, 0, False) is False
        assert app.picker.open
        app.stop()

    def test_the_panel_draws_and_scrolls_on_a_short_terminal(self):
        from linecast.sky.picker import CulturePicker, picker_overlay
        picker = CulturePicker("en")
        picker.start("tukano")
        tall = _strip(picker_overlay(picker, 100, 40, _runtime()))
        assert "tradition" in tall and "IAU" in tall and "Tukano" in tall
        assert "▲" not in tall and "▼" not in tall
        short = _strip(picker_overlay(picker, 100, 12, _runtime()))
        assert "Tukano" in short and "▲" in short and "▼" not in short
        picker.start(None)
        top = _strip(picker_overlay(picker, 100, 12, _runtime()))
        assert "IAU" in top and "▲" not in top and "▼" in top

    def test_the_panel_names_the_traditions_in_the_language(self):
        from linecast.sky.picker import CulturePicker, picker_overlay
        picker = CulturePicker("fr")
        picker.start("chinese")
        out = _strip(picker_overlay(picker, 100, 40, _runtime(lang="fr")))
        assert sky.culture_title("chinese", "fr") in out
        assert "Chinese" not in out

    def test_search_finds_a_star_by_the_language_s_name_or_the_iau_s(self):
        from linecast.sky.search import search, targets
        pool = targets(_runtime(lang="pl"))
        assert search("syriusz", pool)[0].label == "Syriusz · α CMa"
        assert search("sirius", pool)[0].label == "Syriusz · α CMa"
        assert search("wielki pies", pool)[0].kind == "constellation"
        pool = targets(_runtime(lang="uk"))
        assert search("сіріус", pool)[0].label == "Сіріус · α CMa"
        assert search("полярна", pool)[0].label == "Полярна зоря · α UMi"
        assert search("великий віз", pool)[0].kind == "asterism"
        pool = targets(_runtime(lang="vi"))
        assert search("thien lang", pool)[0].label == "Sao Thiên Lang · α CMa"
        assert search("đại hùng", pool)[0].kind == "constellation"
        assert search("bắc đẩu", pool)[0].kind == "asterism"
        pool = targets(_runtime(lang="eo"))
        assert search("siriuso", pool)[0].label == "Siriuso · α CMa"
        assert search("ĝemeloj", pool)[0].label == "Ĝemeloj · Gemini"
        assert search("gxemeloj", pool)[0].label == "Ĝemeloj · Gemini"
        assert search("granda ĉaro", pool)[0].kind == "asterism"
        pool = targets(_runtime(lang="tr"))
        assert search("kutup yıldızı", pool)[0].label == "Kutup Yıldızı · α UMi"
        assert search("kutup yildizi", pool)[0].label == "Kutup Yıldızı · α UMi"
        assert search("ikizler", pool)[0].label == "İkizler · Gemini"
        assert search("buyukayi", pool)[0].label == "Büyükayı · Ursa Major"
        assert search("büyük kepçe", pool)[0].kind == "asterism"
        pool = targets(_runtime(lang="ru"))
        assert search("полярная звезда", pool)[0].label == "Полярная звезда · α UMi"
        assert search("близнецы", pool)[0].label == "Близнецы · Gemini"
        assert search("большой ковш", pool)[0].kind == "asterism"
        pool = targets(_runtime(lang="ro"))
        assert search("steaua polara", pool)[0].label == "Steaua Polară · α UMi"
        assert search("gemenii", pool)[0].label == "Gemenii · Gemini"
        assert search("carul mare", pool)[0].kind == "asterism"
        pool = targets(_runtime(lang="cs"))
        assert search("polarka", pool)[0].label == "Polárka · α UMi"
        assert search("blíženci", pool)[0].label == "Blíženci · Gemini"
        assert search("velky vuz", pool)[0].kind == "asterism"
        # Unaccented, Hungarian ö ő ű and Slovak ľ é fold to the plain letters.
        pool = targets(_runtime(lang="hu"))
        assert search("sarkcsillag", pool)[0].label == "Sarkcsillag · α UMi"
        assert search("goncolszeker", pool)[0].kind == "asterism"
        assert search("vizonto", pool)[0].label == "Vízöntő · Aquarius"
        assert search("szuz", pool)[0].label == "Szűz · Virgo"
        pool = targets(_runtime(lang="sk"))
        assert search("polarka", pool)[0].label == "Polárka · α UMi"
        assert search("velka medvedica", pool)[0].label == "Veľká medvedica · Ursa Major"
        assert search("polovne psy", pool)[0].label == "Poľovné psy · Canes Venatici"
        assert search("velky voz", pool)[0].kind == "asterism"
        pool = targets(_runtime(lang="sw"))
        assert search("msalaba wa kusini", pool)[0].label == "Msalaba wa Kusini · Crux"
        assert search("crux", pool)[0].label == "Msalaba wa Kusini · Crux"
        assert search("ng'e", pool)[0].label == "Ng'e · Scorpius"
        assert search("sirius", pool)[0].label == "Sirius · α CMa"
        assert search("zuhura", pool)[0].kind == "planet"
        pool = targets(_runtime(lang="fa"))
        assert search("شباهنگ", pool)[0].label == "شباهنگ · α CMa"
        assert search("sirius", pool)[0].label == "شباهنگ · α CMa"
        assert search("دب اکبر", pool)[0].label == "دب اکبر · Ursa Major"
        # With the non-joiner, a space, or nothing, and on an Arabic keyboard.
        cassiopeia = "ذات\u200cالکرسی · Cassiopeia"
        for query in ("ذات\u200cالکرسی", "ذات الکرسی", "ذاتالکرسی", "ذات الكرسي"):
            assert search(query, pool)[0].label == cassiopeia, query
        pool = targets(_runtime(lang="zh-Hant"))
        assert search("織女一", pool)[0].label == "織女一 · α Lyr"
        assert search("大熊座", pool)[0].label == "大熊座 · Ursa Major"
        pool = targets(_runtime(lang="ja"))
        assert search("シリウス", pool)[0].key == 0

    def test_a_language_labels_the_stars_its_own_way(self):
        view = View(103.0, 30.0, 20.0, 2)
        english = _strip(_frame(NIGHT, 200, 60, view=view))
        japanese = _strip(_frame(NIGHT, 200, 60, view=view, lang="ja"))
        own = {sky.star_names()[i][0]: name
               for i, (name, _d) in sky.star_names("ja").items()
               if name and name != sky.star_names()[i][0]}
        shown = [iau for iau in own if iau in english]
        assert shown, "no translated star is in the frame"
        for iau in shown:
            assert own[iau] in japanese and iau not in japanese

    def test_search_knows_the_culture(self):
        from linecast.sky.search import search, targets
        pool = targets(_runtime(), "hawaiian")
        assert search("hokulei", pool)[0].kind == "star"
        assert search("makali", pool)[0].kind == "constellation"
        # The Orion Nebula and Orion's Belt remain; the constellation does not.
        assert all(t.kind in ("deep_sky", "asterism") for t in search("orion", pool))

    def test_digits_reach_the_view(self):
        from linecast.terminal.keys import read_key
        from unittest.mock import patch
        with patch("linecast.terminal.term.read_byte", return_value=b"7"):
            assert read_key(0) == "key:7"

    def test_culture_command(self):
        import io
        from contextlib import redirect_stdout
        from linecast import _config
        from linecast.settings import culture as culture_cmd
        with redirect_stdout(io.StringIO()):
            culture_cmd._cmd_set("norse")
        assert _config.saved("culture") == "norse"
        out = io.StringIO()
        with redirect_stdout(out):
            culture_cmd._cmd_show()
        assert "norse  [fixed]" in out.getvalue()
        with redirect_stdout(io.StringIO()):
            culture_cmd._cmd_auto()
        assert _config.saved("culture") is None
        _config.write_config({"culture": "klingon"})
        assert _config.saved("culture") is None


# ---------------------------------------------------------------------------
# The Hawaiian star compass
# ---------------------------------------------------------------------------
class TestStarCompass:
    def test_thirty_two_houses_of_eleven_and_a_quarter_degrees(self):
        houses = star_compass()
        assert len(houses) == 32
        azimuths = [h[0] for h in houses]
        assert azimuths == sorted(azimuths)
        assert all(abs((b - a) - 11.25) < 1e-9 for a, b in zip(azimuths, azimuths[1:]))
        by_az = {az: (name, quad) for az, name, quad, _c in houses}
        assert by_az[0.0] == ("ʻĀkau", "") and by_az[90.0] == ("Hikina", "")
        assert by_az[180.0] == ("Hema", "") and by_az[270.0] == ("Komohana", "")
        assert by_az[78.75] == ("Lā", "Koʻolau") and by_az[101.25] == ("Lā", "Malanai")
        assert by_az[45.0] == ("Manu", "Koʻolau") and by_az[315.0] == ("Manu", "Hoʻolua")
        assert by_az[11.25] == ("Haka", "Koʻolau") and by_az[191.25] == ("Haka", "Kona")
        assert by_az[258.75] == ("Lā", "Kona")

    def test_directions_speak_the_compass_in_force(self):
        assert compass_point(45.0, _runtime()) == "NE"
        assert compass_point(45.0, _runtime(), "hawaiian") == "Manu"
        assert compass_point(47.0, _runtime(), "hawaiian", quadrant=True) == "Manu Koʻolau"
        assert compass_point(1.0, _runtime(), "hawaiian", quadrant=True) == "ʻĀkau"
        assert compass_point(45.0, _runtime(), "norse") == "NE"
        marks = compass_marks(_runtime(), "hawaiian")
        assert len(marks) == 32 and sum(1 for m in marks if m[2]) == 4
        assert len(compass_marks(_runtime())) == 8

    def test_the_horizon_wears_the_houses(self):
        scene = Scene(NIGHT.astimezone(timezone.utc), LAT, LNG)
        view = default_view(scene, 120, 30, 90.0, 110.0)._replace(culture="hawaiian")
        out = _strip(_frame(NIGHT, 120, 30, view=view))
        assert "Hikina" in out and "Lā" in out and "Noio" in out
        assert "facing Hikina" in out
        assert " E " not in out.split("\n")[-1]
