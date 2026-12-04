"""Galaxies, nebulae and clusters: catalogue positions, extended sky glows.

The glows are schematic, scaled by angular size; they are not photographs
or a calibrated model of visual detectability. Integrated magnitude alone
cannot describe the visibility of an extended object. A modest penalty
for diffuse light keeps these behind the stars, fading out in twilight.
"""

import gzip
import json
import math
from functools import lru_cache

from linecast._i18n import base_language
from linecast._log import log_failure
from linecast.astro.ephemeris import mat_apply
from linecast.sky.catalogue import _DATA, equatorial_vector
from linecast.sky.scene import alt_az_of, extinction


@lru_cache(maxsize=1)
def objects():
    try:
        records = json.loads(gzip.decompress((_DATA / 'sky-objects.json.gz').read_bytes()))
        for r in records:
            r['at'] = equatorial_vector(math.radians(r['ra']), math.radians(r['dec']))
        return sorted(records, key=lambda r: (r['mag'], r['id']))
    except Exception as exc:
        log_failure('sky', 'deep-sky object load', exc, fallback='no deep-sky objects')
        return []


def object_name(record, lang):
    """The object's name in *lang*, or its base language's for a regional
    variant (fr-CA reads French), or the English one."""
    names = record['names']
    return names.get(lang) or names.get(base_language(lang)) or record['name']


def paint(fb, scene, lens, frame, eye_limit, color):
    """Paint under stars and bodies; return label anchors and hover targets.

    The catalogue positions are J2000, so they reach the horizon and the
    screen through the scene's precessed frames, as the stars do.
    """
    labels, hits = [], []
    if scene.darkness <= 0:
        return labels, hits
    f, aspect = lens.f, lens.aspect
    u0, u1, u2 = lens.up
    for record in objects():
        vec = record['at']
        alt, az = alt_az_of(mat_apply(scene.catalogue, vec))
        if alt <= 0:
            continue
        visibility = min(1.0, max(0.0, (eye_limit - record['mag']
                                        - extinction(alt) - 0.7) / 2.0))
        strength = scene.darkness * visibility * min(1.0, alt / 12.0)
        if strength <= 0:
            continue
        at = mat_apply(frame, vec)
        if at[2] <= 0:
            continue
        centre = lens.project(at)
        sx, sy = centre
        scale = 2.0 * f / (1.0 + at[2])
        major, minor = (math.radians(size / 120.0) * scale for size in record['size'])
        ux, uy = 1.0, 0.0
        if 'pa' in record:
            ra, dec, pa = (math.radians(record[k]) for k in ('ra', 'dec', 'pa'))
            north = (-math.sin(dec) * math.cos(ra), -math.sin(dec) * math.sin(ra),
                     math.cos(dec))
            east = (-math.sin(ra), math.cos(ra), 0.0)
            axis = tuple(n * math.cos(pa) + e * math.sin(pa) for n, e in zip(north, east))
            offset = tuple(v * math.cos(0.001) + a * math.sin(0.001)
                           for v, a in zip(vec, axis))
            tip = lens.project(mat_apply(frame, offset))
            # The ellipse is measured as the eye sees it, so its axis is
            # taken in cell widths both ways.
            ux, uy = tip[0] - sx, (tip[1] - sy) * aspect
            length = math.hypot(ux, uy)
            ux, uy = ux / length, uy / length
        else:
            major = minor = math.sqrt(major * minor)
        major, minor = max(1.2, major), max(0.8, minor)
        radius = max(major, minor)
        radius_y = radius / aspect
        if sx + radius < 0 or sx - radius >= fb.graph_w:
            continue
        if sy + radius_y < 0 or sy - radius_y >= fb.total_spy:
            continue
        cells = set()
        for y in range(max(0, int(sy - radius_y)), min(fb.total_spy, int(sy + radius_y) + 1)):
            for x in range(max(0, int(sx - radius)), min(fb.graph_w, int(sx + radius) + 1)):
                dx, dy = x + 0.5 - sx, (y + 0.5 - sy) * aspect
                r2 = ((dx * ux + dy * uy) / major) ** 2
                r2 += ((-dx * uy + dy * ux) / minor) ** 2
                if r2 > 1:
                    continue
                # Clip every part of an extended object at the horizon.
                camera = lens.unproject(x + 0.5, y + 0.5)
                if u0 * camera[0] + u1 * camera[1] + u2 * camera[2] <= 0:
                    continue
                # Open clusters are their real constituent stars, with a
                # name and hover footprint; do not turn them into nebulosity.
                if record['type'] != 'oc':
                    glow = 0.28 * math.exp(-3.5 * r2) + 0.22 * math.exp(-24 * r2)
                    fb.set_pixel(x, y, color, strength * glow)
                cells.add((x, y // 2))
        payload = (record, alt, az)
        hits.extend((x, row * 2, 'deep_sky', payload) for x, row in sorted(cells))
        if 0 <= sx < fb.graph_w and 0 <= sy < fb.total_spy:
            labels.append((record, int(sx), int(sy) // 2, strength))
    return labels, hits
