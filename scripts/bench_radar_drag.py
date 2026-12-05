#!/usr/bin/env python3
"""Time the radar's frames through a drag, without a terminal or a network.

Usage: bench_radar_drag.py [cols rows] [--zoom DEG] [--frames N] [--profile]

Opens the live radar on New York at a whole-disk zoom, over frames made
up here, lets the view settle, and then drags it: forty motions two
columns apart, each followed by the frame the live loop would draw, and
the release.  It prints the resting frame, the drag's median, 90th
percentile and slowest frame, where a drag frame's time goes, the frame
drawn at the release, and how long the view takes to settle after it.

The numbers are a frame's arithmetic: the text is composed but not
written, so a terminal's own time is not in them.  Read them as noisy,
and run it twice: the first drag at a zoom thins the basemap data, which
shows as one slow frame.  --profile prints cProfile for the drag.

Alongside scripts/bench_maps_frames.py, which does the same for maps.
"""
import argparse
import cProfile
import datetime
import os
import pstats
import random
import sys
import tempfile
import time

_HOME = tempfile.mkdtemp(prefix="linecast-bench-")
os.environ["LINECAST_CONFIG_DIR"] = os.path.join(_HOME, "config")
os.environ["XDG_CONFIG_HOME"] = os.path.join(_HOME, "config")
os.environ["XDG_CACHE_HOME"] = os.path.join(_HOME, "cache")
os.environ.setdefault("LINECAST_THEME", "dark")
os.environ.setdefault("LINECAST_THEME_POLL", "0")
os.environ.setdefault("LINECAST_CELL_ASPECT", "1.75")
os.environ.setdefault("COLORTERM", "truecolor")
os.environ.setdefault("TERM", "xterm-256color")

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))

HOME = (40.7, -74.0)
STAGES = ("live_basemap", "standin", "compose", "panned_place")


class Frames:
    """A radar source with a dozen frames of scattered echo and no network."""
    kind = tag = label = attribution = "bench"
    theme = 0

    def __init__(self):
        from linecast.radar.sources import Frame
        now = datetime.datetime(2026, 12, 4, 12, tzinfo=datetime.timezone.utc)
        self._frames = [Frame(now - datetime.timedelta(minutes=5 * i), i)
                        for i in range(11, -1, -1)]

    def current_frames(self):
        return self._frames

    def frame_rgba(self, bbox, gw, hc, frame):
        rnd = random.Random(1)
        w, h = gw, hc * 2
        rgba = bytearray(w * h * 4)
        for _ in range(60):
            cx, cy, r = rnd.randrange(w), rnd.randrange(h), rnd.randrange(3, 12)
            for y in range(max(0, cy - r), min(h, cy + r)):
                for x in range(max(0, cx - r), min(w, cx + r)):
                    i = (y * w + x) * 4
                    rgba[i:i + 4] = bytes((40, 120, 220, 255 if (x + y) % 3 else 128))
        return w, h, rgba


class Runtime:
    lang = "en"
    use_24h = True
    live = True
    metric = True


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("size", nargs="*", type=int, default=[237, 66],
                        metavar="N", help="columns and rows (237 66)")
    parser.add_argument("--zoom", type=float, default=120.0)
    parser.add_argument("--frames", type=int, default=40)
    parser.add_argument("--profile", action="store_true")
    opts = parser.parse_args(argv)
    if len(opts.size) != 2:
        parser.error("give both columns and rows")
    cols, rows = opts.size
    zoom, n = opts.zoom, opts.frames
    size = os.terminal_size((cols, rows))

    from linecast._xyz import bbox_for
    from linecast.radar import frames as F
    from linecast.radar import live, ui, view
    for module in (view, live):
        module.get_terminal_size = lambda *a, **k: size
    view._ensure_prefetch = lambda *a, **k: None   # nothing to fetch
    F.use(Frames())

    spent = {}

    def timed(name):
        fn = getattr(view, name)

        def wrapper(*a, **k):
            t0 = time.perf_counter()
            try:
                return fn(*a, **k)
            finally:
                spent[name] = spent.get(name, 0.0) + time.perf_counter() - t0
        setattr(view, name, wrapper)

    app = live.RadarApp(Runtime(), HOME[0], HOME[1], "New York City", zoom,
                        frozenset(), "radar", 0)
    gw, hc = max(20, cols), max(8, rows - 2)

    def frame():
        t0 = time.perf_counter()
        out = app.render(playing=False)
        return time.perf_counter() - t0, len(out)

    def settle():
        t0 = time.perf_counter()
        bbox = bbox_for(app.lat, app.lon, app.zoom, gw, hc)
        F._load_frame(bbox, gw, hc, F.source().current_frames()[-1])
        while True:
            frame()
            if ui._building[0] is None:
                return time.perf_counter() - t0
            time.sleep(0.01)

    print(f"radar at {cols}x{rows} (map {gw}x{hc}), zoom {zoom:g}")
    print(f"first frames, to rest                 {settle() * 1000:7.0f} ms")
    time.sleep(0.5)   # the basemap data is thinned behind the first frame
    dt, size_b = frame()
    print(f"resting frame                         {dt * 1000:7.1f} ms  {size_b / 1024:5.0f} KB")

    for name in STAGES:
        timed(name)
    profile = cProfile.Profile() if opts.profile else None
    times = []
    if profile:
        profile.enable()
    for i in range(1, n + 1):
        app.on_drag(i * 2, i // 3, False)
        dt, size_b = frame()
        times.append(dt)
    if profile:
        profile.disable()
    drag_spent = dict(spent)
    app.on_drag(n * 2, n // 3, True)
    released, _ = frame()
    times.sort()
    print(f"drag frame, median of {n:<3d}             {times[n // 2] * 1000:7.1f} ms"
          f"  {size_b / 1024:5.0f} KB")
    print(f"drag frame, 90th percentile           {times[int(n * 0.9)] * 1000:7.1f} ms")
    print(f"drag frame, slowest                   {times[-1] * 1000:7.1f} ms")
    for name in STAGES:
        print(f"    {name:34s}{drag_spent.get(name, 0.0) / n * 1000:7.1f} ms")
    print(f"frame at the release                  {released * 1000:7.1f} ms")
    print(f"release to rest                       {settle() * 1000:7.0f} ms")
    if profile:
        pstats.Stats(profile).sort_stats("tottime").print_stats(25)


if __name__ == "__main__":
    main(sys.argv[1:])
