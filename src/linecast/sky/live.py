"""The live sky: the camera and the keys that move it.

The moon view's drag-and-settle is the model. One ticker thread wakes
the live loop at 30 Hz while anything is in motion — a flick coasting
to a stop, the view easing back from past the zenith or below the
horizon, a zoom easing in, time playing — and every frame is timed off
the clock, so a slow terminal drops frames rather than slowing the
motion. When nothing moves the ticker exits and the loop waits on input
as usual.

Drag turns the view under the pointer, a trackball on the inside of the
sky: the sky follows the hand, and a drag the width of the screen turns
the view by about the field of view. Let go while moving and the view
coasts, slowing over about a second; let go past the zenith or below the
horizon and it eases back with a small overshoot, the moon's settle.
"""

import math
import threading
import time

from linecast._geo import angle_delta
from linecast._runtime import run_flag
from linecast.maps.motion import ease_in_out
from linecast.moon.disc import ease_out_back
from linecast.terminal import live as _live
from linecast.terminal.keys import PAN_KEYS
from linecast.terminal.live import DAY, LiveApp, window_title
from linecast.sky.scene import (
    FIGURES_DEFAULT, FOV_DEFAULT, FOV_MAX, FOV_MIN, Scene, View, default_view,
    focal_length,
)
from linecast.sky.view import render
from linecast.terminal.framebuffer import cell_aspect, get_terminal_size
from linecast._i18n import lang_of
from linecast.terminal.settings_panel import keep
from linecast.sky.catalogue import culture_title, resolve_culture
from linecast.sky.picker import CulturePicker, picker_overlay
from linecast.weather.location_menu import PlaceMenu
from linecast.sky.search import (
    SkySearch, Target, describe_rising, next_rising, search_overlay,
)

ZOOM_STEP = 1.32          # per + or - press
ZOOM_EASE = 0.28          # seconds for a zoom to land
SETTLE = 0.7              # seconds to ease back from past the edge
COAST_HALF_LIFE = 0.22    # seconds for a flick's speed to halve
COAST_FLOOR = 2.0         # degrees per second below which a coast stops
COAST_CEILING = 360.0     # degrees per second a flick may start at
FLY_EASE = 0.6            # seconds for a key to face somewhere
PAN_EASE = 0.22           # seconds for a keyboard nudge to land
PAN_FRACTION = 0.08       # fraction of the field of view per press
ALT_MIN, ALT_MAX = -12.0, 90.0    # how far a drag may pull past the edges
SPEEDS = (3600.0, 86400.0, 7 * 86400.0)   # space cycles through, then off


def _wrap(az):
    return az % 360.0


