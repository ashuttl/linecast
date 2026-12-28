"""Tests for read_key's text-entry mode and the new key bindings.

No terminal needed: bytes are written to an os.pipe() and the read end
is handed to read_key, exactly as cbreak stdin would deliver them.
"""

import os
import sys
import time

import pytest

from linecast.terminal.keys import read_key
from conftest import SRC


@pytest.fixture
def pipe():
    from linecast.terminal import term as _term
    r, w = os.pipe()
    yield r, w
    _term._pending.clear()    # a byte put back must not reach the next test
    for fd in (r, w):
        try:
            os.close(fd)
        except OSError:
            pass


def _key(pipe, data, text=False):
    r, w = pipe
    os.write(w, data)
    return read_key(r, text=text)


class TestAdvertisedKeys:
    """Every key a help panel lists reaches the view. read_key returns
    None for a letter it does not know, so a key a view handles and the
    help lists is still dead until it is decoded here too."""

    GESTURES = {"wheel", "hover", "click", "drag", "space", "enter", "←→", "←↓↑→"}
    PAGING = {"PgUp": b"\033[5~", "PgDn": b"\033[6~", "Home": b"\033[H", "End": b"\033[F",
              "^U": b"\x15", "^D": b"\x04"}

    def _marks(self):
        from linecast.maps.ui import HELP_KEYS
        from linecast.terminal.help import CONTROLS
        marks = [mark for rows in CONTROLS.values() for mark, _ in rows]
        marks += [entry[0] for entry in HELP_KEYS if entry]
        return marks + ["p", "/"]   # the location menu

    def test_every_listed_key_decodes(self, pipe):
        dead = []
        for mark in self._marks():
            for part in mark.replace(" / ", " ").split():
                if part in self.GESTURES:
                    continue
                keys = ([self.PAGING[part]] if part in self.PAGING else
                        [key.encode() for key in ("12345678" if part == "1–8" else part)])
                for key in keys:
                    if _key(pipe, key) is None:
                        dead.append(f"{key} (listed as {mark!r})")
        assert not dead, "listed in help but never decoded: " + ", ".join(dead)


class TestTextMode:
    def test_ascii_char(self, pipe):
        assert _key(pipe, b"a", text=True) == "char:a"

    def test_uppercase_and_punctuation(self, pipe):
        assert _key(pipe, b"Q", text=True) == "char:Q"  # not 'quit'
        os.write(pipe[1], b"/")
        assert read_key(pipe[0], text=True) == "char:/"  # not 'key:/'

    def test_space_is_a_char_not_reset(self, pipe):
        assert _key(pipe, b" ", text=True) == "char: "

    def test_utf8_two_byte(self, pipe):
        assert _key(pipe, "é".encode(), text=True) == "char:é"

    def test_utf8_three_byte(self, pipe):
        assert _key(pipe, "東".encode(), text=True) == "char:東"

    def test_utf8_four_byte(self, pipe):
        # U+1F30D; width handling is the renderer's problem, capture works
        assert _key(pipe, "🌍".encode(), text=True) == "char:🌍"

    def test_backspace_both_encodings(self, pipe):
        assert _key(pipe, b"\x7f", text=True) == "key:backspace"
        os.write(pipe[1], b"\x08")
        assert read_key(pipe[0], text=True) == "key:backspace"

    def test_ctrl_u_kills_line(self, pipe):
        assert _key(pipe, b"\x15", text=True) == "key:kill"

    def test_enter(self, pipe):
        assert _key(pipe, b"\r", text=True) == "key:enter"

    def test_ctrl_c_quits_while_typing(self, pipe):
        # Windows delivers Ctrl-C as ETX; a text field must not eat it
        assert _key(pipe, b"\x03", text=True) == "quit"
        assert _key(pipe, b"\x03") == "quit"

    def test_other_control_bytes_dropped(self, pipe):
        assert _key(pipe, b"\x01", text=True) is None  # ctrl-A

    def test_stray_continuation_byte_dropped(self, pipe):
        # a continuation byte with no lead is invalid UTF-8
        assert _key(pipe, b"\x80", text=True) is None

    def test_truncated_utf8_dropped(self, pipe):
        # lead byte promising 2 more bytes, only lead arrives ->
        # the 50 ms continuation read times out and the key is dropped
        assert _key(pipe, b"\xe6", text=True) is None

    def test_arrows_still_navigate_while_typing(self, pipe):
        assert _key(pipe, b"\033[A", text=True) == "up"
        os.write(pipe[1], b"\033[B")
        assert read_key(pipe[0], text=True) == "down"

    def test_mouse_still_decodes_while_typing(self, pipe):
        assert _key(pipe, b"\033[<0;12;7M", text=True) == \
            ("mouse", 0, 12, 7, False)


