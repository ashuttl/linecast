"""Terminal display width of text — the single source of truth.

One rule set for how many columns a character occupies: VS16 emoji
presentation, Private Use Area glyphs (Nerd Font icons), CJK wide/full
forms, and the emoji planes.  Stdlib only, so pure-data modules (like
maps.style) can import it without dragging in the renderer.
"""

import re
import textwrap
import unicodedata

_OSC = re.compile(r'\033\][^\033]*\033\\')   # OSC sequences (hyperlinks)
_SGR = re.compile(r'\033\[[^m]*m')

_VS16 = '\ufe0f'                        # emoji presentation selector
# The emoji blocks proper.  Above them are the CJK extensions,
# which are wide because they are ideographs, not because the
# terminal draws emoji wide.
_EMOJI_PLANE = (0x1F000, 0x1FAFF)
# Format characters a terminal does draw: the soft hyphen, and the
# Arabic and Syriac signs that sit before a number.
_VISIBLE_FORMAT = frozenset('\u00ad\u0600\u0601\u0602\u0603\u0604\u0605'
                            '\u06dd\u070f\u0890\u0891\u08e2\U000110bd\U000110cd')


def char_width(ch, next_ch=""):
    """Terminal columns a single character occupies.

    Pass the following character as ``next_ch``: a VS16 selector there
    promotes its base character to emoji presentation (width 2), and the
    selector itself is width 0.
    """
    if ch == _VS16:
        return 0
    category = unicodedata.category(ch)
    if category == 'Co':
        # Private Use Area (Nerd Font icons) — single-width
        return _MEASURED.get("pua", 1)
    # Nonspacing marks ride their base's cell: a Devanagari matra above
    # or below, a virama, an anusvara, a Thai or Arabic vowel sign.
    # Spacing marks (Mc — ा, ि) keep their own cell, as wcwidth has it.
    if category in ('Mn', 'Me'):
        return 0
    if ch in '\u200b\u200c\u200d\u2060\ufeff':
        return 0        # zero-width space and joiners (ZWNJ/ZWJ in Indic text)
    if category == 'Cf' and ch not in _VISIBLE_FORMAT:
        # Format characters draw nothing: the bidi marks and isolates
        # (LRM, RLM, ALM, U+2066-2069) that OSM names carry, and that the
        # right-to-left pass (_bidi) places and then removes.
        return 0
    code = ord(ch)
    in_emoji_plane = _EMOJI_PLANE[0] <= code <= _EMOJI_PLANE[1]
    if next_ch == _VS16:
        # base + VS16 → emoji presentation → double-width.  Asked before
        # the East Asian width: the selector is what settles how the
        # terminal draws the pair, whatever the base is on its own.
        if in_emoji_plane:
            return _MEASURED.get("smp_vs16", 2)
        return _MEASURED.get("bmp_vs16", 2)
    if in_emoji_plane:
        return _MEASURED.get("smp_bare", 2)
    if unicodedata.east_asian_width(ch) in ('W', 'F'):
        return 2
    if code >= 0x1F000:
        return 2
    return 1


# Two width models exist in the wild for a conjunct and its marks.
# Adding characters up, र्षा is three columns (र, ष, ा — the virama is
# zero); terminals that group text into grapheme clusters (Ghostty and
# other mode-2027 terminals) draw the whole cluster in two cells.  The
# probe below asks the terminal which it does; until it has answered,
# characters are added up, which is what most terminals do.
_CLUSTER_CAPPED = False

# Viramas: the linkers that join two consonants into one conjunct
# cluster, for Devanagari and its relatives.
_LINKERS = frozenset(map(chr, (
    0x094D, 0x09CD, 0x0A4D, 0x0ACD, 0x0B4D, 0x0BCD, 0x0C4D, 0x0CCD,
    0x0D4D, 0x0DCA, 0x1039, 0x17D2, 0xA9C0,
)))


def set_cluster_capped(on):
    """Choose the width model; see char_widths."""
    global _CLUSTER_CAPPED
    _CLUSTER_CAPPED = bool(on)


