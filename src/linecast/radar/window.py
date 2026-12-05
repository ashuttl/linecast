"""The radar window as a piece of the sphere.

A radar view is named by its bbox, as it always has been: the caches
key on it and the sources are asked in it.  What is drawn inside it is
the maps camera's picture, an orthographic view about the centre, so a
wide window at a high latitude is a patch of a globe rather than a
grid of longitude and latitude stretched to one parallel's scale.

`camera(bbox, gw, hc)` is the camera a bbox stands for, or None where
the flat grid is the same picture (or LINECAST_RADAR_FLAT asks for
it).  Everything that places a point or samples a field asks here.
"""

import math
import os

from linecast._geo import wrap_lon
from linecast.terminal.scenes import Memo

_cameras = Memo(keep=4)
_grids = Memo(keep=6)
_spaces = Memo(keep=3)
_space_masks = Memo(keep=3)


def camera(bbox, gw, hc):
    """The camera for a view's bbox, or None for the flat grid."""
    if os.environ.get("LINECAST_RADAR_FLAT"):
        return None
    key = (tuple(round(v, 6) for v in bbox), gw, hc)
    hit = _cameras.get(key)
    if hit is None:
        from linecast.maps.globe import Camera
        cam = Camera.for_bbox(bbox, gw, hc)
        hit = (None if cam.affine else cam,)
        _cameras.put(key, hit)
    return hit[0]


def grid(cam, w, h):
    """Per sample of a w×h grid over the window, (lat, lon) or None in
    space, with the longitude unwrapped about the centre so a field or
    a canvas laid over `cam.bounds` can be read with it directly.
    Shared: read it, don't write it."""
    key = (cam.lat, cam.lon, cam.zoom, cam.gw, cam.hc, w, h)
    hit = _grids.get(key)
    if hit is None:
        lls, _zs, _rhos = cam.geometry(w, h)
        lon0 = cam.lon0
        hit = [[None if at is None
                else (at[0], lon0 + wrap_lon(at[1] - lon0)) for at in row]
               for row in lls]
        _grids.put(key, hit)
    return hit


def ground(cam, col, row):
    """(lat, lon) under a cell's middle, longitude unwrapped about the
    centre, or None in space."""
    at = cam.ground(col, row)
    if at is None:
        return None
    return at[0], cam.lon0 + wrap_lon(at[1] - cam.lon0)


def north(cam, lon, lat):
    """Degrees clockwise from the screen's up that north points at a
    place: zero on the centre meridian, and growing away from it."""
    x0, y0 = cam.project(lon, lat, cam.gw, cam.hc * 2)
    x1, y1 = cam.project(lon, min(89.9, lat + 0.05), cam.gw, cam.hc * 2)
    if lat + 0.05 > 89.9:
        return 0.0
    return math.degrees(math.atan2(x1 - x0, -(y1 - y0) * cam.aspect))


def space(cam):
    """Per sub-pixel, how far off the disk it is: 0 on the planet, and
    in space the rim's glow, 1 at the limb fading to nothing a breath
    out (so anything truthy is space).  None for a window that is all
    planet.  The disk's place in the window is the zoom's and the
    window's shape, not the centre's, so one answer serves a whole
    pan.  Shared: read it, don't write it."""
    from linecast.maps import globe
    w, h = cam.gw, cam.hc * 2
    if globe.cap_sine(cam.zoom, cam.gw, cam.hc) <= 1.0:
        return None
    key = (cam.zoom, w, h, cam.aspect)
    hit = _spaces.get(key)
    if hit is None:
        _lls, _zs, rhos = cam.geometry(w, h)
        glow = globe.atmosphere(rhos, cam.zoom, h)
        hit = [[0.0 if rho <= 1.0 else max(a, 1e-6)
                for rho, a in zip(rho_row, a_row)]
               for rho_row, a_row in zip(rhos, glow)]
        _spaces.put(key, hit)
    return hit


def space_masks(cam):
    """`space` as two flat masks for clearing a built grid, or None
    for a window that is all planet: a byte a sub-pixel, 0xff in
    space, and a byte a cell, 0xff where both its sub-pixels are."""
    off = space(cam)
    if off is None:
        return None
    key = (cam.zoom, cam.gw, cam.hc, cam.aspect)
    hit = _space_masks.get(key)
    if hit is None:
        rows = [bytes(0xff if a else 0 for a in row) for row in off]
        cells = [bytes(a & b for a, b in zip(top, bot))
                 for top, bot in zip(rows[0::2], rows[1::2])]
        hit = (b"".join(rows), b"".join(cells))
        _space_masks.put(key, hit)
    return hit
