"""Hybrid compositor for the radar view.

The sea, land and radar echo all resolve to per-sub-pixel colours (two per
cell, rendered as half-blocks); glyphs are stamped on top with the cell's
blended colour as their background, so text and braille read as transparent
overlays on the weather rather than punching dark holes in it.

Per terminal cell, the layers resolve in priority order:

  1. city marker / label   → text glyph over the cell's blended colour
  2. warning outline (braille stroke over the cell's blended colour)
  3. coast / border braille → stroke over the cell's blended colour
  4. radar echo blended over the temperature tint, sea fill, or land, at
     half-block resolution

A glyph cell collapses its two sub-pixels into one background colour, so full
half-block resolution is lost only where a glyph actually sits.  Every glyph —
label, warning outline, coastline — keeps the blended echo colour as its
background so it reads as a transparent overlay on the weather; the warning
stroke is contrast-corrected per cell so it stays legible over the brightest
cores.
"""

from linecast.terminal import theme as _theme
from linecast.terminal.color import (
    BG_PRIMARY, RESET, bg, color_mode, escape_tables, fg, lerp,
)
from linecast.terminal.framebuffer import HALF_BLOCK
from linecast.terminal.scenes import Memo
from linecast.radar.basemap import COAST, SEA_FILL
from linecast.terminal.theme import ensure_contrast


def _bbox_key(bbox):
    return tuple(round(v, 3) for v in bbox)


def build_radar_buffer(rgba, pw, ph, graph_w, height_cells):
    """A decoded radar frame as a sub-pixel buffer.

    Returns (buffer, echo_fraction). buffer[spy][x] is an (r,g,b) tuple where
    the echo is opaque, (r,g,b,a) where it is translucent, else None. 1:1
    map: PNG pixel (x,y) → sub-pixel (x,y).  A translucent echo keeps its
    alpha because what it fades into is not known until compose(): the
    temperature tint where that layer is on, else the sea fill or the land.
    """
    spy_h = height_cells * 2
    buf = [[None] * graph_w for _ in range(spy_h)]
    opaque = 0
    for y in range(min(ph, spy_h)):
        row = buf[y]
        base = y * pw
        for x in range(min(pw, graph_w)):
            i = (base + x) * 4
            a = rgba[i + 3]
            if a == 0:
                continue
            opaque += 1
            if a >= 250:
                row[x] = (rgba[i], rgba[i + 1], rgba[i + 2])
            else:
                row[x] = (rgba[i], rgba[i + 1], rgba[i + 2], a)
    total = max(1, min(ph, spy_h) * min(pw, graph_w))
    return buf, 100 * opaque / total


def echo_over(echo, beneath):
    """A translucent echo, (r,g,b,a), over the colour beneath it."""
    return lerp(beneath, echo[:3], echo[3] / 255)


# The rim's glow as sub-pixel colours, for the space grid it was made
# from: the disk keeps its place in the window through a whole pan
# (`window.space`), and every frame of it asks for the same tint.
_rim_tints = Memo(keep=2)


def _rim_tint(space):
    """Per sub-pixel of `space`, the colour drawn there off the planet,
    or None on it."""
    key = (id(space), BG_PRIMARY, _theme.generation)
    hit = _rim_tints.get(key)
    if hit is None or hit[0] is not space:
        from linecast.maps.globe import rim_tint
        hit = (space, [[None if not a else rim_tint(BG_PRIMARY, a)
                        for a in row] for row in space])
        _rim_tints.put(key, hit)
    return hit[1]