def char_widths(text):
    """Terminal columns for each character of `text`, in order.

    By default each character is measured alone (char_width).  In the
    cluster-capped model a character that extends a grapheme cluster —
    a mark, or a consonant joined by a virama — never grows the cluster
    past two columns.
    """
    if isinstance(text, str) and text.isascii():
        # No VS16 and nothing that extends a cluster: one column each,
        # in either model.
        return [1] * len(text)
    width = char_width
    vs16 = _VS16
    # ASCII is one column; anything else is measured alone.  Only a
    # VS16 changes the width of the character before it, so those few
    # are measured again with the selector after them.
    widths = [1 if ch < '\x80' else width(ch) for ch in text]
    if isinstance(text, str):
        i = text.find(vs16, 1)
        while i > 0:
            widths[i - 1] = width(text[i - 1], vs16)
            i = text.find(vs16, i + 1)
    if not _CLUSTER_CAPPED:
        return widths
    category = unicodedata.category
    linkers = _LINKERS
    cluster = 0
    prev = ""
    for i, ch in enumerate(text):
        w = widths[i]
        # No ASCII character is a mark.
        extends = (prev in linkers
                   or ch == vs16
                   or ch >= '\x80' and category(ch) in ('Mn', 'Mc', 'Me'))
        if extends:
            w = widths[i] = min(w, max(0, 2 - cluster))
            cluster += w
        else:
            cluster = w
        prev = ch
    return widths


def cells(text, room=None):
    """*text* as the cells it fills: a list of (column, glyph) from column
    0, and the width.  A combining mark, a Thai vowel or tone mark say,
    rides in its base's cell; a wide glyph's second column is an empty
    glyph, which the caller draws as nothing, so the terminal's own
    advance fills it.  With *room*, the text stops before the first
    glyph that would pass that many columns.  The one walk every writer
    of text into cells shares, so a script is laid out the same way
    everywhere."""
    out, x, base = [], 0, None
    for ch, w in zip(text, char_widths(text)):
        if w == 0:
            if base is not None:
                col, glyph = out[base]
                out[base] = (col, glyph + ch)
            continue
        if room is not None and x + w > room:
            break
        base = len(out)
        out.append((x, ch))
        out.extend((x + k, "") for k in range(1, w))
        x += w
    return out, x


def glyphs(text):
    """*text*'s glyphs as (column, glyph, width): cells without the wide
    glyphs' empty second columns, for a caller that places a glyph at a
    time and must know how much room each takes."""
    laid, width = cells(text)
    starts = [(c, g) for c, g in laid if g]
    ends = [c for c, _g in starts[1:]] + [width]
    return [(c, g, end - c) for (c, g), end in zip(starts, ends)]


def visible_len(s):
    """Length of a string ignoring ANSI escapes, counting wide/emoji chars as 2."""
    stripped = _OSC.sub('', s)
    stripped = _SGR.sub('', stripped)
    return sum(char_widths(stripped))


def clip_styled(text, width):
    """Clip styled text to cells without counting or cutting color escapes."""
    if width <= 0:
        return ""
    parts = re.split(r'(\033\[[0-9;:]*m|\033\][^\033]*\033\\)', text)
    widths = iter(char_widths("".join(parts[::2])))
    out, used = [], 0
    for i, part in enumerate(parts):
        if i % 2:
            out.append(part)
            continue
        for ch in part:
            w = next(widths)
            if used + w > width:
                return "".join(out)
            out.append(ch)
            used += w
    return "".join(out)


# Where a line without spaces may not break (kinsoku shori): no line
# opens on closing punctuation or a small kana, and none ends on an
# opening bracket.
_NO_LINE_START = frozenset(
    "、。，．,.）)］]｝}」』】〕〉》”’！!？?：:；;・ー～…‥%％"
    "ぁぃぅぇぉっゃゅょゎァィゥェォッャュョヮヵヶ々〻")
_NO_LINE_END = frozenset("（(［[｛{「『【〔〈《“‘")


def _can_break(before, after, before_w, after_w):
    """Whether a line with no spaces may break between two characters:
    not before closing punctuation, not after an opening bracket, not
    after a digit, which keeps its counter or unit ("13時", "40度"), and
    not inside a run of narrow characters, which is a word, a number or
    a unit ("12m/s", "−2", "mm")."""
    if after in _NO_LINE_START or before in _NO_LINE_END:
        return False
    if before.isascii() and before.isdigit():
        return False
    return not (before_w == 1 and after_w == 1)


def _hangul(ch):
    """Whether *ch* is a Korean syllable or jamo: Korean spaces its
    words, and a line breaks between them."""
    return "\uac00" <= ch <= "\ud7a3" or "\u1100" <= ch <= "\u11ff" or "\u3130" <= ch <= "\u318f"


