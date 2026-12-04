"""Positions of the Sun and Moon, and the rise and set times that follow.

Low-precision ephemeris after Paul Schlyter, itself a simplification of
Meeus, "Astronomical Algorithms" (2nd ed.). Against PyEphem over 2026
and 2027 the Sun is within 0.8′ and the Moon within 6.6′, finer than a
terminal cell. The Moon's error is time as well as place: a new or
full moon comes up to five minutes early or ten late, so one within
minutes of a midnight can fall on the wrong day. Moonrise and moonset
are within a minute at middle latitudes, and a few minutes far north,
where the Moon meets the horizon at a shallow angle.

Source: https://stjarnhimlen.se/comp/ppcomp.html
"""

import math
from datetime import datetime, timedelta, timezone
from functools import lru_cache


def julian_day(dt_utc):
    """Convert a UTC datetime into Julian Day.

    Uses the Unix epoch offset: JD 2440587.5 = 1970-01-01T00:00:00Z.
    Reference: Meeus, "Astronomical Algorithms" (2nd ed.), ch. 7.
    """
    if dt_utc.tzinfo is None:
        dt_utc = dt_utc.replace(tzinfo=timezone.utc)
    return dt_utc.timestamp() / 86400.0 + 2440587.5


def _norm_deg(angle):
    """Normalize an angle to [0, 360) degrees."""
    return angle % 360.0


def _sun_mean_elements(d):
    """Sun's argument of perihelion and mean anomaly, in radians.

    Shared by the solar position and by the lunar perturbation terms,
    which are driven by the Sun's pull and so need its place in the sky.
    """
    w = math.radians(_norm_deg(282.9404 + 4.70935e-5 * d))
    m = math.radians(_norm_deg(356.0470 + 0.9856002585 * d))
    return w, m


def obliquity(d):
    """Mean obliquity of the ecliptic in radians (Meeus, eq. 22.2)."""
    return math.radians(23.4393 - 3.563e-7 * d)


def _to_equatorial(lon, lat, radius, obliq):
    """Ecliptic longitude/latitude/distance to equatorial RA/dec in degrees."""
    x = radius * math.cos(lat) * math.cos(lon)
    y = radius * math.cos(lat) * math.sin(lon)
    z = radius * math.sin(lat)
    y_eq = y * math.cos(obliq) - z * math.sin(obliq)
    z_eq = y * math.sin(obliq) + z * math.cos(obliq)
    return (_norm_deg(math.degrees(math.atan2(y_eq, x))),
            math.degrees(math.atan2(z_eq, math.hypot(x, y_eq))))


# ---------------------------------------------------------------------------
# Precession
#
# The bundled catalogue — the stars, the constellation figures, the
# Milky Way raster, the Messier objects — is in J2000 coordinates, while
# the Sun, the Moon and the planets here are computed for the equinox of
# date, as is the sidereal time that turns either to the horizon. The
# two frames meet whenever a planet is drawn among the stars, so the
# catalogue is turned forward to the equinox of date first: one rotation
# per frame, built from the IAU 1976 angles (Meeus, ch. 21).
# ---------------------------------------------------------------------------
_ARCSEC = math.radians(1.0 / 3600.0)


def precession_angles(centuries):
    """The angles zeta, z and theta, in radians, from the J2000 mean
    equinox to the mean equinox *centuries* Julian centuries later
    (Meeus, eq. 21.2, with the J2000 starting epoch)."""
    t = centuries
    return ((2306.2181 + (0.30188 + 0.017998 * t) * t) * t * _ARCSEC,
            (2306.2181 + (1.09468 + 0.018203 * t) * t) * t * _ARCSEC,
            (2004.3109 - (0.42665 + 0.041833 * t) * t) * t * _ARCSEC)


def precession_matrix(centuries):
    """The rotation from J2000 equatorial coordinates to the mean equinox
    of *centuries* Julian centuries after J2000, as a row-major 3x3
    tuple (Meeus, eq. 21.4). The identity at zero."""
    zeta, z, theta = precession_angles(centuries)
    c1, s1 = math.cos(zeta), math.sin(zeta)
    c2, s2 = math.cos(z), math.sin(z)
    c3, s3 = math.cos(theta), math.sin(theta)
    return (c1 * c3 * c2 - s1 * s2, -s1 * c3 * c2 - c1 * s2, -s3 * c2,
            c1 * c3 * s2 + s1 * c2, -s1 * c3 * s2 + c1 * c2, -s3 * s2,
            c1 * s3, -s1 * s3, c3)


@lru_cache(maxsize=8)
def _precession_for_day(day):
    return precession_matrix(day / 36525.0)


def precession_at(dt_utc):
    """The J2000-to-date rotation for a moment, to the nearest day.

    Precession moves a star about 0.0014 degrees a day, a fiftieth of a
    cell at the closest zoom, so the day is resolution enough and a live
    view that ticks by seconds reuses the same matrix all evening.
    """
    return _precession_for_day(math.floor(julian_day(dt_utc) - 2451545.0))