class TestNewBindings:
    @pytest.mark.parametrize('key', 'wasdWASDpPlLfF')
    def test_a_letter_needs_no_shift_and_minds_no_caps_lock(self, pipe, key):
        assert _key(pipe, key.encode()) == 'key:' + key.lower()
        assert _key(pipe, key.encode(), text=True) == 'char:' + key

    def test_moon_shortcut_and_question_mark(self, pipe):
        assert _key(pipe, b'm') == 'key:m'
        assert _key(pipe, b'M') == 'key:m'
        assert _key(pipe, b'?') == 'key:?'
        assert _key(pipe, b'?', text=True) == 'char:?'

    def test_new_maps_keys(self, pipe):
        for data, action in ((b"v", "key:v"), (b"V", "key:v"),
                             (b"p", "key:p"), (b"P", "key:p"),
                             (b"d", "key:d"), (b"D", "key:d"),
                             (b"l", "key:l"), (b"L", "key:l"),
                             (b"r", "key:r"), (b"R", "key:r"),
                             (b"/", "key:/"), (b"?", "key:?")):
            os.write(pipe[1], data)
            assert read_key(pipe[0]) == action

    def test_existing_bindings_untouched(self, pipe):
        for data, action in ((b"q", "quit"), (b"o", "open"),
                             (b" ", "space"), (b"+", "key:+"),
                             (b"t", "key:t"), (b"s", "key:s"),
                             (b"\r", "key:enter")):
            os.write(pipe[1], data)
            assert read_key(pipe[0]) == action

    def test_unbound_printables_still_dropped(self, pipe):
        # letters outside the whitelist return None with text off —
        # the pre-existing contract other commands rely on
        for data in (b"z", b"x", b"."):
            os.write(pipe[1], data)
            assert read_key(pipe[0]) is None


class TestEscapeThenASequence:
    """Esc, and the next sequence arriving within the wait for its second
    byte: a mouse report while the pointer moves, an arrow."""

    def test_a_mouse_report_after_esc_is_still_a_mouse_report(self, pipe):
        r, _w = pipe
        # was: escape, then [<35;12;5M read as keys 3, 5, 1, 2, 5, m
        assert _key(pipe, b"\033\033[<35;12;5M") == "escape"
        assert read_key(r) == ("mouse", 35, 12, 5, False)

    def test_an_arrow_after_esc_is_not_lost(self, pipe):
        r, _w = pipe
        assert _key(pipe, b"\033\033[A") == "escape"
        assert read_key(r) == "up"

    def test_two_escs_are_two(self, pipe):
        r, _w = pipe
        assert _key(pipe, b"\033\033") == "escape"
        assert read_key(r) == "escape"

    def test_a_sequence_cut_short_keeps_the_next_whole(self, pipe):
        r, _w = pipe
        assert _key(pipe, b"\033[<35;1\033[<35;12;5M") is None
        assert read_key(r) == ("mouse", 35, 12, 5, False)

    @pytest.mark.skipif(sys.platform == "win32", reason="POSIX wait")
    def test_a_byte_put_back_wakes_the_loop(self, pipe):
        from linecast.terminal import term as _term
        r, _w = pipe
        term = _term.LiveTerminal(r)
        _term.unread(b"\033")
        assert term.wait(0) == "input"
        assert _term.wait_readable(r, 0)


