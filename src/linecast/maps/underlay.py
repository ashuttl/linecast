"""The baked planet drawn through a window's own camera, for the ground
a flat view in motion has not got yet.

A flight crosses in two seconds ground that would take longer than that
to fetch and build, and a zoom out leaves the last view for ground
nothing has drawn.  Both used to be painted from the last view alone,
with bare background round it.  The planet's texture (`globe_texture`)
covers all of it already, coarsely: a texel is a sixth of a degree,
which at the top of a long flight is about a dot and at the bottom of
one is half the screen.  So a moving frame is drawn from it first, and the
views in hand go on top.

It has a few milliseconds to do that in.  `globe_texture.sample` spends
twenty, because it inverts the projection for every dot; a window short
of the planet (`globe.local_tiles`) needs no such thing.  Across one
the orthographic projection is nearly a grid already, and what it has
of a curve is taken apart into two passes of whole rows:

- A *virtual row* is the texture along one parallel, resampled to the
  window's own columns.  The parallels taken are the ones the window's
  dot rows cross on the meridian under the eye.
- A row of the window crosses parallels as it runs out from that
  meridian, one every so many dots.  So it is spliced from the virtual
  rows under it, a slice for each it crosses (`_Warp`).

Both are out by no more than a dot anywhere, which is finer than what
is drawn through them.

Closer in than a texel to a dot the rows are interpolated, so the ground
comes out soft rather than in blocks: the water as a field whose halfway
line is the shore, and the colours blended.
"""

import math
from operator import itemgetter

from linecast.maps import globe as _globe
from linecast.maps import globe_texture as _texture
from linecast.terminal.braille import edge_dots

# How many rows of the window share one set of splices.  Where a row
# crosses from one parallel to the next moves slowly down the screen: at
# the widest window drawn here it is a dot in this many rows.
_BLOCK = 8

# How far, in columns of the grid being drawn, a parallel's map from
# columns to texels may be from the map it borrows from a neighbour.
_BORROW = 0.5

_SHARE = 16    # how finely a blend divides the step between two texels