def wrap_display_width(text, width):
    """Wrap plain text to fit within a terminal display width.

    Handles CJK double-width and emoji characters correctly.  Falls back
    to ``textwrap.wrap`` when every character is a single cell.  A line
    with no space to break at breaks where the language allows: Japanese
    and Chinese punctuation stays with the text before it, and a number
    stays with its unit.
    """
    if not text:
        return [""]
    # Fast path: every char is one cell → stdlib is fine.  A hyphenated
    # word stays whole ("из-за", "ĉi-posttagmeze"), as the slow path
    # keeps it: only a space is a place to break.
    if visible_len(text) == len(text):
        return textwrap.wrap(text, width, break_on_hyphens=False) or [""]

    lines = []
    line = ""
    line_w = 0
    last_sp = -1

    widths = char_widths(text)
    line_ws = []     # the width of each character on the line
    for i, ch in enumerate(text):
        cw = widths[i]
        if ch == " " and not line and lines:
            # A break between sentences Thai spaces twice leaves no
            # space at the head of the next line
            continue
        if line_w + cw > width:
            if ch == " ":
                lines.append(line.rstrip(" "))
                line, line_w, last_sp, line_ws = "", 0, -1, []
                continue
            # A break the language allows after the last space keeps
            # more on the line than the space would: Japanese sets a
            # space only around a Latin word ("Nerd Fontのグリフ…"), and
            # breaking there would strand the word.  Only beside a wide
            # character, and not in Korean: Thai's words are not marked
            # and its lines break at their spaces, as Korean's do.
            chars, ws = line + ch, line_ws + [cw]
            later = next((k for k in range(len(line), max(last_sp, 0) + 1, -1)
                          if 2 in (ws[k - 1], ws[k]) and 0 not in (ws[k - 1], ws[k])
                          and not _hangul(chars[k - 1]) and not _hangul(chars[k])
                          and _can_break(chars[k - 1], chars[k], ws[k - 1], ws[k])),
                         None) if last_sp >= 0 else None
            if later is not None:
                lines.append(line[:later])
                line, line_ws = chars[later:], ws[later:]
                line_w = sum(line_ws)
                last_sp = line.rfind(" ")
            elif last_sp >= 0:
                lines.append(line[:last_sp].rstrip(" "))
                line = line[last_sp + 1:] + ch
                line_ws = line_ws[last_sp + 1:] + [cw]
                line_w = sum(line_ws)
                last_sp = -1
            else:
                # The latest break the line allows, with `ch` after it
                cut = next((k for k in range(len(line), 0, -1)
                            if _can_break(chars[k - 1], chars[k], ws[k - 1], ws[k])),
                           len(line))
                lines.append(line[:cut])
                line, line_ws = chars[cut:], ws[cut:]
                line_w = sum(line_ws)
                if line_w > width:
                    # Nowhere to break but mid-word: the old hard break
                    lines.append(line[:-1])
                    line, line_ws, line_w = ch, [cw], cw
            continue
        if ch == " ":
            last_sp = len(line)
        line += ch
        line_ws.append(cw)
        line_w += cw

    if line:
        lines.append(line)
    return lines or [""]