class Camera:
    """Where the view looks, and how it is moving.

    Holds the azimuth, altitude and field of view, plus whatever motion
    is under way: a drag in hand, a coast after a flick, a settle back
    inside the edges, a zoom easing to its target, a flight to a
    direction. `view()` gives the View for this instant and advances
    the motions to it; `moving()` says whether the ticker should keep
    waking the loop.
    """

    def __init__(self, az, alt, fov, figures=FIGURES_DEFAULT):
        self.az, self.alt, self.fov = az, alt, fov
        self.figures = figures
        self.focal = 40.0             # sub-pixels per unit, from the last frame
        self.aspect = 1.0             # a sub-pixel's height in cell widths, likewise
        self.graph_w = 80
        self._drag_base = None        # (az, alt) at the press
        self._drag_trail = []         # (time, az, alt) through the drag
        self._coast = None            # (vaz, valt, last_time)
        self._settle = None           # (from_alt, to_alt, started)
        self._zoom = None             # (from_fov, to_fov, started)
        self._fly = None              # (from_az, from_alt, to_az, to_alt, started)
        self._pan = None              # same endpoints as a flight, shorter ease-out

    # -- reading ---------------------------------------------------------
    def moving(self):
        return any((self._coast, self._settle, self._zoom, self._fly, self._pan))

    def view(self):
        """The View for now, motions advanced."""
        now = time.monotonic()
        if self._pan is not None:
            az0, alt0, az1, alt1, started = self._pan
            s = min(1.0, (now - started) / PAN_EASE)
            e = 1.0 - (1.0 - s) ** 3
            self.az = _wrap(az0 + angle_delta(az0, az1) * e)
            self.alt = alt0 + (alt1 - alt0) * e
            if s >= 1.0:
                self._pan = None
        if self._fly is not None:
            az0, alt0, az1, alt1, started = self._fly
            s = (now - started) / FLY_EASE
            if s >= 1.0:
                self.az, self.alt = _wrap(az1), alt1
                self._fly = None
            else:
                e = ease_in_out(s)
                self.az = _wrap(az0 + angle_delta(az0, az1) * e)
                self.alt = alt0 + (alt1 - alt0) * e
        if self._coast is not None:
            vaz, valt, last = self._coast
            dt = now - last
            decay = 0.5 ** (dt / COAST_HALF_LIFE)
            # Integrate the exponentially decaying speed over the step.
            step = COAST_HALF_LIFE / math.log(2.0) * (1.0 - decay)
            self.az = _wrap(self.az + vaz * step)
            self.alt = self.alt + valt * step
            vaz, valt = vaz * decay, valt * decay
            if math.hypot(vaz, valt) < COAST_FLOOR or not (0.0 <= self.alt <= 90.0):
                self._coast = None
                self._start_settle()
            else:
                self._coast = (vaz, valt, now)
        if self._settle is not None:
            from_alt, to_alt, started = self._settle
            s = (now - started) / SETTLE
            if s >= 1.0:
                self.alt = to_alt
                self._settle = None
            else:
                self.alt = to_alt + (from_alt - to_alt) * (1.0 - ease_out_back(s))
        if self._zoom is not None:
            from_fov, to_fov, started = self._zoom
            s = (now - started) / ZOOM_EASE
            if s >= 1.0:
                self.fov = to_fov
                self._zoom = None
            else:
                # Zoom eases in log space, so each step feels the same.
                e = ease_in_out(s)
                self.fov = math.exp(math.log(from_fov)
                                    + (math.log(to_fov) - math.log(from_fov)) * e)
        return View(self.az, self.alt, self.fov, self.figures)

    # -- moving ----------------------------------------------------------
    def _deg_per_subpixel(self):
        """How far the sky turns for a sub-pixel of drag at the centre."""
        return math.degrees(1.0 / self.focal)

    def drag(self, dcol, drow):
        if self._drag_base is None:
            self._drag_base = (self.az, self.alt)
            self._drag_trail = []
            self._coast = self._settle = self._fly = self._pan = None
        base_az, base_alt = self._drag_base
        rate = self._deg_per_subpixel()
        az = _wrap(base_az - dcol * rate)
        alt = base_alt + drow * 2.0 * self.aspect * rate   # a row is two sub-pixels
        # Past the edges the sky resists: the overshoot is a fraction of
        # the pull, and bounded.
        if alt > 90.0:
            alt = 90.0 + min(ALT_MAX - 90.0 + 8.0, (alt - 90.0) * 0.35)
        elif alt < 0.0:
            alt = max(ALT_MIN, alt * 0.35)
        self.az, self.alt = az, alt
        now = time.monotonic()
        self._drag_trail.append((now, az, alt))
        self._drag_trail = [t for t in self._drag_trail if now - t[0] < 0.25]
        return True

    def release(self):
        if self._drag_base is None:
            return False
        self._drag_base = None
        trail = self._drag_trail
        self._drag_trail = []
        if len(trail) >= 2 and time.monotonic() - trail[-1][0] < 0.12:
            (t0, az0, alt0), (t1, az1, alt1) = trail[0], trail[-1]
            dt = t1 - t0
            if dt >= 0.03:
                vaz, valt = angle_delta(az0, az1) / dt, (alt1 - alt0) / dt
                speed = math.hypot(vaz, valt)
                if speed > COAST_CEILING:
                    vaz, valt = (vaz * COAST_CEILING / speed, valt * COAST_CEILING / speed)
                if speed >= COAST_FLOOR and 0.0 <= self.alt <= 90.0:
                    self._coast = (vaz, valt, time.monotonic())
                    return True
        self._start_settle()
        return True

    def _start_settle(self):
        target = max(0.0, min(90.0, self.alt))
        if abs(target - self.alt) > 1e-3:
            self._settle = (self.alt, target, time.monotonic())

    def zoom(self, factor):
        target = self._zoom[1] if self._zoom is not None else self.fov
        return self.zoom_to(target * factor)

    def zoom_to(self, target):
        target = max(FOV_MIN, min(FOV_MAX, target))
        if abs(target - self.fov) < 1e-6:
            return False
        self._zoom = (self.fov, target, time.monotonic())
        # Zoomed far out, the view lies back: the widest field is the
        # whole dome, looked at from beneath.
        if target > 160.0:
            lie_back = (target - 160.0) / (FOV_MAX - 160.0) * 90.0
            if self.alt < lie_back:
                self.fly_to(self.az, lie_back)
        return True

    def fly_to(self, az, alt):
        self._coast = self._settle = self._pan = None
        self._fly = (self.az, self.alt, az, max(0.0, min(90.0, alt)), time.monotonic())
        return True

    def pan(self, horizontal, vertical):
        """Nudge the camera; repeats extend the target without a long backlog.

        Terminals send presses and repeats, but no portable key releases.
        Each press therefore eases to rest on its own. Reversing direction
        discards the old lead so the camera responds immediately.
        """
        self.view()
        step = self.fov * PAN_FRACTION
        az, alt = self.az, self.alt
        if self._pan is not None:
            daz = angle_delta(self.az, self._pan[2])
            dalt = self._pan[3] - self.alt
            az += max(-step, min(step, daz)) if daz * horizontal >= 0 else 0
            alt += max(-step, min(step, dalt)) if dalt * vertical >= 0 else 0
        az += horizontal * step
        alt = max(0.0, min(90.0, alt + vertical * step))
        self._coast = self._settle = self._fly = None
        self._drag_base = None
        self._drag_trail = []
        self._pan = (self.az, self.alt, az, alt, time.monotonic())
        return True