class TestNonLatinLayouts:
    """Outside a text field, a letter from a non-Latin layout acts as the
    Latin key it sits on."""

    @pytest.fixture(autouse=True)
    def english_locale(self, monkeypatch):
        for var in ("LANGUAGE", "LC_ALL", "LC_MESSAGES"):
            monkeypatch.delenv(var, raising=False)
        monkeypatch.setenv("LANG", "en_US.UTF-8")

    @pytest.mark.parametrize("ch, action", [
        ("ض", "quit"),       # Persian and Arabic, on q
        ("م", "key:l"),      # Persian, on l
        ("ر", "key:v"),      # Persian, on v
        ("ف", "key:t"),      # Persian, on t
        ("۲", "key:2"),      # Persian digit, on 2
        ("؟", "key:?"),      # Persian, shifted /
        ("й", "quit"),       # Russian and Ukrainian, on q
        ("д", "key:l"),      # Russian, on l
        ("т", "reset"),      # Russian, on n
        ("ς", "key:w"),      # Greek final sigma, on w
        ("ρ", "key:r"),      # Greek, on r
        ("ר", "key:r"),      # Hebrew, on r
        ("ה", "key:v"),      # Hebrew, on v
        ("ㅂ", "quit"),      # Korean Dubeolsik, on q
        ("ๆ", "quit"),       # Thai Kedmanee, on q
        ("ქ", "quit"),       # Georgian, on q
        ("ճ", "quit"),       # Armenian, on q
    ])
    def test_letters_act_as_their_latin_key(self, pipe, ch, action):
        assert _key(pipe, ch.encode()) == action

    @pytest.mark.parametrize("ch, action", [
        ("Й", "quit"),       # Russian shifted q
        ("Ц", "key:w"),      # Russian shifted w
        ("Ы", "key:s"),      # Russian shifted s
        ("\u064b", "key:w"),  # Arabic fathatan, shifted w
        ("ㅃ", "quit"),      # Korean shifted q
    ])
    def test_shifted_positions(self, pipe, ch, action):
        assert _key(pipe, ch.encode()) == action

    def test_unbound_and_unknown_characters_still_dropped(self, pipe):
        for ch in ("ק", "é", "東", "🌍"):  # Hebrew e; no layout here has the others
            os.write(pipe[1], ch.encode())
            assert read_key(pipe[0]) is None

    def test_broken_utf8_dropped(self, pipe):
        assert _key(pipe, b"\x80") is None
        assert _key(pipe, b"\xd8") is None  # lead byte, continuation never comes

    def test_the_locale_settles_a_conflict(self, pipe, monkeypatch):
        # Russian puts т on n, Serbian on t; ظ is / in Arabic, z in Persian
        assert _key(pipe, "ظ".encode()) == "key:/"
        monkeypatch.setenv("LANG", "sr_RS.UTF-8")
        assert _key(pipe, "т".encode()) == "key:t"
        monkeypatch.setenv("LANG", "fa_IR.UTF-8")
        assert _key(pipe, "ظ".encode()) is None  # z, unbound

    def test_text_mode_keeps_the_characters(self, pipe):
        assert _key(pipe, "ض".encode(), text=True) == "char:ض"
        for ch in "تهران":
            os.write(pipe[1], ch.encode())
            assert read_key(pipe[0], text=True) == "char:" + ch