# A 3×3 matrix here is nine floats, row-major, as precession_matrix
# returns it. The sky and the Moon's disc build their frames the same
# way and use these three for the arithmetic.
def mat_mul(a, b):
    """The product of two 3×3 matrices."""
    return tuple(sum(a[i * 3 + k] * b[k * 3 + j] for k in range(3))
                 for i in range(3) for j in range(3))


def mat_transpose(a):
    """The transpose, which for a rotation is the rotation back."""
    return (a[0], a[3], a[6], a[1], a[4], a[7], a[2], a[5], a[8])


def mat_apply(a, v):
    """The matrix applied to the vector *v*."""
    x, y, z = v
    return (a[0] * x + a[1] * y + a[2] * z,
            a[3] * x + a[4] * y + a[5] * z,
            a[6] * x + a[7] * y + a[8] * z)


def _vector_of(ra_deg, dec_deg):
    ra, dec = math.radians(ra_deg), math.radians(dec_deg)
    c = math.cos(dec)
    return (c * math.cos(ra), c * math.sin(ra), math.sin(dec))


def _ra_dec_of(v):
    x, y, z = v
    return (_norm_deg(math.degrees(math.atan2(y, x))),
            math.degrees(math.asin(max(-1.0, min(1.0, z)))))


def precess_from_j2000(ra_deg, dec_deg, dt_utc):
    """A J2000 right ascension and declination at the mean equinox of date."""
    return _ra_dec_of(mat_apply(precession_at(dt_utc), _vector_of(ra_deg, dec_deg)))


def precess_to_j2000(ra_deg, dec_deg, dt_utc):
    """An of-date right ascension and declination back in the J2000 frame,
    for comparing a body with the catalogue on the catalogue's terms."""
    return _ra_dec_of(mat_apply(mat_transpose(precession_at(dt_utc)),
                                _vector_of(ra_deg, dec_deg)))


def sun_ecliptic(dt_utc):
    """Geocentric Sun ecliptic longitude (radians) and distance (AU).

    Schlyter's solar position, the companion to _moon_ecliptic. The Sun's
    orbit needs no perturbation terms at this precision: one Kepler solve
    puts it within about 0.01 degrees, which is finer than the Moon. Its
    ecliptic latitude is zero by definition.

    Source: https://stjarnhimlen.se/comp/ppcomp.html#5
    """
    d = julian_day(dt_utc) - 2451543.5
    w, m = _sun_mean_elements(d)
    e = 0.016709 - 1.151e-9 * d

    e_anom = m + e * math.sin(m) * (1.0 + e * math.cos(m))
    x_v = math.cos(e_anom) - e
    y_v = math.sqrt(1.0 - e * e) * math.sin(e_anom)
    return math.atan2(y_v, x_v) + w, math.hypot(x_v, y_v)


def sun_ra_dec(dt_utc):
    """Geocentric Sun right ascension/declination in degrees."""
    lon, radius = sun_ecliptic(dt_utc)
    return _to_equatorial(lon, 0.0, radius,
                          obliquity(julian_day(dt_utc) - 2451543.5))


def sun_declination(dt_utc):
    """Sun's declination in degrees."""
    return sun_ra_dec(dt_utc)[1]