def compose(basemap, radar, overlays, graph_w, height_cells, warnings=None,
            under=None, space=None):
    """Composite geography + radar + overlays into a list of ANSI line strings.

    `under` is an optional sub-pixel RGB buffer (same shape as `radar`)
    painted *beneath* everything as a background tint — the temperature
    layer. It replaces the plain land background and the sea fill wherever
    it has a colour (a drag preview backfills with None), and a translucent
    echo fades into it; geography braille, warning strokes, and radar echoes
    all stay readable on top.

    `space` is the window's sub-pixels off the planet (`window.space`).
    Nothing is drawn there but the rim's glow: every layer yields to
    it, and a glyph in a cell that is all space is left out.

    A cell sets the background and the foreground it needs and no
    more: a colour already in effect is not asked for again, and a
    cell whose two halves are one colour is a space on it.  That is
    the maps composers' rule (`maps.paint.compose_terrain`), and what
    it leaves out is most of a frame, since the sea and the land are
    each one colour for cells on end.
    """
    sea = getattr(basemap, "sea", None)
    fgs, bgs = escape_tables()
    tracked = color_mode() in ("truecolor", "256")
    half = HALF_BLOCK
    sea_fill, land = SEA_FILL, BG_PRIMARY
    tint = _rim_tint(space) if space is not None else None
    ov_rows = {}
    for (cx, cy), value in overlays.items():
        row = ov_rows.get(cy)
        if row is None:
            row = ov_rows[cy] = {}
        row[cx] = value
    lines = []
    cur_fg = cur_bg = None
    for cy in range(height_cells):
        top_row = radar[cy * 2]
        bot_row = radar[cy * 2 + 1]
        sea_top = sea[cy * 2] if sea is not None else None
        sea_bot = sea[cy * 2 + 1] if sea is not None else None
        u_top = under[cy * 2] if under is not None else None
        u_bot = under[cy * 2 + 1] if under is not None else None
        t_top = tint[cy * 2] if tint is not None else None
        t_bot = tint[cy * 2 + 1] if tint is not None else None
        ov_row = ov_rows.get(cy)
        w_dots = warnings.dots[cy] if warnings is not None else None
        b_dots, b_color = basemap.dots[cy], basemap.color[cy]
        parts = []
        append = parts.append
        for cx in range(graph_w):
            if not tracked:
                cur_fg = cur_bg = None
            # resolve the cell's two sub-pixels: the rim's glow off the
            # planet; on it the temperature tint, else the sea fill /
            # land background, with any echo over it
            off_top = t_top[cx] if t_top is not None else None
            if off_top is not None:
                top = off_top
            else:
                if u_top is not None and u_top[cx] is not None:
                    top = u_top[cx]
                else:
                    top = sea_fill if sea_top is not None and sea_top[cx] else land
                echo = top_row[cx]
                if echo is not None:
                    top = echo if len(echo) == 3 else echo_over(echo, top)
            off_bot = t_bot[cx] if t_bot is not None else None
            if off_bot is not None:
                bot = off_bot
            else:
                if u_bot is not None and u_bot[cx] is not None:
                    bot = u_bot[cx]
                else:
                    bot = sea_fill if sea_bot is not None and sea_bot[cx] else land
                echo = bot_row[cx]
                if echo is not None:
                    bot = echo if len(echo) == 3 else echo_over(echo, bot)
            ov = ov_row.get(cx) if ov_row is not None else None
            if ov is not None and off_top is not None and off_bot is not None:
                ov = None   # a glyph out in space
            if ov is not None:
                ch, color = ov[0], ov[1]
                if ch == "":
                    # trailing column of a preceding double-width glyph: the
                    # glyph already covers it, so emit nothing to stay aligned
                    continue
                cell = lerp(top, bot, 0.5)
                if not (len(ov) > 2 and ov[2]):
                    # a label can land on any echo colour; nudge its fg toward
                    # the nearer pole until it clears the blended background.
                    # (A fixed-colour glyph, a wind arrow, is left alone: its
                    # contrast level IS the encoding.)
                    color = ensure_contrast(color, cell, 3.0)
            elif w_dots is not None and w_dots[cx]:
                # transparent overlay: keep the blended echo colour as the
                # background and contrast-correct the stroke so the outline
                # stays readable over the brightest cores
                cell = lerp(top, bot, 0.5)
                color = ensure_contrast(warnings.color[cy][cx], cell, 3.0)
                ch = chr(0x2800 + w_dots[cx])
            elif b_dots[cx]:
                cell = lerp(top, bot, 0.5)
                color = b_color[cx] or COAST
                ch = chr(0x2800 + b_dots[cx])
            else:
                # the half-block cell: the top colour behind, the bottom
                # as the ▄, or a space when the two are the same
                code = bgs[top]
                if code != cur_bg:
                    append(code)
                    cur_bg = code
                if top == bot:
                    append(" ")
                else:
                    code = fgs[bot]
                    if code != cur_fg:
                        append(code)
                        cur_fg = code
                    append(half)
                continue
            code = bg(*cell)
            if code != cur_bg:
                append(code)
                cur_bg = code
            code = fg(*color)
            if code != cur_fg:
                append(code)
                cur_fg = code
            append(ch)
        append(RESET)
        cur_fg = cur_bg = None
        lines.append("".join(parts))
    return lines

_theme.track_imports(globals(), "linecast.radar.basemap")
_theme.track_imports(globals(), "linecast.terminal.color")