class TestNudge:
    """_live.nudge repaints a running live loop and is a no-op otherwise."""

    def test_wakes_the_terminal_only_while_a_loop_runs(self, monkeypatch):
        """nudge() reaches whichever wakeup the platform layer installed."""
        from linecast.terminal import live as _live
        from linecast.terminal import term as _term
        woken = []

        class FakeTerminal:
            def wake(self):
                woken.append(True)

        monkeypatch.setattr(_term, "_current", None)
        _live.nudge()
        assert woken == []
        monkeypatch.setattr(_term, "_current", FakeTerminal())
        _live.nudge()
        assert woken == [True]

    @pytest.mark.skipif(sys.platform == "win32",
                        reason="SIGWINCH is the POSIX wakeup; Windows polls")
    def test_sigwinch_still_feeds_the_posix_wakeup(self):
        """A resize signal reaches the loop's wait as a repaint."""
        import signal
        from linecast.terminal import term as _term
        r, w = os.pipe()
        term = _term.LiveTerminal(r)
        term.install()
        try:
            os.kill(os.getpid(), signal.SIGWINCH)
            assert term.wait(0.5) == "wake"
            # and with nothing pending it times out rather than spinning
            assert term.wait(0.05) == "timeout"
        finally:
            term.close()
            os.close(r)
            os.close(w)

    @pytest.mark.skipif(sys.platform == "win32", reason="the self-pipe is POSIX")
    def test_a_nudge_racing_the_end_of_the_loop_finishes_first(self, monkeypatch):
        """A fetch that lands as the loop ends nudges from its own thread.
        Its write must not meet a pipe closed under it, a descriptor
        number some file has just been given, or the None close() leaves
        (os.write(None) raised in the worker)."""
        import threading
        import types
        from linecast.terminal import term as _term
        r, w = os.pipe()
        term = _term.LiveTerminal(r)
        term.install()
        wake_w = term._wake_w
        events = []
        in_write = threading.Event()

        def write(fd, data):
            if fd == wake_w:
                in_write.set()
                time.sleep(0.2)   # close() is called meanwhile
                events.append("write")
            return os.write(fd, data)

        def close(fd):
            if fd == wake_w:
                events.append("close")
            return os.close(fd)

        names = {name: getattr(os, name) for name in dir(os) if not name.startswith("__")}
        monkeypatch.setattr(_term, "os", types.SimpleNamespace(
            **{**names, "write": write, "close": close}))
        errors = []

        def nudge():
            try:
                term.wake()
            except Exception as exc:
                errors.append(exc)
        worker = threading.Thread(target=nudge)
        worker.start()
        try:
            assert in_write.wait(2)
            term.close()
        finally:
            worker.join(2)
            os.close(r)
            os.close(w)
        assert errors == []
        assert events == ["write", "close"]
        term.wake()   # and after the end, a nudge is nothing

    def test_radar_frames_nudge_is_the_live_one(self):
        from linecast.terminal import live as _live
        from linecast.radar import frames
        assert frames._nudge is _live.nudge


_LOOP_EXIT_CHILD = """
import json, os, signal, sys, tempfile
from linecast.terminal import live as _live
hits = []
def mine(*_):
    hits.append(1)
signal.signal(signal.SIGWINCH, mine)
_live.live_loop(lambda offset_minutes=0, **kw: ".", interval=5)
# the pipe's descriptor numbers are free again: the next two opens take
# them, as a cache file written by a late worker would
files = [open(os.path.join(os.environ["T"], name), "wb") for name in ("a", "b")]
_live.nudge()                             # a worker landing after the loop
os.kill(os.getpid(), signal.SIGWINCH)     # and a resize, for good measure
restored = signal.getsignal(signal.SIGWINCH) is mine
for f in files:
    f.close()
sizes = [os.path.getsize(f.name) for f in files]
print(json.dumps({"restored": restored, "hits": len(hits),
                  "running": _live._running, "sizes": sizes}),
      file=sys.stderr)
"""