def _moon_ecliptic(dt_utc):
    """Geocentric Moon ecliptic longitude and latitude, in radians.

    Paul Schlyter's lunar ephemeris, a simplification of the method in
    Meeus, "Astronomical Algorithms" (2nd ed.), ch. 47: two-body orbital
    elements, then the perturbation terms below, which are what the Sun's
    pull does to the orbit. With them the position is good to about six
    arcminutes; without them it strays by up to a couple of degrees, and
    the Moon's age with it.

    Source: https://stjarnhimlen.se/comp/ppcomp.html#15
    Orbital elements epoch: 2000-Jan-0.0 (JD 2451543.5).

    Element key:
      N  — longitude of the ascending node (deg)
      i  — orbital inclination (deg)
      w  — argument of perigee (deg)
      a  — semi-major axis (Earth radii)
      e  — orbital eccentricity
      M  — mean anomaly (deg)
    """
    jd = julian_day(dt_utc)
    # Days since the orbital elements epoch (2000-Jan-0.0 = JD 2451543.5)
    d = jd - 2451543.5

    # Lunar orbital elements (Schlyter, epoch 2000-Jan-0.0)
    n = math.radians(_norm_deg(125.1228 - 0.0529538083 * d))      # ascending node
    inc = math.radians(5.1454)                                      # inclination
    w = math.radians(_norm_deg(318.0634 + 0.1643573223 * d))       # argument of perigee
    a = 60.2666                                                     # semi-major axis (Earth radii)
    e = 0.0549                                                      # eccentricity
    m = math.radians(_norm_deg(115.3654 + 13.0649929509 * d))      # mean anomaly

    e_anom = m + e * math.sin(m) * (1.0 + e * math.cos(m))
    x_v = a * (math.cos(e_anom) - e)
    y_v = a * (math.sqrt(1.0 - e * e) * math.sin(e_anom))
    true_anom = math.atan2(y_v, x_v)
    radius = math.hypot(x_v, y_v)

    x_h = radius * (
        math.cos(n) * math.cos(true_anom + w)
        - math.sin(n) * math.sin(true_anom + w) * math.cos(inc)
    )
    y_h = radius * (
        math.sin(n) * math.cos(true_anom + w)
        + math.cos(n) * math.sin(true_anom + w) * math.cos(inc)
    )
    z_h = radius * (math.sin(true_anom + w) * math.sin(inc))

    lon = math.atan2(y_h, x_h)
    lat = math.atan2(z_h, math.hypot(x_h, y_h))

    # Schlyter's perturbation terms, in degrees, each an amplitude and
    # the sine of a sum of four arguments: the Sun's mean anomaly, the
    # Moon's, the mean elongation, and the argument of latitude. They
    # are written out rather than summed from a table because every
    # moonrise and every phase is found by calling this a hundred times.
    sun_w, ms = _sun_mean_elements(d)
    moon_lon = n + w + m                  # Moon's mean longitude
    dd = moon_lon - (sun_w + ms)          # mean elongation
    ff = moon_lon - n                     # argument of latitude
    dd2 = 2 * dd
    sin = math.sin

    # The first three longitude terms are the named classical
    # inequalities, and between them they move the Moon by up to two
    # degrees, which is four lunar diameters.
    lon += math.radians(
        - 1.274 * sin(m - dd2)            # evection
        + 0.658 * sin(dd2)                # variation
        - 0.186 * sin(ms)                 # yearly equation
        - 0.059 * sin(2 * m - dd2)
        - 0.057 * sin(ms + m - dd2)
        + 0.053 * sin(m + dd2)
        + 0.046 * sin(dd2 - ms)
        + 0.041 * sin(m - ms)
        - 0.035 * sin(dd)                 # parallactic equation
        - 0.031 * sin(ms + m)
        - 0.015 * sin(2 * ff - dd2)
        + 0.011 * sin(m - 4 * dd)
    )
    lat += math.radians(
        - 0.173 * sin(ff - dd2)
        - 0.055 * sin(m - dd2 - ff)
        - 0.046 * sin(m - dd2 + ff)
        + 0.033 * sin(ff + dd2)
        + 0.017 * sin(2 * m + ff)
    )
    # Schlyter perturbs the distance too, but direction is what the
    # callers here want, and the two-body radius is already within a
    # percent — good enough for the parallax and crescent width the
    # Hawaiian calendar reads from it.

    return lon, lat, radius


def moon_ra_dec(dt_utc):
    """Geocentric Moon right ascension/declination in degrees."""
    lon, lat, _dist = _moon_ecliptic(dt_utc)
    return _to_equatorial(lon, lat, 1.0,
                          obliquity(julian_day(dt_utc) - 2451543.5))


def moon_distance_er(dt_utc):
    """Moon distance in Earth radii (two-body, unperturbed: ~1%)."""
    return _moon_ecliptic(dt_utc)[2]


def gmst_deg(dt_utc):
    """Greenwich mean sidereal time in degrees.

    Uses the IAU 1982 expression for GMST as a function of Julian Date.
    Reference: Meeus, "Astronomical Algorithms" (2nd ed.), eq. 12.4.
    J2000.0 epoch = JD 2451545.0; Julian century = 36525 days.
    """
    jd = julian_day(dt_utc)
    t = (jd - 2451545.0) / 36525.0
    gmst = (
        280.46061837
        + 360.98564736629 * (jd - 2451545.0)
        + 0.000387933 * t * t
        - (t * t * t) / 38710000.0
    )
    return _norm_deg(gmst)


def _lst_deg(dt_utc, lng_deg):
    """Local mean sidereal time in degrees."""
    return _norm_deg(gmst_deg(dt_utc) + lng_deg)


def _hour_angle(dt_utc, lng_deg, ra_deg):
    """The hour angle of a point at *ra_deg* for the observer, in degrees
    from -180 to 180, positive west of the meridian (Meeus, ch. 13)."""
    return (_lst_deg(dt_utc, lng_deg) - ra_deg + 540.0) % 360.0 - 180.0


