"""Street-mode labels — the scarcest resource on the page.

A short ladder of inks, two cases, and a budget of about sixteen labels
for the whole view.  Everything here follows from that scarcity:
candidates are
ranked, walked in strict priority order, and a label that cannot be
placed cleanly is **dropped** — never nudged, never shrunk, never
abbreviated.  Only road labels and shields may move at all, and only by
sliding along their own line to a different horizontal run.

The other governing rule is determinism under pan.  Sort keys carry no
screen coordinate (park names are the one exception, and screen-bbox
area is stable under translation), features from several tiles are
ordered by tile key before sorting, and the occupancy grid is filled
strictly in priority order.  A label that survives at one pan position
survives at the next unless its cells genuinely collide — no flicker, no
shuffling.

Two measurements shaped what is here, both worth knowing before anyone
"fixes" it back:

*Roads.* A cell is two dots wide and four tall, so a road a few degrees
off horizontal changes row every seven columns or so; over downtown
Portland the longest stretch of road holding a single row is 7 cells
where the names want 15.  Requiring a label to sit along a flat run
therefore labelled almost nothing.  Writing the name across the road
instead — horizontally, centred on a cell the road passes through —
labels 29 of 33 named roads in the same view, and reads the way a
paper map does.  Following the line character by character was tried
and rejected: on a cell grid it renders as falling confetti.

*Water.* OpenMapTiles' `water_name` generalisation is inverted for
small features.  Every gut, narrows and thorofare on the Maine coast is
in the tile from z8, while Casco Bay and Sebago Lake do not appear
until z10 — so a three-county view labelled itself "Jaquish Gut" and
"The Gut" while the Gulf of Maine, whose own anchor point sits seventy
cells off the right edge, went unnamed.  Hence the class gates, the
Natural Earth switch below band 3 (that list is area-ranked and
generalised for exactly this scale), and labelling the water you can
see rather than the point the data hands you.
"""

import heapq
import math

from linecast.maps import globe as _globe
from linecast.maps import places, style
from linecast.radar.basemap import marine_region
from linecast.terminal import bidi as _bidi
from linecast.terminal.braille import line_dots
from linecast.terminal.textwidth import cells as text_cells, visible_len
from linecast.maps.vtiles import iter_layer
from linecast._geo import angle_delta
from linecast._i18n import base_language, setting

# The tile place classes that are a settlement rather than an area: the
# ones the gazetteer also knows about, and so the ones that change
# hands at `style.GAZETTEER_BAND`.
SETTLEMENT_CLASSES = ("city", "town", "village", "hamlet")


# ---------------------------------------------------------------------------
# Occupancy
# ---------------------------------------------------------------------------
class Occupancy:
    """Per-cell claim map with one blank cell of horizontal padding.

    The padding *is* the halo: a label already flattens its cells'
    braille, and one free cell either side stops it colliding with the
    next mark.  Vertical padding was considered and rejected — at 22
    rows it would starve the view, and adjacent-row labels at different
    columns read fine.
    """

    def __init__(self, gw, hc):
        self.g = [bytearray(gw) for _ in range(hc)]

    def free(self, row, col, n):
        if row < 0 or row >= len(self.g):
            return False
        width = len(self.g[0])
        lo, hi = col - 1, col + n
        if lo < -1 or col + n > width:
            return False
        return not any(self.g[row][max(0, lo):min(width, hi + 1)])

    def claim(self, row, col, n):
        r = self.g[row]
        for c in range(max(0, col - 1), min(len(r), col + n + 1)):
            r[c] = 1