class _Warp:
    """One window's grid laid over the texture: w columns by h rows."""

    __slots__ = ("w", "h", "r", "rx", "ox", "oy", "lat0", "lon0", "sin0",
                 "cos0", "uxs", "splices", "first", "count")

    def __init__(self, cam, w, h):
        self.w, self.h = w, h
        self.r = _globe._radius(cam.zoom, h)
        self.rx = self.r * cam.aspect
        self.ox, self.oy = cam.ox, cam.oy
        self.lat0, self.lon0 = cam.lat0, cam.lon0
        self.sin0 = math.sin(math.radians(cam.lat0))
        self.cos0 = math.cos(math.radians(cam.lat0))
        self.uxs = [(x + 0.5 - w / 2.0) / self.rx + cam.ox for x in range(w)]
        self._cut()

    def _cut(self):
        """`splices`, a list a block of rows: (rows down, from, to) for
        each run of columns that reads one virtual row; and which
        virtual rows, counted from the window's first, they reach."""
        w, h, r, sin0, cos0 = self.w, self.h, self.r, self.sin0, self.cos0
        sqrt = math.sqrt
        ux2 = [ux * ux for ux in self.uxs]
        self.splices = []
        first, last = h, 0
        for top in range(0, h, _BLOCK):
            y = min(top + _BLOCK / 2.0, h - 0.5) - 0.5
            uy = (h / 2.0 - y - 0.5) / r + self.oy
            uy2 = 1.0 - uy * uy
            down = []
            for u2 in ux2:
                # the parallel under this column, then the row of the
                # eye's own meridian that parallel crosses it at
                sin_p = uy * cos0 + sqrt(max(0.0, uy2 - u2)) * sin0
                cos_p = sqrt(max(0.0, 1.0 - sin_p * sin_p))
                down.append(round((uy - (sin_p * cos0 - cos_p * sin0)) * r))
            runs, start = [], 0
            for x in range(1, w):
                if down[x] != down[start]:
                    runs.append((down[start], start, x))
                    start = x
            runs.append((down[start], start, w))
            self.splices.append(runs)
            first = min(first, top + min(down))
            last = max(last, min(top + _BLOCK, h) - 1 + max(down))
        self.first, self.count = first, last - first + 1

    def lats(self):
        """The virtual rows' latitudes, in degrees, north to south."""
        out = []
        for k in range(self.first, self.first + self.count):
            uy = (self.h / 2.0 - k - 0.5) / self.r + self.oy
            lat = self.lat0 + math.degrees(math.asin(max(-1.0, min(1.0, uy))))
            out.append(max(-90.0, min(90.0, lat)))
        return out

    def columns(self, lat):
        """Each column's longitude along a parallel, east of -180°."""
        cos_p = max(1e-6, math.cos(math.radians(lat)))
        asin, base = math.asin, self.lon0 + 180.0
        turn = 180.0 / math.pi
        return [base + turn * asin(max(-1.0, min(1.0, ux / cos_p)))
                for ux in self.uxs]

    def borrow(self, lats, make):
        """`make(columns)` for each latitude, sharing one between
        parallels whose columns fall in the same place."""
        reach = max(abs(self.uxs[0]), abs(self.uxs[-1])) * self.rx
        out, held, scale = [], None, 0.0
        for lat in lats:
            here = max(1e-6, math.cos(math.radians(lat)))
            if held is None or reach * abs(scale / here - 1.0) > _BORROW:
                held, scale = make(self.columns(lat)), here
            out.append(held)
        return out

    def splice(self, rows, scale=1):
        """The window's rows, cut from the virtual ones.  `scale` is how
        many entries of a row a column takes."""
        out = []
        for i, runs in enumerate(self.splices):
            top = i * _BLOCK - self.first
            for y in range(top, min(top + _BLOCK, self.h - self.first)):
                if len(runs) == 1:
                    out.append(rows[y + runs[0][0]])
                else:
                    out.append(b"".join([rows[y + d][a * scale:b * scale]
                                         for d, a, b in runs]))
        return out


def _nearest(warp, planes, tw, th):
    """Each plane's virtual rows, a texel to a column."""
    kx, ky, last = tw / 360.0, th / 180.0, th - 1
    lats = warp.lats()
    gets = warp.borrow(lats, lambda lons: itemgetter(
        *[int(lon * kx) % tw for lon in lons]))
    at = [min(last, int((90.0 - lat) * ky)) for lat in lats]
    return [[bytes(get(rows[y])) for get, y in zip(gets, at)]
            for rows in planes]


def _smooth(warp, planes, tw, th):
    """Each plane's virtual rows, interpolated both ways.

    Across a row an entry at a time, but only for the few rows of
    texels the window covers; down the window, where the rows are many,
    a whole row at a time, as one wide int of sixteen-bit lanes.
    """
    kx, ky = tw / 360.0, th / 180.0
    lats = warp.lats()
    at = [(90.0 - lat) * ky - 0.5 for lat in lats]
    lo = [math.floor(v) for v in at]
    share = [int((v - y) * _SHARE) for v, y in zip(at, lo)]
    texels = range(lo[0], lo[-1] + 2)

    def taps(lons):
        xs = [lon * kx - 0.5 for lon in lons]
        left = [math.floor(x) for x in xs]
        return (itemgetter(*[x % tw for x in left]),
                itemgetter(*[(x + 1) % tw for x in left]),
                [int((x - f) * _SHARE) for x, f in zip(xs, left)])

    maps = warp.borrow([90.0 - (y + 0.5) / ky for y in texels], taps)
    zero, out = bytes(warp.w * 2), []
    for rows in planes:
        lanes = []
        for y, (west, east, ts) in zip(texels, maps):
            row = rows[max(0, min(th - 1, y))]
            lane = bytearray(zero)
            lane[1::2] = bytes([a + ((b - a) * t >> 4) for a, b, t in
                                zip(west(row), east(row), ts)])
            lanes.append(int.from_bytes(lane, "big"))
        virtual = []
        for y, t in zip(lo, share):
            y -= lo[0]
            # a value is under 256 and the shares add to sixteen, so a
            # lane never carries into the one beside it
            mix = (lanes[y] * (_SHARE - t) + lanes[y + 1] * t) << 4
            virtual.append(mix.to_bytes(warp.w * 2 + 1, "big")[1::2])
        out.append(virtual)
    return out