def _moon_altitude_deg(dt_utc, lat_deg, lng_deg):
    """Approximate Moon altitude for a UTC datetime and observer lat/lng.

    Standard altitude formula (Meeus, ch. 13):
      sin(alt) = sin(lat)*sin(dec) + cos(lat)*cos(dec)*cos(ha)
    Geocentric: parallax and refraction are not corrected here, and
    MOON_RISE_ALTITUDE_DEG stands in for the pair of them; moon_altitude
    gives the altitude seen from the ground.
    """
    ra_deg, dec_deg = moon_ra_dec(dt_utc)
    hour_angle = math.radians(_hour_angle(dt_utc, lng_deg, ra_deg))

    lat = math.radians(lat_deg)
    dec = math.radians(dec_deg)
    sin_alt = (
        math.sin(lat) * math.sin(dec)
        + math.cos(lat) * math.cos(dec) * math.cos(hour_angle)
    )
    sin_alt = max(-1.0, min(1.0, sin_alt))
    return math.degrees(math.asin(sin_alt))


def moon_azimuth_deg(dt_utc, lat_deg, lng_deg):
    """Approximate Moon azimuth, degrees east of north.

    The companion to _moon_altitude_deg: same RA/dec and hour angle
    (Meeus, ch. 13), so knowing which way to look costs only the second
    trig call.  Meeus measures azimuth westward from south; the +180
    turns that into the compass bearing the rest of the app speaks.
    """
    ra_deg, dec_deg = moon_ra_dec(dt_utc)
    hour_angle = math.radians(_hour_angle(dt_utc, lng_deg, ra_deg))

    lat = math.radians(lat_deg)
    dec = math.radians(dec_deg)
    azimuth = math.atan2(
        math.sin(hour_angle),
        math.cos(hour_angle) * math.sin(lat) - math.tan(dec) * math.cos(lat),
    )
    return (math.degrees(azimuth) + 180.0) % 360.0


def moon_parallactic_deg(dt_utc, lat_deg, lng_deg):
    """Approximate parallactic angle of the Moon, in degrees.

    The angle at the Moon between the direction to the celestial pole and
    the direction to the observer's zenith (Meeus, ch. 14):
      tan(q) = sin(ha) / (tan(lat)*cos(dec) - sin(dec)*cos(ha))
    This is how far the Moon appears rotated from pole-up, and it turns
    with the hour angle as the Moon crosses the sky as well as with
    latitude. Positive east of the meridian; zero for a Moon due south of
    a northern observer.
    """
    ra_deg, dec_deg = moon_ra_dec(dt_utc)
    hour_angle = math.radians(_hour_angle(dt_utc, lng_deg, ra_deg))

    lat = math.radians(lat_deg)
    dec = math.radians(dec_deg)
    return math.degrees(math.atan2(
        math.sin(hour_angle),
        math.tan(lat) * math.cos(dec) - math.sin(dec) * math.cos(hour_angle),
    ))


# The Moon rises and sets, by the almanacs' rule, when its upper limb
# touches the horizon, lifted by 34′ of refraction: the Sun's rule
# (SUNRISE_DEPRESSION_DEG below), with the parallax that puts the Moon
# about a degree lower than the Earth's centre sees it. Meeus (ch. 15)
# gives that moment as a geocentric altitude of 0.7275 times the
# parallax less 34′, which at the Moon's mean distance is 0.125°. The
# moonrise and moonset are timed by it, and every view says the Moon is
# up above it.
MOON_RISE_ALTITUDE_DEG = 0.125

# A star or a planet rises and sets, by the almanacs' rule, when it is
# on the horizon as it is seen: refraction lifts it 34′ there, so its
# geometric altitude is then 34′ below 0 (Meeus, ch. 15). A point of
# light has no semi-diameter, as the Sun has, and no parallax worth the
# name, as the Moon has. The sky says a star or a planet is up above it.
POINT_RISE_ALTITUDE_DEG = -34.0 / 60.0


def shown_altitude(alt_deg, up):
    """An altitude as a whole number of degrees, at least 0 for a thing
    that is up: just risen, its centre is still below the horizon."""
    return f"{max(0.0, alt_deg) if up else alt_deg:.0f}"


def _refine_moon_crossing_utc(t0_utc, t1_utc, lat_deg, lng_deg, threshold_deg):
    """Refine a moonrise/moonset crossing between two UTC datetimes.

    Uses bisection (16 iterations → ~30 second precision) to locate the
    zero-crossing of (altitude - threshold) between the bracketing times.
    """
    f0 = _moon_altitude_deg(t0_utc, lat_deg, lng_deg) - threshold_deg
    f1 = _moon_altitude_deg(t1_utc, lat_deg, lng_deg) - threshold_deg
    if f0 == 0:
        return t0_utc
    if f1 == 0:
        return t1_utc

    lo, hi = t0_utc, t1_utc
    vlo = f0
    for _ in range(16):
        mid = lo + timedelta(seconds=(hi - lo).total_seconds() / 2.0)
        vmid = _moon_altitude_deg(mid, lat_deg, lng_deg) - threshold_deg
        if vlo == 0:
            return lo
        if vlo * vmid <= 0:
            hi = mid
        else:
            lo, vlo = mid, vmid
        if abs((hi - lo).total_seconds()) < 30:
            break
    return lo + timedelta(seconds=(hi - lo).total_seconds() / 2.0)