# ---------------------------------------------------------------------------
# Geometry helpers
# ---------------------------------------------------------------------------
def cell_path(pts, graph_w, height_cells):
    """Dot-space polyline -> the in-view cell coords it crosses.

    Cells between two vertices are walked rather than skipped, because a
    run of cells that is not contiguous cannot carry text.  Vertices are
    first clamped to a one-cell margin around the view: a road with a
    vertex several tiles away would otherwise cost a hundred thousand
    steps to reach a screen that is eighty cells wide.  Cells outside
    the view are then dropped, and the gap breaks the run — a label can
    only sit where the road is actually visible.
    """
    cells = []
    prev = last = None
    for x, y in pts:
        c = (min(graph_w, max(-1, int(x) // 2)),
             min(height_cells, max(-1, int(y) // 4)))
        steps = [c] if prev is None else line_dots(prev[0], prev[1],
                                                   c[0], c[1])
        for step in steps:
            if step == last:
                continue
            last = step
            if 0 <= step[0] < graph_w and 0 <= step[1] < height_cells:
                cells.append(step)
        prev = c
    return cells


def water_regions(water):
    """Connected components of the on-screen water: (area, anchor) each.

    A water body's own label point is often nowhere near the part of it
    you can see — the Gulf of Maine's anchor sits seventy cells off the
    right edge of a view it fills a third of.  So the label goes on the
    water instead: each component gets the one of its own cells closest
    to its centre of mass, which is inside the shape even when the
    shape is a crescent.

    Returns (index grid, [(area, (col, row)), ...]) with the index grid
    holding -1 where there is no water.
    """
    hc = len(water)
    gw = len(water[0]) if hc else 0
    index = [[-1] * gw for _ in range(hc)]
    regions = []
    for row in range(hc):
        for col in range(gw):
            if not water[row][col] or index[row][col] >= 0:
                continue
            idx = len(regions)
            cells, stack = [], [(col, row)]
            index[row][col] = idx
            while stack:
                c, r = stack.pop()
                cells.append((c, r))
                for nc, nr in ((c - 1, r), (c + 1, r), (c, r - 1),
                               (c, r + 1)):
                    if (0 <= nc < gw and 0 <= nr < hc
                            and water[nr][nc] and index[nr][nc] < 0):
                        index[nr][nc] = idx
                        stack.append((nc, nr))
            mid_c = sum(c for c, _r in cells) / len(cells)
            mid_r = sum(r for _c, r in cells) / len(cells)
            anchor = min(cells, key=lambda p: ((p[0] - mid_c) ** 2
                                               + (p[1] - mid_r) ** 2 * 4))
            span = max(c for c, _r in cells) - min(c for c, _r in cells) + 1
            regions.append((len(cells), anchor, span))
    return index, regions


# A row of cells is worth two columns: a character cell is about twice
# as tall as it is wide, and both the width transform and the flood
# below measure distance over water as a reader's eye would.
_ROW_COST, _COL_COST = 2, 1


def water_half_width(index, graph_w, height_cells):
    """Distance from each water cell to the nearest land, in columns.

    How wide the water is where you are standing, near enough: the
    chamfer runs in two sweeps rather than four, which understates a
    diagonal slightly and costs nothing that matters here.

    Beyond the view the water is assumed to continue, as it is for the
    centreline erosion: a bay that runs off the right edge is not a bay
    that ends there, and pretending otherwise would shrink its name's
    reach as the reader pans towards it.
    """
    far = graph_w + height_cells * _ROW_COST
    depth = [[far if index[r][c] >= 0 else 0 for c in range(graph_w)]
             for r in range(height_cells)]
    rows = list(range(height_cells))
    cols = list(range(graph_w))
    for pas in (0, 1):
        for r in (rows if pas == 0 else rows[::-1]):
            line = depth[r]
            for c in (cols if pas == 0 else cols[::-1]):
                if not line[c]:
                    continue
                best = line[c]
                if c > 0:
                    best = min(best, line[c - 1] + _COL_COST)
                if c + 1 < graph_w:
                    best = min(best, line[c + 1] + _COL_COST)
                if r > 0:
                    best = min(best, depth[r - 1][c] + _ROW_COST)
                if r + 1 < height_cells:
                    best = min(best, depth[r + 1][c] + _ROW_COST)
                line[c] = best
    return depth


def water_claims(index, regions, seeds, graph_w, height_cells):
    """{cell: name} — which named water each water cell belongs to.

    A tile's `water_name` is a bare point.  It carries no extent, and on
    a coast it carries no identity either: measured over Casco Bay, Back
    Cove, Lamson Cove, Hussey Sound and eleven more all land inside the
    one `ocean` polygon, so there is nothing in the data to ask how far
    any of them reaches.  Naming the whole connected component after one
    of them is what an alphabetical tie-break was doing — Back Cove
    beats Diamond Cove by a letter and inherits the Atlantic.

    So a name claims the water *nearest to it*, walked over the water
    rather than measured across the land between: the flood out of Back
    Cove has to go under Tukey's Bridge to reach the harbour, which is
    exactly the distance a reader tracing it with a finger would feel.
    Where two names meet, the boundary lands in the narrows between
    them, which is where anyone would draw it.

    And a name reaches only so far — `style.WATER_CLAIM_REACH` times the
    half-width of the water it stands in — because a point on the shore
    of Lake Michigan naming a boat anchorage should not thereby name the
    lake.  Past every claim the water is left to the caller, which has a
    better answer than a wrong name.

    The exception is the sole name on a body, reaching the middle of it.
    The anchor `water_regions` found is the cell most central to the
    shape, so a name whose claim covers it is not naming a gut off the
    side of something bigger — and with nothing else on the water there
    is nothing it could be taking.  That is Sebago Lake, whose point
    sits mid-lake and whose reach would otherwise stop two thirds of the
    way to either end.

    Both halves of that are load-bearing.  Without the anchor test, the
    Playpen — an anchorage on the Chicago shore, and the only name the
    tile offers there — inherits Lake Michigan.  Without the sole-name
    test, the largest cove on a bay full of them takes every stretch the
    others could not reach, which is the bug this whole function exists
    to fix, arriving by the back door.
    """
    if not seeds:
        return {}
    depth = water_half_width(index, graph_w, height_cells)
    claims, queue = {}, []
    for cell, name, rank in seeds:
        col, row = cell
        reach = style.WATER_CLAIM_REACH * depth[row][col]
        heapq.heappush(queue, (0, rank, name, cell, reach))
    while queue:
        dist, rank, name, (col, row), reach = heapq.heappop(queue)
        if (col, row) in claims or dist > reach:
            continue
        claims[(col, row)] = name
        for c, r, step in ((col - 1, row, _COL_COST), (col + 1, row, _COL_COST),
                           (col, row - 1, _ROW_COST), (col, row + 1, _ROW_COST)):
            if (0 <= c < graph_w and 0 <= r < height_cells
                    and index[r][c] >= 0 and (c, r) not in claims):
                heapq.heappush(queue, (dist + step, rank, name, (c, r), reach))
    sole = {}          # region -> its one claimant, or None if it has several
    for (col, row), name in claims.items():
        region = index[row][col]
        if region not in sole:
            sole[region] = name
        elif sole[region] != name:
            sole[region] = None
    holds = {}
    for region, (_area, anchor, _span) in enumerate(regions):
        name = claims.get(anchor)
        if name and sole.get(region) == name:
            holds[region] = name
    if holds:
        for row, line in enumerate(index):
            for col, region in enumerate(line):
                if region >= 0 and (col, row) not in claims \
                        and region in holds:
                    claims[(col, row)] = holds[region]
    return claims


def marine_backdrop(regions, bbox, graph_w, height_cells, camera=None,
                    lang="en"):
    """{region: vendored marine name} for the largest bodies on screen,
    in `lang` where the list has the name in it.

    The sea a view opens into, asked once per body at the cell
    `water_regions` found most central to it.

    Below band 3 this list names the water outright — it is area-ranked
    and generalised for that scale, and a three-county view wants to be
    told it is looking at the Gulf of Maine.  Deeper than that it stands
    *behind* the tile's own names instead: the harbour Back Cove drains
    into says "Gulf of Maine" without any cove having to claim it, and
    the shoreline round it says so too, which is the rule a named lake
    already follows — the edge of a body is that body.

    It names nothing inland.  The list is marine, so a pond it has never
    heard of stays what it was, an unnamed body of water on its own.
    """
    minlon, minlat, maxlon, maxlat = bbox
    biggest = sorted(range(len(regions)), key=lambda i: regions[i],
                     reverse=True)[:style.MARINE_BACKDROP_REGIONS]
    out = {}
    for region in biggest:
        _area, (col, row), _span = regions[region]
        if camera is not None:
            at = camera.ground(col, row)
            if at is None:
                continue
            lat, lon = at
        else:
            lon = minlon + (col + 0.5) / graph_w * (maxlon - minlon)
            lat = maxlat - (row + 0.5) / height_cells * (maxlat - minlat)
        name = marine_region(lat, lon, lang)
        if name:
            out[region] = name
    return out


# How far outside the view a water label point may sit and still be
# dragged in, as a fraction of the view.  A quarter, measured over
# Portland and Casco Bay: it keeps a bay whose anchor sits just past the
# edge of the water filling the screen, and drops Lamson Cove, which is
# seventy-two cells east of a hundred-and-sixteen-cell view and was
# being written across Back Cove.
_DRAG_MARGIN = 4

# And how far a point may then reach *across* the view to find water.
# Two cells: enough that a name point landing a cell off its own lake
# still finds it (Graham Lake's is one cell out), and short enough that
# the reach can never become a search.  Unbounded it scanned the whole
# row, which is how the Portland sewage plant's "Aeration Tanks" — five
# cells inland — ended up naming the cove.
_DRAG_REACH = 2


def _attach(cell, index, regions, graph_w, height_cells, drag=True):
    """(region area, where to put the label, span, region) for a water
    label point.

    A point inside the view names the water under it; a point just
    outside is dragged to the edge it left through, which is how a bay
    whose anchor is out at sea still names the bay you are looking at.
    Returns None when the point does not reach water at all.

    `drag` is that second half, and the caller turns it off for the
    small classes.  A tile hands over one point per body, at its middle,
    so what an off-screen point means depends entirely on how big the
    body can be: an ocean's middle is routinely off the edge of any view
    of its shore, while a *lake* whose middle is off screen is simply a
    lake that is off screen.  Bar Harbor was naming a pond at its west
    edge "Seal Cove Pond", which is twenty-one cells further west on the
    other side of Mount Desert Island.

    The two bounds above are what keep that from becoming "the nearest
    water anywhere".  Unbounded on either axis, the clamp pulls any
    anchor on the planet onto whatever water shares its row — a
    Portland harbour view labelled itself "Sebago Lake", twenty-five
    kilometres inland, and a Back Cove view labelled itself "Lamson
    Cove", which is out past Munjoy Hill in Casco Bay.  Connectivity
    makes that worse rather than better: Back Cove runs into the bay
    under Tukey's Bridge, so the two are one region and a name landing
    anywhere on it is dragged to the whole blob's centre of mass.
    """
    if cell is None:
        return None
    if not drag and not _in_view(cell, graph_w, height_cells):
        return None
    if not (-graph_w // _DRAG_MARGIN <= cell[0]
            < graph_w + graph_w // _DRAG_MARGIN
            and -height_cells // _DRAG_MARGIN <= cell[1]
            < height_cells + height_cells // _DRAG_MARGIN):
        return None
    col = max(0, min(graph_w - 1, cell[0]))
    row = max(0, min(height_cells - 1, cell[1]))
    idx = index[row][col]
    if idx < 0:                       # water within reach along the row
        for d in range(1, _DRAG_REACH + 1):
            for c in (col - d, col + d):
                if 0 <= c < graph_w and index[row][c] >= 0:
                    idx = index[row][c]
                    break
            if idx >= 0:
                break
        if idx < 0:
            return None
    area, anchor, span = regions[idx]
    inside = (cell == (col, row)) and index[row][col] == idx
    return area, (cell if inside else anchor), span, idx


def _land_run(water, cell):
    """Cells of unbroken land across `cell`'s row, through `cell`.

    An island's label point is the only geometry the tile gives it — the
    place layer carries islands as bare points, never polygons — so the
    shape has to be read back off the water mask.  This is the park
    rule's `span` by another route, and it is what stops "Great
    Chebeague Island" being written across four miles of open water at a
    band where the island itself is three cells across.

    A point that lands on water scores 0 and the name is dropped: an
    island too small to hold a whole cell of land is too small to hold
    its own name.

    This is the one label measurement taken off the screen rather than
    off the feature, so it is the one that can change under a pan: an
    island half out of the frame measures short.  It is not a hole in
    the determinism rule so much as the same answer twice — a name
    centred on a half-visible island runs off the edge, and occupancy
    would have dropped it anyway.
    """
    col, row = cell
    if not (0 <= row < len(water) and 0 <= col < len(water[row])):
        return 0
    if water[row][col]:
        return 0
    lo = hi = col
    while lo > 0 and not water[row][lo - 1]:
        lo -= 1
    while hi < len(water[row]) - 1 and not water[row][hi + 1]:
        hi += 1
    return hi - lo + 1


def _centroid(parts):
    """Mean of a feature's dot-space vertices, as a cell coordinate."""
    xs = [p[0] for part in parts for p in part]
    ys = [p[1] for part in parts for p in part]
    if not xs:
        return None
    return (int(sum(xs) / len(xs)) // 2, int(sum(ys) / len(ys)) // 4)


def _screen_box(parts):
    """(area, width) of a feature's bounding box, in cells.

    Both are stable under a pure pan, which is what lets a park name
    keep its place in the sort as the view slides.
    """
    xs = [p[0] for part in parts for p in part]
    ys = [p[1] for part in parts for p in part]
    if not xs:
        return 0.0, 0
    width = (max(xs) - min(xs)) / 2.0
    height = (max(ys) - min(ys)) / 4.0
    return width * height, int(width)


# The tiles tag a Chinese name by script where the mappers have given
# both; a traditional-script reader takes the plain Chinese name next.
_NAME_KEYS = {"zh-Hant": ("name:zh-Hant", "name:zh"),
              "zh-HK": ("name:zh-HK", "name:zh-Hant", "name:zh")}


def _script_of(text):
    """The first word of the Unicode name of the first letter of
    `text`, which names its script: ARABIC, CYRILLIC, GREEK."""
    import unicodedata
    for ch in text:
        if ch.isalpha():
            return unicodedata.name(ch, "").split(" ")[0]
    return ""


def _name(props, lang):
    """The localised name, or "" — placenames are never machine
    translated, so this only ever picks a name the data already has.
    With no name in the reader's language, a local name in the reader's
    own script comes before the Latin transliteration: خیابان فردوسی,
    not Ferdosi Street, for a Persian reader in Tehran."""
    own = _NAME_KEYS.get(lang, (f"name:{lang}", f"name:{base_language(lang)}"))
    for key in own:
        value = props.get(key)
        if value:
            return str(value)
    local = props.get("name")
    script = setting(lang, "script")
    scripts = (script,) if isinstance(script, str) else script or ()
    if local and _script_of(str(local)) in scripts:
        return str(local)
    for key in ("name:latin", "name"):
        value = props.get(key)
        if value:
            return str(value)
    return ""


def _rank(props, default=99):
    try:
        return int(props.get("rank"))
    except (TypeError, ValueError):
        return default


# ---------------------------------------------------------------------------
# Candidate collection
# ---------------------------------------------------------------------------
def _features(view, bbox, graph_w, height_cells, layer_name, dedupe=True,
              camera=None):
    """(props, projected parts) per feature, in tile-then-file order.

    Duplicates across a tile seam keep the first occurrence, which is
    what makes placement independent of which tile happened to arrive
    first.

    `camera` projects onto the sphere instead of onto the bbox's box,
    for a window the box rasteriser is no longer the picture of: a name
    is placed on the rasterised grid, so it has to be placed by
    whatever drew that grid.
    """
    dw, dh = graph_w * 2, height_cells * 4
    seen = set()
    out = []
    for _name, feat, project in iter_layer(view, layer_name, bbox, dw, dh,
                                           None, camera):
        props = feat["tags"]
        key = (layer_name, props.get("name"), props.get("ref"),
               props.get("class"))
        if dedupe and key[1] is not None and key in seen:
            continue
        seen.add(key)
        out.append((props, [[project(x, y) for x, y in part]
                            for part in feat["geometry"]]))
    return out


def _in_view(cell, graph_w, height_cells):
    return (cell is not None and 0 <= cell[0] < graph_w
            and 0 <= cell[1] < height_cells)


def place_candidates(view, bbox, graph_w, height_cells, band, lang,
                     camera=None):
    """Admin names, and settlements from `style.GAZETTEER_BAND` up.

    Below that band the settlements are not here at all: they come from
    the bundled gazetteer through `maps.places`, which is the one list
    both registers name a city from out there and the only one that
    survives past the tiles (`label_overlays` places them first).  What
    this collects below the band is the admin names — the countries and
    the states — which are area labels rather than settlements and have
    no gazetteer to come from.

    From the band up the tile's own `place` layer carries more
    settlements than the gazetteer does, and it carries them alone.
    Each candidate takes its LABEL_STYLES kind — a major city the caps
    register, everything else its class — and its capital flag, which
    trades the settlement dot for a star.
    """
    out = []
    settlements = band >= style.GAZETTEER_BAND
    for props, parts in _features(view, bbox, graph_w, height_cells,
                                  "place", camera=camera):
        cls = props.get("class")
        rank = style.CLASS_RANK.get(cls)
        if rank is None:                  # an unlisted class is dropped
            continue
        if cls in SETTLEMENT_CLASSES and not settlements:
            continue
        lo, hi = style.CLASS_BANDS.get(cls, (0, 99))
        if not lo <= band <= hi:
            continue
        name = _name(props, lang)
        cell = _centroid(parts)
        if name and _in_view(cell, graph_w, height_cells):
            star = (cls in SETTLEMENT_CLASSES and style.is_capital(props))
            out.append(((rank, _rank(props), name),
                        style.place_kind(cls, _rank(props)), name, cell,
                        star))
    out.sort(key=lambda c: c[0])
    seen, unique = set(), []
    for cand in out:
        if cand[2] in seen:
            continue
        seen.add(cand[2])
        unique.append(cand)
    return unique


def water_park_candidates(view, bbox, graph_w, height_cells, band, lang,
                          water_mask=None, waters=None, camera=None):
    """Water bodies and park names — they share one ceiling of three.

    Below `style.MARINE_SOURCE_BAND` the names come from the bundled
    Natural Earth marine list, in the same spirit as the settlements:
    it is area-ranked and generalised for this scale, so a three-county
    view is told it is looking at the Gulf of Maine rather than at
    three of its guts.  From that band up the tile layer takes over,
    class-gated.

    A `waters` dict, if given, collects {cell: name} for every cell of
    every *named* body on screen, whether or not its name won a place on
    the page.  Naming water is this function's whole job, and the answer
    is worth more than one label: it is what lets a pointer anywhere on
    a lake say which lake, and the label budget has no business
    deciding that.  Bodies are the connected components of the water
    mask, so a name reaches exactly as far as the water a reader would
    trace with a finger — across a narrows, never across the isthmus.

    A body of water gets exactly one *label*.  Several always reach for
    the same one — Back Cove is one region with the bay it drains into,
    and the tile offers "Back Cove", "Lamson Cove" from out past Munjoy
    Hill, and the sewage plant's "Chlorine Contact Tanks" — and writing
    all three across the same water is not three facts, it is two
    mistakes.

    What a body is *called*, cell by cell, is a different question with
    a different answer, and conflating the two is what put "Back Cove"
    on every square inch of Casco Bay: one label is right, one name for
    four thousand cells of bay, harbour and tidal river is not.  So the
    label contest picks one name per region and `water_claims` decides
    how far each name actually reaches.  The two cannot disagree where
    it matters: the contest already prefers a name standing on its own
    point over one dragged in from off the edge, and such a name is a
    seed at distance zero from itself, so the water under a label always
    answers with that label.
    """
    water, parks = [], []
    index, regions = (water_regions(water_mask) if water_mask
                      else (None, None))
    best = {}      # region -> (choice key, candidate)
    seeds = []     # names standing on their own water, for water_claims

    def claim(region, choice, candidate):
        """Offer a name for a body; the best offer wins the body."""
        if region is None:
            water.append(candidate)
        elif region not in best or choice < best[region][0]:
            best[region] = (choice, candidate)

    backdrop = (marine_backdrop(regions, bbox, graph_w, height_cells, camera,
                                lang)
                if index is not None else {})
    if index is not None and band < style.MARINE_SOURCE_BAND:
        for region, name in backdrop.items():
            area, cell, span = regions[region]
            claim(region, (0, 0, name),
                  ((-area, name), "water", name, cell, span))
    else:
        for props, parts in _features(view, bbox, graph_w, height_cells,
                                      "water_name", camera=camera):
            name = _name(props, lang)
            if not name:
                continue
            cls = props.get("class")
            if band < style.WATER_BANDS.get(cls, style.WATER_BAND_DEFAULT):
                continue
            cell = _centroid(parts)
            # Only water big enough that its own middle may lie off the
            # screen is allowed to be dragged in from off it.  The rank
            # table already orders the classes by exactly that.
            rank = style.WATER_RANK.get(cls, 4)
            hit = (_attach(cell, index, regions, graph_w, height_cells,
                           rank <= style.WATER_RANK["bay"])
                   if index is not None else None)
            if hit is not None:
                area, at, span, region = hit
                # A name whose point lands on the water it names beats
                # one dragged in from off the edge, whatever their
                # classes: the tile put that point there on purpose.
                # Then the class, so a bay outranks the basin beside it.
                choice = (at != cell, rank, name)
                key = (rank, -area, name)
                claim(region, choice, (key, "water", name, at, span))
                if at == cell:
                    # Only a point that landed on its own water may say
                    # where that water is.  A dragged one has been
                    # clamped to an edge or to the whole blob's centre
                    # of mass — nine of Casco Bay's coves arrive at the
                    # same cell that way — and a seed there would claim
                    # the middle of the harbour for whichever of them
                    # sorted first.  It can still win the label, where
                    # being approximately right is the whole job.
                    seeds.append((cell, name, rank))
            elif index is None and _in_view(cell, graph_w, height_cells):
                # No mask to check against, so the point is all there
                # is.  With a mask, a name that reaches no water is a
                # name for water the reader cannot see, and this module
                # labels the water that is on the screen — the whole
                # reason the mask is consulted at all.  It is also the
                # only span-less path there is: `graph_w` here means
                # "unmeasured", and an unmeasured name is exactly the
                # one that ends up written across a whole cove.
                water.append(((rank, 0, name), "water", name, cell,
                              graph_w))
    for _region, (_choice, candidate) in best.items():
        water.append(candidate)
    if waters is not None and index is not None:
        claims = water_claims(index, regions, seeds, graph_w, height_cells)
        for row, line in enumerate(index):
            for col, region in enumerate(line):
                if region < 0:
                    continue
                # The tile names the guts, the vendored list names the
                # sea they open into, and the sea is the better answer
                # for water no gut has claimed: Portland harbour is not
                # Back Cove, but neither is it nothing.  The backdrop
                # goes *under* the claims, never over them, so a name
                # standing on its own water always wins the water it
                # stands on.
                name = claims.get((col, row)) or backdrop.get(region)
                if name:
                    waters[(col, row)] = name
    for props, parts in _features(view, bbox, graph_w, height_cells, "park",
                                  camera=camera):
        name = _name(props, lang)
        cell = _centroid(parts)
        if name and _in_view(cell, graph_w, height_cells):
            area, span = _screen_box(parts)
            parks.append(((-area, 0, name), "park", name, cell, span))
    water.sort(key=lambda c: c[0])
    parks.sort(key=lambda c: c[0])
    return water + parks


def road_candidates(view, bbox, graph_w, height_cells, band, lang,
                    camera=None):
    """(shields, street names, exits), each sorted into placement order.

    Every segment carrying the same name is merged into one candidate:
    OpenStreetMap splits a street at each junction, so a single feature
    is often ten cells of road, and labelling it means labelling the
    street rather than whichever fragment came first in the tile.

    On a highway the ref is the single most valuable label on screen —
    you navigate by "I-95", not "Maine Turnpike" — so shields outrank
    street names and get their own budget.  The text and the register
    come from the route's network (style.shield), because a bare `95`
    on the page is a number and `I-95` is a road.

    Junctions ride in the same layer as bare points — subclass
    `junction`, ref the exit number — and are the one thing here that
    is not a road.  Fed through the shield path they float ambiguous
    `47`s over the turnpike, and their names ("Sowton Interchange")
    entered the street contest at motorway rank on a single cell of
    geometry.  They come back as their own list instead, gated to the
    bands where an exit number is something a reader can act on.
    """
    refs, names, numbered, exits = {}, {}, set(), {}
    for props, parts in _features(view, bbox, graph_w, height_cells,
                                  "transportation_name", dedupe=False,
                                  camera=camera):
        cells = [c for part in parts
                 for c in cell_path(part, graph_w, height_cells)]
        if not cells:
            continue
        cls = props.get("class")
        key = style.OMT_ROAD_CLASS.get(cls)
        if props.get("subclass") == "junction":
            ref = " ".join(str(props.get("ref") or "").split()).upper()
            if (ref and cls in style.SHIELD_CLASSES
                    and band >= style.EXIT_BAND
                    and len(ref) <= style.SHIELD_MAX_REF):
                exits.setdefault(ref, set()).update(cells)
            continue
        name = _name(props, lang)
        if cls in style.SHIELD_CLASSES:
            hit = style.shield(props)
            if hit is not None:
                text, kind = hit
                rank = style.LINE_STYLES[key or cls][3]
                shield = refs.setdefault(text, [rank, kind, []])
                if rank > shield[0]:
                    shield[0], shield[1] = rank, kind
                shield[2].extend(cells)
                # You navigate a numbered road by its number — at atlas
                # zoom.  Spending a second label on "Lisbon Street" for
                # ME-196 there says less and costs the same; from the
                # street grid down the name is what the addresses are
                # on, and US-302's shield alone left Forest Avenue
                # nameless through the middle of Portland.
                if band < style.NUMBERED_NAME_BAND:
                    numbered.add(name)
        # A road's name has no business on screen at a zoom where the
        # road itself is not drawn: the class's own band gate decides.
        if key is not None and not style.LINE_STYLES[key][1][band]:
            key = None
        if name and key is not None and name not in numbered:
            entry = names.setdefault(name, [style.LINE_STYLES[key][3], []])
            entry[0] = max(entry[0], style.LINE_STYLES[key][3])
            entry[1].extend(cells)

    # The four shields a view can afford should be the four biggest
    # roads, not the four lowest numbers: an interstate outranks a
    # state route whatever they are called.
    shields = sorted(((-rank, text), kind, text, cells)
                     for text, (rank, kind, cells) in refs.items())
    streets = sorted(((-rank, name), "road" if rank >= 38 else "road_minor",
                      name, cells)
                     for name, (rank, cells) in names.items()
                     if name not in numbered)
    exits = sorted(((len(ref), ref), "exit", ref, sorted(cells))
                   for ref, cells in exits.items())
    return shields, streets, exits


def poi_candidates(view, bbox, graph_w, height_cells, band, lang,
                   camera=None):
    """Glyph POI, already tiered and sorted.

    The hard filters run before tiering and in order: indoor features go
    first, then the noise list (parking alone is a quarter of a dense
    z14 tile), then anything outside the three tiers, then unnamed tier
    threes.  Tiers one and two render their glyph unnamed — an unnamed
    hospital still deserves its cross.
    """
    out = []
    for props, parts in _features(view, bbox, graph_w, height_cells, "poi",
                                  camera=camera):
        if props.get("indoor") in (1, True):
            continue
        cls = props.get("class")
        tier = style.poi_tier(cls)
        if tier is None or band < style.POI_TIER_BAND[tier]:
            continue
        name = _name(props, lang)
        if tier == 3 and not name:
            continue
        cell = _centroid(parts)
        if not _in_view(cell, graph_w, height_cells):
            continue
        glyph, ink_key = style.poi_glyph(cls)
        # A POI earns a name only at the deepest band, only in tier one,
        # and only up to fourteen characters — the one place in the
        # whole label system where text is shortened rather than
        # dropped, because the glyph still carries the meaning.
        label = ""
        if name and tier == 1 and band >= style.POI_TEXT_BAND:
            label = name if len(name) <= style.POI_TEXT_MAX \
                else name[:style.POI_TEXT_MAX] + "…"
        out.append(((tier, _rank(props), name), glyph, ink_key, label,
                    cell))

    for layer_name, glyph, debut in (
            ("mountain_peak", style.GLYPH_PEAK, style.POI_PEAK_BAND),
            ("aerodrome_label", style.GLYPH_AIRPORT,
             style.POI_AIRPORT_BAND)):
        if band < debut:
            continue
        for props, parts in _features(view, bbox, graph_w, height_cells,
                                      layer_name, camera=camera):
            cell = _centroid(parts)
            if not _in_view(cell, graph_w, height_cells):
                continue
            # The peak is the one mark that earns its text early: an
            # unlabelled summit is a triangle, a labelled one is a
            # landmark.  An aerodrome is a glyph and never a name.
            name = _name(props, lang)
            if layer_name == "mountain_peak":
                if name and band >= style.POI_PEAK_LABEL_BAND:
                    try:
                        ele = style.fmt_elev(float(props["ele"]), lang)
                        name = f"{name} {ele}"
                    except (KeyError, TypeError, ValueError):
                        pass
                else:
                    name = ""
            else:
                name = ""
            out.append(((0, _rank(props), name), glyph,
                        style.GLYPH_INK[glyph], name, cell))
    out.sort(key=lambda c: c[0])
    return out


# ---------------------------------------------------------------------------
# Placement
# ---------------------------------------------------------------------------
def _emit(overlays, occ, row, col, text, ink, bold, mark=None):
    """Claim a run of cells and write one character into each.

    A double-width glyph writes an empty sentinel into the column it
    swallows, so the row stays aligned — the same idiom the Natural
    Earth city labels use.

    `mark` is (hover dict, entry): the same entry object is filed under
    every cell the label lands on, so a pointer anywhere along the text
    finds the whole of it.
    """
    laid, width = text_cells(text)
    occ.claim(row, col, width)
    for c, glyph in laid:
        cell = (col + c, row)
        overlays[cell] = (glyph, ink, bold if glyph else False)
        if mark is not None:
            mark[0][cell] = mark[1]


def _text_mark(texts, name):
    """The `mark` that files a written name against the cells it took.

    None when no caller asked for the index, and None for a nameless
    label, which has nothing a hovered feature could ever match.
    """
    return (texts, name) if texts is not None and name else None


def _place_point(overlays, occ, cell, text, ink, bold, anchor=None,
                 mark=None):
    """A label at its anchor, or dropped.  Anchored labels take the
    anchor cell plus the text to its right; area labels are centred on
    the feature and carry no mark at all."""
    col, row = cell
    n = visible_len(text)
    if anchor is not None:
        if not occ.free(row, col, n + 1):
            return False
        # the mark stays on its point where the name reads from the right
        overlays[(col, row)] = (_bidi.anchor(anchor[0], text), anchor[1],
                                anchor[2])
        if mark is not None:
            mark[0][(col, row)] = mark[1]
        occ.claim(row, col, 1)
        if n:
            _emit(overlays, occ, row, col + 1, text, ink, bold, mark)
        return True
    col -= n // 2
    if not occ.free(row, col, n):
        return False
    _emit(overlays, occ, row, col, text, ink, bold, mark)
    return True


# Where along a road to try writing its name, as fractions of the path.
# The middle first, because that is where a reader looks for it.
_ANCHORS = (0.50, 0.25, 0.75, 0.12, 0.62, 0.38, 0.88)


def _place_beside(overlays, occ, cells, text, ink, bold, repeat, limit,
                  mark=None, placed=None):
    """Write a road's name horizontally, centred on the road itself.

    Text has to sit on one row, and a road almost never does: measured
    over downtown Portland, the longest stretch of road holding a
    single row is about seven cells, where the names want fifteen. So
    the label is centred on a cell the road actually passes through and
    written across it — the association is by contact, the way a paper
    map does it, rather than by tracking the line character by
    character (which a cell grid can only render as falling confetti).

    Anchors are tried at fixed fractions of the path, so the choice
    does not depend on where the view happens to sit.  Every instance
    carries the same `mark`, so hovering the road lights all of them —
    a repeated name is one label written twice, not two labels.
    """
    n = visible_len(text)
    # `placed` may arrive holding the instances of this name a previous
    # view kept on the page (`label_overlays`'s `keep`): they count
    # toward the limit and keep the repeats at their distance, and the
    # instances written here are appended to it for the caller
    if placed is None:
        placed = []
    kept = len(placed)
    for fraction in _ANCHORS:
        if len(placed) >= limit:
            break
        col, row = cells[min(len(cells) - 1, int(len(cells) * fraction))]
        col -= n // 2
        # Distance in view cells, with rows weighted for the cell's 2:1
        # aspect — a repeat one row down is still a repeat.
        if any(abs(col - pc) + 2 * abs(row - pr) < repeat
               for pc, pr in placed):
            continue
        if not occ.free(row, col, n):
            continue
        _emit(overlays, occ, row, col, text, ink, bold, mark)
        placed.append((col, row))
    return len(placed) - kept


# Which budget a label's kind spends from, for the ones a view in hand
# kept on the page (`label_overlays`'s `keep`): the kinds
# place_candidates, water_park_candidates and road_candidates name.
_PLACE_KINDS = ("city_major", "city", "town", "village", "hamlet", "suburb",
                "neighbourhood", "state", "country", "island")
_WATER_PARK_KINDS = ("water", "park")


def _budget_of(kind):
    if kind in _PLACE_KINDS:
        return "place"
    if kind in _WATER_PARK_KINDS:
        return "water_park"
    if kind.startswith("shield"):
        return "shield"
    if kind == "exit":
        return "exit"
    return "street"


def _ground_maps(bbox, graph_w, height_cells, camera):
    """(cell -> (lat, lon) under its middle, (lat, lon) -> cell or None),
    by the camera where there is one and by the bbox's box otherwise:
    what lets a label be carried from one view to the next by the
    ground it stood on."""
    if camera is not None:
        return (lambda cell: camera.ground(cell[0], cell[1]),
                lambda lat, lon: camera.screen_cell(lon, lat))
    minlon, minlat, maxlon, maxlat = bbox
    colw = (maxlon - minlon) / graph_w
    rowh = (maxlat - minlat) / height_cells

    def ground(cell):
        return (maxlat - (cell[1] + 0.5) * rowh,
                minlon + (cell[0] + 0.5) * colw)

    def cell_of(lat, lon):
        lon = minlon + angle_delta(minlon, lon)
        col = int(math.floor((lon - minlon) / colw))
        row = int(math.floor((maxlat - lat) / rowh))
        if 0 <= col < graph_w and 0 <= row < height_cells:
            return col, row
        return None
    return ground, cell_of


def _style_for(kind, palette):
    ink_key, case, bold = style.LABEL_STYLES[kind]
    return palette.get(ink_key, style._PALETTE_16_DEFAULT), case, bold


def _cased(text, case, lang="en"):
    if case == "spaced":
        return style.spaced(text, lang)
    if case == "upper":
        return style.upper(text, lang)
    return text


def label_overlays(view, bbox, graph_w, height_cells, band, palette,
                   lang="en", reserved=(), water_mask=None, marks=None,
                   texts=None, waters=None, camera=None, window=None,
                   keep=(), placed=None):
    """{(col, row): (char, ink, bold)} for one view.

    Walked in strict priority order — places, water and park names,
    shields, exit numbers, street names, POI glyphs, POI names — each
    against its own ceiling.  Sub-budgets are ceilings, not
    reservations: unused place slots do not flow to streets.  The page
    is allowed to be under-filled.

    A `marks` dict, if given, collects {cell: (i18n key, name, seq)} for
    the POI glyphs that were actually placed — hover's first lookup, and
    the only one that has to be taken from placement rather than from
    the raster, because a glyph is the one mark that owns cells no
    stroke may claim.  Road and place labels are deliberately absent:
    they are written across the very feature they name, so the ink
    contest underneath already answers for them.

    A `texts` dict collects {cell: name} for exactly those other labels.
    They are not a lookup — hovering the word "Bridge Street" still
    resolves to the road under it — but the reverse direction: hover the
    road and its name should go bold with it, which needs to know where
    the writing landed.  Keyed on the raw name rather than the cased
    text, because that is the name the raster's own index will report.

    A `waters` dict collects {cell: name} for the named bodies of water,
    filled whether or not their names won a place on the page — the
    naming itself happens in water_park_candidates.

    `window` is (gw, hc) of the window this view is the overscan of,
    at its middle, and only the gazetteer's cities read it: the window
    has to crop the set it would carry built alone (`places.layout`).

    `keep` is what a view in hand had written, as `placed` collected
    it: one record per label, (how, kind, name, text, lat, lon, anchor),
    where `how` says whether it sat at a point or beside a road, and
    the ground is the anchor's or the writing's first cell's.  Those
    are written first, on the ground they were on, wherever they still
    fit and still show — so a view built one pan over carries its names
    with its streets rather than placing them afresh, and a name only
    moves when the ground under it has left the page or something that
    outranks it has arrived.  They count toward every budget they
    would have.  A list handed in as `placed` collects this view's own
    records for the next.
    """
    occ = Occupancy(graph_w, height_cells)
    overlays = {}
    ground, cell_of = _ground_maps(bbox, graph_w, height_cells, camera)
    if placed is None:
        placed = []

    def note(how, kind, name, text, cell, anchor=None):
        at = ground(cell)
        if at is not None:
            placed.append((how, kind, name, text, at[0], at[1], anchor))

    # 1 — the gazetteer's cities, where they are this register's
    # settlements (`style.GAZETTEER_BAND`).  First, against nothing,
    # and outside every budget on this page: past `globe.local_tiles`
    # there are no tiles and these names are all the street map has, so
    # the set can only be the same either side of that hand-off if
    # nothing the tiles happen to carry is allowed to change it.  They
    # ignore `reserved` for the same reason — the planet's placement
    # has never heard of a crosshair, and the mark is drawn over the
    # one letter afterwards.  Their cells are claimed, so everything
    # below routes around them.
    if band < style.GAZETTEER_BAND:
        cam = camera if camera is not None else _globe.Camera.for_bbox(
            bbox, graph_w, height_cells)
        cities = places.street_overlays(cam, band, palette, lang, window)
        overlays.update(cities)
        for col, row in cities:
            occ.claim(row, col, 1)

    for col, row in reserved:
        if 0 <= row < height_cells and 0 <= col < graph_w:
            occ.claim(row, col, 1)

    total = style.label_budget(graph_w, height_cells)
    count = 0

    # 1½ — what the view in hand had written, on the ground it was on.
    # Each kept label spends from the budget its kind spends from, and
    # a road name kept is an instance its own pass counts.
    spent = {}                      # budget kind -> labels kept
    kept_beside = {}                # (kind, name) -> [(col, row)]
    kept_point = set()              # (kind, name) of the points kept
    for how, kind, name, text, lat, lon, anchor in keep:
        if count >= total:
            break
        cell = cell_of(lat, lon)
        if not _in_view(cell, graph_w, height_cells):
            continue
        ink, _case, bold = _style_for(kind, palette)
        if anchor is not None:
            anchor = (anchor[0], ink, bold)
        if how == "beside":
            col, row = cell
            n = visible_len(text)
            if not occ.free(row, col, n):
                continue
            _emit(overlays, occ, row, col, text, ink, bold,
                  _text_mark(texts, name))
            kept_beside.setdefault((kind, name), []).append(cell)
        else:
            if (kind, name) in kept_point or not _place_point(
                    overlays, occ, cell, text, ink, bold, anchor,
                    _text_mark(texts, name)):
                continue
            kept_point.add((kind, name))
        note(how, kind, name, text, cell, anchor)
        spent[_budget_of(kind)] = spent.get(_budget_of(kind), 0) + 1
        count += 1

    # 2 — places, with the anchor mark the map uses for settlements:
    # the everyday dot, or the capital's star
    budget = style.place_budget(total) - spent.get("place", 0)
    for _key, kind, name, cell, star in place_candidates(
            view, bbox, graph_w, height_cells, band, lang, camera):
        if budget <= 0 or count >= total:
            break
        if (kind, name) in kept_point:
            continue
        ink, case, bold = _style_for(kind, palette)
        settlement = kind in ("city_major", "city", "town", "village",
                              "hamlet")
        glyph = style.GLYPH_CAPITAL if star else style.GLYPH_GENERIC
        anchor = (glyph, ink, bold) if settlement else None
        text = _cased(name, case, lang)
        # An island name belongs on the island, the same way a park name
        # belongs inside the park — but the tile hands islands over as
        # bare points, so the width has to come off the water mask.
        if (kind == "island" and water_mask is not None
                and _land_run(water_mask, cell) < visible_len(text)):
            continue
        if _place_point(overlays, occ, cell, text, ink, bold,
                        anchor, _text_mark(texts, name)):
            note("point", kind, name, text, cell, anchor)
            budget -= 1
            count += 1

    # 3 — water bodies and park names, sharing one ceiling
    budget = style.water_park_budget(total) - spent.get("water_park", 0)
    for _key, kind, name, cell, span in water_park_candidates(
            view, bbox, graph_w, height_cells, band, lang, water_mask,
            waters, camera):
        if budget <= 0 or count >= total:
            break
        if (kind, name) in kept_point:
            continue
        ink, case, bold = _style_for(kind, palette)
        text = _cased(name, case, lang)
        # An area label belongs inside the area it names. A forest
        # parcel ten cells across does not get a forty-nine-cell name
        # laid over the county it sits in — that reads as a label for
        # the county.
        if visible_len(text) > span:
            continue
        if _place_point(overlays, occ, cell, text, ink, bold,
                        mark=_text_mark(texts, name)):
            note("point", kind, name, text, cell)
            budget -= 1
            count += 1

    shields, streets, exits = road_candidates(view, bbox, graph_w,
                                              height_cells, band, lang,
                                              camera)

    def beside(kind, name, cells, text, ink, bold, repeat, limit):
        """A name written beside its road, the kept instances first."""
        before = kept_beside.get((kind, name), [])
        runs = list(before)
        n = _place_beside(overlays, occ, cells, text, ink, bold, repeat,
                          limit, _text_mark(texts, name), runs)
        for cell in runs[len(before):]:
            note("beside", kind, name, text, cell)
        return n

    # 4 — route shields: the network's colour and the bold *are* the
    # shield
    budget = style.shield_budget(total) - spent.get("shield", 0)
    for _key, kind, text, cells in shields:
        if budget <= 0 or count >= total:
            break
        ink, case, bold = _style_for(kind, palette)
        shown = _cased(text, case, lang)
        n = beside(kind, text, cells, shown, ink, bold,
                   style.SHIELD_REPEAT_CELLS,
                   min(budget, style.SHIELD_MAX_INSTANCES)
                   + len(kept_beside.get((kind, text), [])))
        budget -= n
        count += n

    # 5 — exit numbers, bracketed so they can never read as a route.
    # An exit is a point: it goes on its own cell or nowhere, though a
    # junction split across carriageways may offer more than one cell.
    budget = style.exit_budget(total) - spent.get("exit", 0)
    for _key, kind, ref, cells in exits:
        if budget <= 0 or count >= total:
            break
        if (kind, ref) in kept_point:
            continue
        ink, case, bold = _style_for(kind, palette)
        text = f"[{_cased(ref, case, lang)}]"
        for cell in cells:
            if _place_point(overlays, occ, cell, text, ink, bold):
                note("point", kind, ref, text, cell)
                budget -= 1
                count += 1
                break

    # 6 — street names, major to minor
    budget = style.street_budget(total) - spent.get("street", 0)
    for _key, kind, name, cells in streets:
        if budget <= 0 or count >= total:
            break
        ink, case, bold = _style_for(kind, palette)
        n = beside(kind, name, cells, _cased(name, case, lang), ink, bold,
                   style.ROAD_REPEAT_CELLS,
                   min(budget, style.max_instances(graph_w * height_cells))
                   + len(kept_beside.get((kind, name), [])))
        budget -= n
        count += n

    # 7 and 8 — POI glyphs, and names for the tier-1 few at the bottom
    glyphs = style.poi_glyph_budget(graph_w, height_cells)
    text_budget = style.poi_text_budget(total)
    for seq, (key, glyph, ink_key, name, cell) in enumerate(poi_candidates(
            view, bbox, graph_w, height_cells, band, lang, camera)):
        if glyphs <= 0:
            break
        ink = palette.get(ink_key, style._PALETTE_16_DEFAULT)
        label = name if text_budget > 0 else ""
        lbl_ink = palette.get("poi_lbl", style._PALETTE_16_DEFAULT)
        # The sort key holds the full name; `name` here is the label,
        # which the budget may have blanked and the ellipsis shortened.
        # Hover wants the whole of it — it has a header to spend.
        mark = (marks, (style.GLYPH_LEGEND[glyph], key[2], seq)) \
            if marks is not None else None
        if label and _place_point(overlays, occ, cell, label, lbl_ink, False,
                                  anchor=(glyph, ink, False), mark=mark):
            glyphs -= 1
            text_budget -= 1
        elif _place_point(overlays, occ, cell, "", ink, False,
                          anchor=(glyph, ink, False), mark=mark):
            glyphs -= 1
    return overlays