@pytest.mark.skipif(not hasattr(os, "openpty"), reason="needs a pty")
def test_loop_exit_puts_the_sigwinch_handler_back(tmp_path):
    """After live_loop returns, nudge() is a no-op, the handler installed
    before the loop is back, and nothing is written into whatever file
    now holds the wake pipe's descriptor numbers."""
    import json
    import select
    import subprocess
    import time
    master, slave = os.openpty()
    env = dict(os.environ, LINECAST_THEME="off", LINECAST_THEME_POLL="0",
               LINECAST_THEME_WATCH="", PYTHONPATH=SRC, T=str(tmp_path))
    proc = subprocess.Popen([sys.executable, "-c", _LOOP_EXIT_CHILD],
                            stdin=slave, stdout=slave, stderr=subprocess.PIPE,
                            env=env, close_fds=True)
    os.close(slave)
    seen = b""
    deadline = time.monotonic() + 15
    try:
        while time.monotonic() < deadline and proc.poll() is None:
            ready, _, _ = select.select([master], [], [], 0.1)
            if master in ready:
                try:
                    seen += os.read(master, 65536)
                except OSError:
                    break
            if b"\x1b[?1049h" in seen and b"." in seen:
                os.write(master, b"q")   # the loop is up: quit it
                seen = b""
        err = proc.communicate(timeout=5)[1]
    finally:
        if proc.poll() is None:
            proc.kill()
        os.close(master)
    result = json.loads(err.decode().strip().splitlines()[-1])
    assert result == {"restored": True, "hits": 1, "running": False,
                      "sizes": [0, 0]}, err


_SUSPEND_CHILD = """
import json, os, signal, sys, termios
from linecast.terminal import live as _live
real_raise, stops = signal.raise_signal, []
def stop_here(sig):
    if sig != signal.SIGTSTP:
        return real_raise(sig)
    # where the process would stop: the terminal as the shell gets it
    stops.append(bool(termios.tcgetattr(0)[3] & termios.ICANON))
    os.write(1, b"<stopped>")
signal.raise_signal = stop_here
_live.live_loop(lambda offset_minutes=0, **kw: "frame", interval=5, mouse=True)
print(json.dumps({"stops": stops}), file=sys.stderr)
"""


@pytest.mark.skipif(not hasattr(os, "openpty"), reason="needs a pty")
def test_ctrl_z_hands_the_terminal_back_before_stopping():
    """Ctrl-Z leaves the alternate screen, turns mouse reporting off and
    puts the terminal's own settings back before the process stops, and
    on resume takes the terminal again and repaints."""
    import json
    import select
    import signal
    import subprocess
    import time
    master, slave = os.openpty()
    env = dict(os.environ, LINECAST_THEME="off", LINECAST_THEME_POLL="0",
               LINECAST_THEME_WATCH="", LINECAST_FRAME_SYNC="0", PYTHONPATH=SRC)
    proc = subprocess.Popen([sys.executable, "-c", _SUSPEND_CHILD],
                            stdin=slave, stdout=slave, stderr=subprocess.PIPE,
                            env=env, close_fds=True)
    os.close(slave)
    seen, sent = b"", []
    deadline = time.monotonic() + 15
    try:
        while time.monotonic() < deadline and proc.poll() is None:
            ready, _, _ = select.select([master], [], [], 0.1)
            if master in ready:
                try:
                    seen += os.read(master, 65536)
                except OSError:
                    break
            if not sent and b"frame" in seen:
                os.kill(proc.pid, signal.SIGTSTP)       # ctrl-Z
                sent.append("tstp")
            elif sent == ["tstp"] and b"frame" in seen.split(b"<stopped>", 1)[-1] \
                    and b"<stopped>" in seen:
                os.write(master, b"q")                   # repainted: quit
                sent.append("q")
        err = proc.communicate(timeout=5)[1]
    finally:
        if proc.poll() is None:
            proc.kill()
        os.close(master)
    before, _, after = seen.partition(b"<stopped>")
    # handed back before the stop: main screen, no mouse, cursor shown
    assert before.rfind(b"\033[?1049l") > before.rfind(b"\033[?1049h") >= 0
    assert b"\033[?1003l" in before.split(b"frame")[-1]
    # taken again after it, and the frame drawn whole
    assert after.find(b"\033[?1049h") < after.find(b"frame")
    assert b"\033[?1003h" in after
    result = json.loads(err.decode().strip().splitlines()[-1])
    assert result["stops"] == [True], err      # cooked while stopped