# The water of the texture's mask as a field to interpolate: each texel
# the weighted share of its neighbourhood that is wet, sixteenths of it
# scaled to a byte.  What is over half is water.
_WET = bytes(15 * v if v <= 16 else 0 for v in range(256))
_IS_WET = bytes(1 if v > 120 else 0 for v in range(256))
_IS_DRY = bytes(0 if v > 120 else 1 for v in range(256))


class _WetRows:
    """The mask's rows as that field, each made when it is first read."""

    def __init__(self, tex):
        self._rows = tex.mask.rows
        self._bits = {}
        self._made = {}

    def _bit(self, y):
        hit = self._bits.get(y)
        if hit is None:
            row = self._rows[y].translate(_texture._WATER_TABLE)
            # a texel past either end, so the field meets itself at 180°
            hit = self._bits[y] = int.from_bytes(row[-1:] + row + row[:1], "big")
        return hit

    def __getitem__(self, y):
        hit = self._made.get(y)
        if hit is None:
            last = len(self._rows) - 1
            col = (self._bit(max(0, y - 1)) + 2 * self._bit(y)
                   + self._bit(min(last, y + 1)))
            wide = col + (col << 7) * 4 + (col << 16)
            n = len(self._rows[y])
            hit = self._made[y] = wide.to_bytes(n + 4, "big")[2:2 + n].translate(_WET)
        return hit


_wet_rows = [None, None]      # the texture last asked about, and its field


def _wet(tex):
    if _wet_rows[0] is not tex:
        _wet_rows[:] = [tex, _WetRows(tex)]
    return _wet_rows[1]


def draw(tex, cam, flat=None):
    """(fills, coast) of the planet through `cam`: sub-pixel colours and
    braille dots, as a flat view has them.

    `flat` is the street register's two inks, (water, ground), to paint
    in place of the texture's own colours.
    """
    gw, hc = cam.gw, cam.hc
    dots = _Warp(cam, gw * 2, hc * 4)
    if cam.zoom / (hc * 4.0) < 180.0 / tex.mask_h:
        field = dots.splice(_smooth(dots, [_wet(tex)], tex.mask_w,
                                    tex.mask_h)[0])
        wet = [row.translate(_IS_WET) for row in field]
        dry = [row.translate(_IS_DRY) for row in field]
    else:
        mask = dots.splice(_nearest(dots, [tex.mask.rows], tex.mask_w,
                                    tex.mask_h)[0])
        wet = [row.translate(_texture._WATER_TABLE) for row in mask]
        dry = [row.translate(_texture._LAND_TABLE) for row in mask]
    coast = edge_dots(dry, wet, gw, hc)
    if flat is not None:
        water, ground = flat
        # a sub-pixel is two dots by two, and takes the first
        return [[water if v else ground for v in row[::2]]
                for row in wet[::2]], coast
    level = tex.levels[_texture.level_for(tex, cam.zoom, hc)]
    subs = _Warp(cam, gw, hc * 2)
    pick = _smooth if cam.zoom / (hc * 2.0) < 180.0 / level.h else _nearest
    r, g, b = [subs.splice(rows) for rows in pick(
        subs, [level.r.rows, level.g.rows, level.b.rows], level.w, level.h)]
    return [list(zip(*rgb)) for rgb in zip(r, g, b)], coast