def moon_events_for_local_date(local_date, lat_deg, lng_deg, tzinfo,
                               threshold_deg=MOON_RISE_ALTITUDE_DEG, since=None):
    """Return (moonrise_local, moonset_local) for one local calendar date.

    The threshold is the geocentric altitude the Moon rises and sets at,
    MOON_RISE_ALTITUDE_DEG: refraction (~0.57° at the horizon) and the
    lunar parallax (~0.95°) partly cancel, and put the moment its upper
    limb clears the horizon at about 0.125° above the true horizon for
    the Earth's centre (Meeus, ch. 15).

    Events are found by stepping in 10-minute increments, detecting sign
    changes in (altitude - threshold), then refining via bisection.

    With *since*, only the events later than that moment count. Far
    north or south a date can hold two moonrises, or two moonsets, when
    the Moon's declination swings quickly, and the one still to come is
    the second.
    """
    start_local = datetime(local_date.year, local_date.month, local_date.day, tzinfo=tzinfo)
    end_local = start_local + timedelta(days=1)
    start_utc = start_local.astimezone(timezone.utc)
    end_utc = end_local.astimezone(timezone.utc)

    rise = None
    sset = None
    step = timedelta(minutes=10)
    t_prev = start_utc
    v_prev = _moon_altitude_deg(t_prev, lat_deg, lng_deg) - threshold_deg
    t_cur = t_prev + step

    while t_cur <= end_utc and (rise is None or sset is None):
        v_cur = _moon_altitude_deg(t_cur, lat_deg, lng_deg) - threshold_deg
        crossing = (
            v_prev == 0
            or v_cur == 0
            or (v_prev < 0 <= v_cur)
            or (v_prev > 0 >= v_cur)
        )
        if crossing:
            cross_utc = _refine_moon_crossing_utc(
                t_prev, t_cur, lat_deg, lng_deg, threshold_deg
            )
            before = _moon_altitude_deg(
                cross_utc - timedelta(minutes=1), lat_deg, lng_deg
            ) - threshold_deg
            after = _moon_altitude_deg(
                cross_utc + timedelta(minutes=1), lat_deg, lng_deg
            ) - threshold_deg
            is_rise = after > before
            cross_local = cross_utc.astimezone(tzinfo)
            if (start_local <= cross_local < end_local
                    and (since is None or cross_local > since)):
                if is_rise and rise is None:
                    rise = cross_local
                elif not is_rise and sset is None:
                    sset = cross_local

        t_prev, v_prev = t_cur, v_cur
        t_cur += step

    return rise, sset


def moon_transits_for_local_date(local_date, lng_deg, tzinfo):
    """Local instants the Moon crosses the meridian on one local date.

    Returns (upper, lower): the meridian transit and anti-transit as
    aware local datetimes, either None on a date without one — the
    lunar day runs about 24h50m, so a date can miss one of the pair.
    Latitude plays no part: a transit is the hour angle reaching 0°
    (upper) or 180° (lower). Solunar tables put their major activity
    periods at these two moments, their minors at moonrise and moonset.
    """
    start_local = datetime(local_date.year, local_date.month,
                           local_date.day, tzinfo=tzinfo)
    end_local = start_local + timedelta(days=1)
    start_utc = start_local.astimezone(timezone.utc)
    end_utc = end_local.astimezone(timezone.utc)

    def offset(dt_utc, kind):
        ra_deg, _dec = moon_ra_dec(dt_utc)
        h = _norm_deg(gmst_deg(dt_utc) + lng_deg - ra_deg)
        return (h + 180.0) % 360.0 - 180.0 if kind == "upper" else h - 180.0

    found = {"upper": None, "lower": None}
    step = timedelta(minutes=30)
    for kind in found:
        t_prev, v_prev = start_utc, offset(start_utc, kind)
        t_cur = t_prev + step
        while t_cur <= end_utc and found[kind] is None:
            v_cur = offset(t_cur, kind)
            # The hour angle gains ~14.5° an hour; a small ascending
            # zero crossing is a transit, a big jump is the wrap.
            if v_prev < 0 <= v_cur and v_cur - v_prev < 180.0:
                lo, hi = t_prev, t_cur
                for _ in range(20):
                    mid = lo + (hi - lo) / 2
                    if offset(mid, kind) < 0:
                        lo = mid
                    else:
                        hi = mid
                cross_local = (lo + (hi - lo) / 2).astimezone(tzinfo)
                if start_local <= cross_local < end_local:
                    found[kind] = cross_local
            t_prev, v_prev = t_cur, v_cur
            t_cur += step
    return found["upper"], found["lower"]