def pad(text, width, align="<", fill=" "):
    """*text* in *width* terminal columns, filled on the right ("<"), the
    left (">"), or both ("^", the odd one on the right); text already
    that wide or wider comes back as it is.  Escape sequences take no
    room.  *fill* is one column wide: a space, or the ─ of a border
    with its label centred in it."""
    room = max(0, width - visible_len(text))
    if align == ">":
        return fill * room + text
    if align == "^":
        return fill * (room // 2) + text + fill * (room - room // 2)
    return text + fill * room


def fit(text, width):
    """Plain text cut to a terminal display width, with … as the tell.

    The ellipsis is counted, so the result is never wider than ``width``:
    a line built to the last column has no cell to spare, and one column
    over is a line the terminal wraps."""
    if width <= 0:
        return ""
    widths = char_widths(text)
    if sum(widths) <= width:
        return text
    w, cut = 0, 0
    for i, cw in enumerate(widths):
        if w + cw > width - 1:  # a column held back for the ellipsis
            break
        w += cw
        cut = i + 1
    return (text[:cut] + "…") if cut else "…"


# ---------------------------------------------------------------------------
# Terminal probe
# ---------------------------------------------------------------------------

# What the terminal is asked to draw, and what each answer governs.  Rows
# are laid out from these widths, so a glyph the terminal draws wider than
# the table above expects — a variation selector it gives a cell of its
# own, an icon its font draws double-width — makes the row too long for
# the screen, and the wrap pushes every row below it down one.  Rather
# than guess at which terminal does what, ask this one.
_PROBES = (
    ("ascii", "x"),                            # the canary: one cell everywhere
    ("cluster", "र\u094dष\u093e"),   # र्षा, a conjunct and its marks
    ("bmp_vs16", "☁\ufe0f"),              # ☁️, a text emoji VS16 promotes
    ("smp_vs16", "\U0001f327\ufe0f"),          # 🌧️, the weather icons' own class
    ("smp_bare", "\U0001f311"),                # 🌑, an emoji that needs no VS16
    ("pua", "\U000f0590"),                     # a Nerd Font weather glyph
)

# The columns this terminal drew each probe in.  Empty until the probe
# runs, and left empty when it is not asked or goes unanswered, so the
# table above stands as the default.
_MEASURED = {}

_CPR = re.compile(r'\033\[(\d+);(\d+)R')
_CALIBRATED = False


def measured_widths():
    """What the terminal answered, by probe name; empty before it is asked."""
    return dict(_MEASURED)


def probe_glyphs():
    """The glyphs the probe asks about, for a report that shows them."""
    return [(name, text) for name, text in _PROBES if name != "ascii"]


def _cpr_widths(buf):
    """The probes' rendered widths from the cursor position reports so far."""
    return [int(col) - 1 for _row, col in _CPR.findall(buf)]


def state():
    """What the calibration settled, for another interpreter to take up."""
    return dict(_MEASURED), _CLUSTER_CAPPED


def adopt(settled):
    """Take up a calibration another interpreter made (maps.worker): the
    child that lays out the map's labels has no terminal to ask."""
    global _CALIBRATED
    measured, capped = settled
    _MEASURED.clear()
    _MEASURED.update(measured)
    set_cluster_capped(capped)
    _CALIBRATED = True


def calibrate_from_terminal(timeout_s=None):
    """Ask the terminal how wide it draws the glyphs linecast draws.

    Writes each probe glyph at the start of the current line, reads the
    cursor position back (CPR), and erases the line again.  The answers
    settle the conjunct-cluster model — two cells means the terminal
    groups clusters, three that it adds characters up — and the width of
    an emoji, a variation-selected emoji and a Nerd Font glyph.  A quiet
    no-op without a tty, on Windows, when the answer disagrees with the
    terminal's own ``x``, and when it does not come in time.
    """
    global _CALIBRATED
    import os
    import sys
    try:
        import termios
        import tty
    except ImportError:
        return

    if _CALIBRATED:
        return
    try:
        if not (sys.stdin.isatty() and sys.stdout.isatty()):
            return
        fd_in = sys.stdin.fileno()
        fd_out = sys.stdout.fileno()
        old_settings = termios.tcgetattr(fd_in)
    except Exception:
        return
    if str(os.environ.get("TERM", "")).strip().lower() in ("", "dumb"):
        return
    from linecast.terminal import term as _term
    if _term.answered is False:
        return   # the colour probe's cursor query went unanswered: a mute tty
    if not _term.in_foreground(fd_in):
        return
    _CALIBRATED = True

    if timeout_s is None:
        from linecast._runtime import probe_timeout_s
        # A round trip is instant on this machine and a link away over SSH.
        timeout_s = probe_timeout_s("LINECAST_WIDTH_TIMEOUT_MS", 150, ssh_ms=600)

    # The terminal's name rides along: it answers before the first cursor
    # report, or not at all, and the right-to-left pass wants to know it
    # (terminal.bidi.orders_text_itself)
    payload = _term.XTVERSION_QUERY + b"".join(
        b"\r" + text.encode() + b"\033[6n" for _name, text in _PROBES)
    widths = []
    buf = ""
    try:
        tty.setraw(fd_in)
        os.write(fd_out, payload)
        # A reply per probe; short of them, the input is flushed, since
        # an answer that came later would reach the shell.
        raw, _whole = _term.read_until_reply(fd_in, timeout_s, replies=len(_PROBES))
        buf = raw.decode("utf-8", errors="ignore")
        widths = _cpr_widths(buf)
    finally:
        if _term.note_terminal_name(buf):
            from linecast.terminal import bidi as _bidi
            _bidi.refresh_mode()
        try:
            os.write(fd_out, b"\r\033[2K")
        except OSError:
            pass
        try:
            termios.tcsetattr(fd_in, termios.TCSADRAIN, old_settings)
        except Exception:
            pass

    from linecast._log import debug_log
    answers = dict(zip((name for name, _text in _PROBES), widths))
    if not answers:
        debug_log("text width: the terminal did not answer the probe")
        return
    # A terminal that cannot place its own cursor after an "x" is telling
    # us nothing about anything harder.
    if answers.get("ascii") != 1:
        debug_log(f"text width: probe canary drew {answers.get('ascii')} cells, "
                  "not 1 — the answers are ignored")
        return

    answers.pop("ascii", None)
    cluster = answers.pop("cluster", None)
    if cluster in (2, 3):
        set_cluster_capped(cluster == 2)
    for name, width in answers.items():
        if 1 <= width <= 3:
            _MEASURED[name] = width
    drawn = ", ".join(f"{name} {width}" for name, width in answers.items())
    model = "cluster-capped" if _CLUSTER_CAPPED else "per-character"
    debug_log(f"text width: probe drew {drawn}, cluster {cluster} ({model} model)")