class SkyApp(PlaceMenu, LiveApp):
    """The live sky view: a camera, a clock that can run, and the keys."""

    interval = 60
    mouse = True
    scroll_step = 15
    pans = True

    help_view = 'sky'

    def __init__(self, now_fn, lat, lng, runtime, facing=None, fov=FOV_DEFAULT,
                 location_label="", aim=None, culture=None, place="", country=""):
        self.now_fn = now_fn
        self.lat, self.lng = lat, lng
        self.runtime = runtime
        self.location_label = location_label
        self.culture = culture
        self.search = SkySearch(runtime, culture=culture)
        self.picker = CulturePicker(lang_of(runtime))
        # The place is on the last row, so its menu opens upward
        self._start_menu(place or location_label, country, bottom=True)
        self.minutes = 0            # the scrub, whole minutes
        self.played = 0.0           # seconds added by play
        self.speed = None           # seconds per second while playing
        self._play_mark = None      # monotonic time of the last play step
        # The ticker's thread runs the clock on; the keys reset it on the
        # loop's.  Each holds this while it reads and writes the three.
        self._clock_lock = threading.Lock()
        self._ticker = _live.Ticker(self._step)
        cols, rows = get_terminal_size()
        from datetime import timezone
        now = now_fn()
        view = default_view(Scene(now.astimezone(timezone.utc), lat, lng), cols, rows,
                            facing, fov, aim=aim)
        self.camera = Camera(view.az, view.alt, view.fov)
        self.scene = None

    def title(self):
        return window_title('sky', self.location_label)

    # -- the settings panel (LiveApp) --------------------------------------
    settings = ("language", "clock", "culture", "digits")

    @property
    def culture_name(self):
        return self.culture

    def setting_title(self, name, choice):
        if name == "culture" and choice != "none":
            return culture_title(choice, lang_of(self.runtime))
        return choice

    def setting_taken(self, name):
        super().setting_taken(name)
        lang = lang_of(self.runtime)
        if name in ("language", "culture"):
            self.set_culture(resolve_culture(run_flag("culture"), lang)[0])
        if name == "language":
            self.picker = CulturePicker(lang)
            self.search = SkySearch(self.runtime, culture=self.culture)

    def rename_place(self, name):
        super().rename_place(name)
        self.location_label = name.split(",")[0].strip()

    # -- the location menu (PlaceMenu) ------------------------------------
    def _moved(self):
        # The camera stays as it is: the same way up and the same
        # direction, seen from the new place at the same moment.
        self.location_label = self.place

    def _on_place(self, col, row):
        from linecast.sky import view
        return view.on_place(col, row)

    def help_rows(self):
        # `/` searches the sky; the menu has its own search, a key further in
        return super().help_rows()[:1]

    # -- time ------------------------------------------------------------
    def moment(self):
        """The shown moment: now, moved by the scrub and the play, counted
        in the minutes that pass and not on the wall clock, which skips or
        repeats an hour on the night the clocks change."""
        from datetime import timedelta, timezone
        now = self._now()
        moved = timedelta(minutes=self.minutes, seconds=self.played)
        if now.tzinfo is None:
            return now + moved
        return (now.astimezone(timezone.utc) + moved).astimezone(now.tzinfo)

    def offset_minutes(self):
        return int(round(self.minutes + self.played / 60.0))

    # -- the ticker ------------------------------------------------------
    def _step(self):
        """The ticker's step: the clock runs on while playing.  Whether
        the clock or the camera is still moving."""
        with self._clock_lock:
            playing = self.speed is not None
            if playing:
                now = time.monotonic()
                if self._play_mark is not None:
                    self.played += (now - self._play_mark) * self.speed
                self._play_mark = now
        return playing or self.camera.moving()

    # -- search ----------------------------------------------------------
    def scene_at(self, moment):
        from datetime import timezone
        return Scene(moment.astimezone(timezone.utc), self.lat, self.lng)

    def go_to(self, target):
        """Fly to a found thing if it is up; otherwise say when it rises
        and offer that moment."""
        now = self.moment()
        scene = self.scene_at(now)
        alt, az = target.place(scene)
        if alt > 1.0 or target.up(scene):
            self.camera.fly_to(az, alt)
            self.camera.zoom_to(target.fov(self.camera.fov))
            self.search.close()
            self._ticker.start()
            return True
        rising = next_rising(target, self.scene_at, now)
        self.search.note = describe_rising(target, rising, self.runtime, self.culture)
        self.search.jump = (rising[0], target) if rising else None
        return True

    def open_search_on(self, query, target):
        """Open on the search panel, *target* found for *query*: for
        --at naming a thing that is not up, the panel says when it
        rises, and Enter goes there, as if it had been searched for."""
        self.search.start()
        self.search.query, self.search.results = query, [target]
        self.go_to(target)

    def jump(self):
        """Take the offered moment: the clock moves to a little after the
        rising, and the view turns to the thing."""
        from datetime import timezone
        when, target = self.search.jump
        now = self._now()
        if now.tzinfo is not None:
            # as instants: two times on one zone's clock subtract by the
            # wall, an hour out across a change of clock
            when, now = when.astimezone(timezone.utc), now.astimezone(timezone.utc)
        minutes = int(round((when - now).total_seconds() / 60.0)) + 25
        with self._clock_lock:
            self.minutes, self.played = minutes, 0.0
        alt, az = target.place(self.scene_at(self.moment()))
        self.camera.fly_to(az, max(alt, 8.0))
        self.camera.zoom_to(target.fov(self.camera.fov))
        self.search.close()
        self._ticker.start()
        return True

    # -- the tradition ---------------------------------------------------
    def set_culture(self, culture):
        self.culture = culture
        self.search.set_culture(culture)

    # -- hooks -----------------------------------------------------------
    def render(self, offset_minutes=0, mouse_pos=None, **_):
        self._take_place()
        view = self.camera.view()._replace(culture=self.culture)
        now = self.moment()
        cols, rows = get_terminal_size()
        self.camera.graph_w = max(20, cols)
        self.camera.focal = focal_length(self.camera.graph_w, view.fov)
        self.camera.aspect = cell_aspect() / 2.0
        panel = self.search.open or self.picker.open
        label = self.location_label
        if self.locations is not None and label:
            label += " \u25b2"
        frame = render(now, self.lat, self.lng, self.runtime, view, fullscreen=True,
                       offset_minutes=self.offset_minutes(),
                       mouse_pos=None if panel or self.menu_open else mouse_pos,
                       location_label=label, speed=self.speed)
        floating = ""
        if self.search.open:
            floating = search_overlay(self.search, cols, rows, self.runtime)
        elif self.picker.open:
            floating = picker_overlay(self.picker, cols, rows, self.runtime)
        return self._with_menu(frame, cols, rows, floating, panel)

    def text_mode(self):
        return self.search.open or super().text_mode()

    def intercept(self, action):
        if super().intercept(action):
            return True
        if self.search.open:
            result = self.search.handle(action)
            if isinstance(result, Target):
                return self.go_to(result)
            if result == "jump":
                return self.jump()
            return True
        if self.picker.handle(action, self.culture):
            self.set_culture(self.picker.value)
            if not self.picker.open and action != "escape" and action != "quit":
                keep("culture", self.culture)
            return True
        if action == "key:/":
            self.search.start()
            return True
        if action == "fwd":
            self.minutes += self.scroll_step
            return True
        if action == "back":
            self.minutes -= self.scroll_step
            return True
        if action in ("far_fwd", "far_back"):
            self.minutes += DAY if action == "far_fwd" else -DAY
            return True
        if action == "space":
            self.play()
            return True
        if action == "reset":
            with self._clock_lock:
                self.minutes, self.played, self.speed = 0, 0.0, None
                self._play_mark = None
            return True
        return False

    def play(self):
        """Space: play time forward, faster at each press, then stop."""
        with self._clock_lock:
            if self.speed is None:
                self.speed = SPEEDS[0]
            else:
                i = SPEEDS.index(self.speed) + 1 if self.speed in SPEEDS else 0
                self.speed = SPEEDS[i] if i < len(SPEEDS) else None
            self._play_mark = time.monotonic() if self.speed is not None else None
        if self.speed is not None:
            self._ticker.start()

    def on_click(self, col, row):
        if self.search.open or self.picker.open:
            return False
        return super().on_click(col, row)

    def on_wheel(self, direction, col, row):
        answer = super().on_wheel(direction, col, row)
        if answer is not NotImplemented:
            return answer
        if self.picker.open:
            self.picker.move(-direction)
            self.set_culture(self.picker.value)
            return True
        self.minutes += self.scroll_step * direction
        return True

    def on_action(self, key):
        if super().on_action(key):
            return True
        cam = self.camera
        key = PAN_KEYS.get(key, key)
        if key in ("w", "a", "s", "d"):
            horizontal, vertical = {"w": (0, 1), "a": (-1, 0),
                                    "s": (0, -1), "d": (1, 0)}[key]
            changed = cam.pan(horizontal, vertical)
        elif key in ("+", "="):
            changed = cam.zoom(1.0 / ZOOM_STEP)
        elif key == "-":
            changed = cam.zoom(ZOOM_STEP)
        elif key == "f":
            cam.figures = (cam.figures + 2) % 3   # 2 → 1 → 0 → 2
            return True
        elif key == "m":
            from datetime import timezone
            scene = Scene(self.moment().astimezone(timezone.utc), self.lat, self.lng)
            if not scene.moon_up:
                return False
            changed = cam.fly_to(scene.moon_az, max(cam.alt, min(60.0, scene.moon_alt)))
        elif key in "12345678" and key:
            changed = cam.fly_to((int(key) - 1) * 45.0, cam.alt if cam.alt < 75.0 else 20.0)
        elif key == "9":
            changed = cam.fly_to(cam.az, 90.0)
        else:
            return False
        if changed:
            self._ticker.start()
        return changed

    def on_drag(self, dcol, drow, done):
        if self.picker.open or self.menu_open:
            return False
        if done:
            moved = self.camera.release()
            if self.camera.moving():
                self._ticker.start()
            return moved
        return self.camera.drag(dcol, drow)

    def stop(self):
        super().stop()
        with self._clock_lock:
            self.speed = None
        self.camera._coast = self.camera._settle = None
        self.camera._fly = self.camera._pan = self.camera._zoom = None


def place_name(lat, lng, label="", lang="en"):
    """The place for the status line: *label*, the geocoder's for a place
    named with --location, else the (cached) reverse geocoder's, else the
    coordinates."""
    from linecast._geocode import place_label
    return place_label(lat, lng, label, lang).split(",")[0].strip() or f"{lat:.2f},{lng:.2f}"