def _angular_separation(ra1, dec1, ra2, dec2):
    """Angle between two equatorial directions, in degrees."""
    ra1, dec1, ra2, dec2 = (math.radians(v) for v in (ra1, dec1, ra2, dec2))
    cos_sep = (math.sin(dec1) * math.sin(dec2)
               + math.cos(dec1) * math.cos(dec2) * math.cos(ra1 - ra2))
    return math.degrees(math.acos(max(-1.0, min(1.0, cos_sep))))


def moon_phase_frac(dt_utc):
    """Where the Moon stands in its cycle, in [0, 1).

    0 is new, 0.25 first quarter, 0.5 full, 0.75 last quarter. This is
    the difference in ecliptic longitude between Moon and Sun, which is
    how the almanacs define the principal phases: new moon is the moment
    the two longitudes agree. The angle between them in the sky will not
    serve, because the Moon rides up to five degrees off the ecliptic and
    so never quite reaches 0° or 180° from the Sun.

    Measuring the real angle rather than counting mean synodic months
    also keeps an eccentric orbit from naming the wrong phase: the Moon
    runs ahead of and behind the mean by the better part of a day.
    """
    moon_lon, _lat, _dist = _moon_ecliptic(dt_utc)
    sun_lon, _r = sun_ecliptic(dt_utc)
    return ((math.degrees(moon_lon - sun_lon)) % 360.0) / 360.0


def moon_illuminated_fraction(dt_utc):
    """Lit fraction of the Moon's disc, in [0, 1].

    For a sphere lit from one side the fraction is (1 − cos elongation)/2.
    Here the elongation is the true angle between Moon and Sun in the
    sky, ecliptic latitude and all -- unlike the phase fraction, which
    wants longitude only. It is why a total eclipse is rare: at most new
    moons the Moon passes a few degrees clear of the Sun, and a sliver
    stays lit.
    """
    moon_ra, moon_dec = moon_ra_dec(dt_utc)
    sun_ra, sun_dec = sun_ra_dec(dt_utc)
    elong = math.radians(
        _angular_separation(moon_ra, moon_dec, sun_ra, sun_dec))
    return (1.0 - math.cos(elong)) / 2.0


def _position_angle(ra, dec, ra_to, dec_to):
    """Position angle of one sky point seen from another, in degrees.

    Measured at (ra, dec) from the direction of the celestial north pole,
    round through east (Meeus, eq. 48.5). Used for both the bright limb
    and the Moon's own axis; only the target differs.
    """
    d_ra = math.radians(ra_to - ra)
    dec = math.radians(dec)
    dec_to = math.radians(dec_to)
    return math.degrees(math.atan2(
        math.cos(dec_to) * math.sin(d_ra),
        math.sin(dec_to) * math.cos(dec)
        - math.cos(dec_to) * math.sin(dec) * math.cos(d_ra),
    ))


def moon_bright_limb_deg(dt_utc):
    """Position angle of the Moon's bright limb, in degrees.

    The lit edge points at the Sun, and the Sun is rarely square to the
    Moon's poles, so this is what keeps the terminator from being drawn
    at the wrong slant.
    """
    moon_ra, moon_dec = moon_ra_dec(dt_utc)
    sun_ra, sun_dec = sun_ra_dec(dt_utc)
    return _position_angle(moon_ra, moon_dec, sun_ra, sun_dec)


def moon_axis_deg(dt_utc):
    """Position angle of the Moon's north pole, in degrees.

    The Moon's axis leans only 1.5° from the pole of the ecliptic, so the
    ecliptic pole stands in for it. That is worth doing rather than
    assuming the celestial pole, which is a further 23.4° away and would
    hang the maria at a visible tilt. The remaining degree and a half is
    libration, which belongs to a longer calculation than this one.
    """
    obliq = math.degrees(obliquity(julian_day(dt_utc) - 2451543.5))
    moon_ra, moon_dec = moon_ra_dec(dt_utc)
    return _position_angle(moon_ra, moon_dec, 270.0, 90.0 - obliq)


def _phase_offset(dt_utc, target_frac):
    """Signed distance from *target_frac* in the cycle, in (-0.5, 0.5]."""
    return (moon_phase_frac(dt_utc) - target_frac + 0.5) % 1.0 - 0.5


def next_moon_phase_utc(after_utc, target_frac, backwards=False):
    """When the Moon next reaches *target_frac* of its cycle.

    0 is new and 0.5 full. Steps through the cycle looking for the moment
    the phase crosses the target, then bisects it — the same shape as the
    moonrise search, and for the same reason: the Moon does not move at
    an even rate, so the crossing has to be found rather than
    extrapolated from a mean month. Returns a UTC datetime, or None if no
    crossing turns up within a cycle, which should not happen.
    """
    step = timedelta(hours=6) * (-1 if backwards else 1)
    steps = int(31 * 24 / 6) + 1
    t_prev = after_utc
    g_prev = _phase_offset(t_prev, target_frac)
    # The phase only ever advances, and never more than a day and a
    # half ahead of or behind its mean rate, so the steps that cannot
    # hold the crossing are skipped: all but the last three days of the
    # mean wait. The search stays on the grid it would have walked.
    wait = ((g_prev if backwards else -g_prev) % 1.0) * 29.53058867
    skip = max(0, min(steps - 1, int((wait - 3.0) * 4)))
    if skip:
        t_prev += step * skip
        g_prev = _phase_offset(t_prev, target_frac)
    for _ in range(steps - skip):
        t_cur = t_prev + step
        g_cur = _phase_offset(t_cur, target_frac)
        # A crossing is a small step over zero; the half-cycle jump
        # between +0.5 and -0.5 is the wrap, not the target.
        crossed = (g_prev < 0.0 <= g_cur) if not backwards else (g_cur < 0.0 <= g_prev)
        if crossed and abs(g_cur - g_prev) < 0.25:
            lo, hi = (t_prev, t_cur) if not backwards else (t_cur, t_prev)
            for _ in range(32):
                mid = lo + (hi - lo) / 2
                if _phase_offset(mid, target_frac) < 0.0:
                    lo = mid
                else:
                    hi = mid
            return lo + (hi - lo) / 2
        t_prev, g_prev = t_cur, g_cur
    return None


def moon_age_days(dt_utc):
    """Days since the last new moon."""
    last_new = next_moon_phase_utc(dt_utc, 0.0, backwards=True)
    if last_new is None:
        return moon_phase_frac(dt_utc) * 29.53058867
    return (dt_utc - last_new).total_seconds() / 86400.0


def alt_az_deg(ra_deg, dec_deg, dt_utc, lat_deg, lng_deg):
    """Altitude and azimuth (degrees east of north) of a point at *ra_deg*,
    *dec_deg*, for the observer, geocentric (Meeus, ch. 13)."""
    hour_angle = math.radians(_hour_angle(dt_utc, lng_deg, ra_deg))
    lat = math.radians(lat_deg)
    dec = math.radians(dec_deg)
    sin_alt = (math.sin(lat) * math.sin(dec)
               + math.cos(lat) * math.cos(dec) * math.cos(hour_angle))
    alt = math.degrees(math.asin(max(-1.0, min(1.0, sin_alt))))
    az = math.atan2(
        math.sin(hour_angle),
        math.cos(hour_angle) * math.sin(lat) - math.tan(dec) * math.cos(lat),
    )
    return alt, (math.degrees(az) + 180.0) % 360.0


def sun_alt_az_deg(dt_utc, lat_deg, lng_deg):
    """The Sun's altitude and azimuth for the observer, in degrees."""
    ra, dec = sun_ra_dec(dt_utc)
    return alt_az_deg(ra, dec, dt_utc, lat_deg, lng_deg)


def subsolar_point(dt_utc):
    """(lat, lng) in degrees of the place with the Sun overhead: its
    declination, and the meridian it is crossing, where its hour angle
    is zero, from -180 to 180. sun_alt_az_deg gives 90° there."""
    ra, dec = sun_ra_dec(dt_utc)
    return dec, (ra - gmst_deg(dt_utc) + 540.0) % 360.0 - 180.0


def moon_horizontal_parallax_deg(dt_utc):
    """The Moon's horizontal parallax: how far below its geocentric place
    an observer with the Moon on the horizon sees it, about a degree.
    The topocentric altitude is the geocentric one less this times the
    cosine of the altitude."""
    return math.degrees(math.asin(1.0 / moon_distance_er(dt_utc)))


def moon_altitude(dt_utc, lat_deg, lng_deg, geocentric_deg=None):
    """(altitude, up): the Moon's altitude in degrees as it is seen from
    the ground, the parallax taken off, and whether it is up by the rule
    its rise and set are timed by. For a few minutes after it rises the
    altitude of its centre is still below zero, as the Sun's is just
    after sunrise. *geocentric_deg*, where the caller has it, is the
    geocentric altitude, so it is not worked out twice."""
    geo = (_moon_altitude_deg(dt_utc, lat_deg, lng_deg)
           if geocentric_deg is None else geocentric_deg)
    seen = geo - moon_horizontal_parallax_deg(dt_utc) * math.cos(math.radians(geo))
    return seen, geo > MOON_RISE_ALTITUDE_DEG


# ---------------------------------------------------------------------------
# The Sun's day: transit, and the moments it reaches a depression
#
# The traditional hours (astro.hours and its tables) want the moment the Sun
# is a given angle below the horizon, rising or setting, for angles the
# 0.833° horizon does not cover: 16.1° for alot hashachar, 7°21′40″ for
# the Edo 明六つ, 18° for Fajr. Each is one root of the altitude on one
# side of the transit, and the altitude is monotonic on each side, so a
# bisection over the ephemeris finds it to the second.
# ---------------------------------------------------------------------------

def _to_utc(dt):
    """An aware UTC datetime for *dt*; a naive one is machine-local."""
    if dt.tzinfo is None:
        dt = dt.astimezone()
    return dt.astimezone(timezone.utc)


def sun_transit_utc(local_date, lng_deg, tzinfo=None):
    """The Sun's upper transit on the local date, in UTC.

    Solved from the hour angle: at transit the local sidereal time
    equals the Sun's right ascension. Two corrections from a mean-noon
    guess bring it within a second; the Sun's RA moves a degree a day.
    """
    local_noon = datetime(local_date.year, local_date.month, local_date.day, 12,
                          tzinfo=tzinfo)
    t = _to_utc(local_noon)
    for _ in range(3):
        ra, _dec = sun_ra_dec(t)
        t -= timedelta(hours=_hour_angle(t, lng_deg, ra) / 15.0 / 1.0027379)
    return t


def sun_depression_utc(local_date, lat_deg, lng_deg, depression_deg,
                       evening, tzinfo=None):
    """When the Sun's centre is *depression_deg* below the horizon on the
    local date, rising (morning) or setting (*evening*), in UTC; None
    when it never is: a Nordic June at 16.1°, a polar night at 0.833°.

    The altitude climbs from the lower transit to the upper and falls
    again, so each half of the day holds one crossing at most.
    """
    target = -depression_deg
    noon = sun_transit_utc(local_date, lng_deg, tzinfo)

    def alt(t):
        return sun_alt_az_deg(t, lat_deg, lng_deg)[0]

    if alt(noon) < target:
        return None
    lo, hi = (noon, noon + timedelta(hours=12)) if evening else (noon - timedelta(hours=12), noon)
    far = hi if evening else lo
    if alt(far) > target:
        return None
    # Bisection to the second: 2^-17 of twelve hours.
    for _ in range(17):
        mid = lo + (hi - lo) / 2
        above = alt(mid) > target
        if above == evening:
            lo = mid
        else:
            hi = mid
    return lo + (hi - lo) / 2


# The sunrise and sunset the published tables give: the Sun's upper
# limb on a sea-level horizon, refracted, which puts its centre 0.833°
# below it (34′ of refraction and 16′ of semi-diameter).
SUNRISE_DEPRESSION_DEG = 0.833


@lru_cache(maxsize=1024)
def sunrise_sunset(local_date, lat_deg, lng_deg, tzinfo=None):
    """(sunrise, sunset) on the local date, as aware datetimes in
    *tzinfo*, or the machine's zone without one.

    This is the app's one sunrise: the sunshine views, the month views
    of the tides and the weather, and the traditional hours all read
    the Sun's crossing of the horizon from sun_depression_utc. A day
    the Sun does not rise is (None, None), and a day it does not set
    runs from its midnight to the next. So does a day at the edge of
    the midnight sun on which it only rises, or only sets, since the
    Sun is up the rest of that day round. Cached, since a view that
    repaints by the second asks for the same day again and again.
    """
    rise = sun_depression_utc(local_date, lat_deg, lng_deg, SUNRISE_DEPRESSION_DEG,
                              False, tzinfo)
    sset = sun_depression_utc(local_date, lat_deg, lng_deg, SUNRISE_DEPRESSION_DEG,
                              True, tzinfo)

    def local(dt):
        return dt.astimezone(tzinfo) if tzinfo else dt.astimezone()

    if rise is None or sset is None:
        # Both edges are missing when the Sun stays down, and one or
        # both when it stays up; its height at transit says which.
        noon = sun_transit_utc(local_date, lng_deg, tzinfo)
        if sun_alt_az_deg(noon, lat_deg, lng_deg)[0] < -SUNRISE_DEPRESSION_DEG:
            return None, None
        start = datetime(local_date.year, local_date.month, local_date.day, tzinfo=tzinfo)
        end = start + timedelta(days=1)
        return (start, end) if tzinfo else (start.astimezone(), end.astimezone())
    return local(rise), local(sset)


def sun_crossings(local_date, lat_deg, lng_deg, tzinfo=None):
    """(sunrise, sunset) where the Sun crosses the horizon that day:
    sunrise_sunset's, but (None, None) for a day it does not set, whose
    midnight to midnight is the daylight it has and not a rise and a
    set.  For the lines a month view draws at each crossing."""
    rise, sset = sunrise_sunset(local_date, lat_deg, lng_deg, tzinfo)
    # the span starts on the stroke of midnight, which no computed
    # sunrise does; a sunset past midnight (Reykjavik in June) is real
    if rise is not None and rise.time() == datetime.min.time() and sset.date() > local_date:
        return None, None
    return rise, sset
