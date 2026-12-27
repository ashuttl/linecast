"""Linecast — terminal weather, solar arc, and tide visualizations."""


def __getattr__(name):
    # importlib.metadata costs ~20ms at import, paid by every command;
    # nothing needs the version string before the first HTTP request,
    # so it resolves on first touch instead.  Modules that want the
    # agent string should call user_agent() at request time rather
    # than `from linecast import USER_AGENT`, which resolves it at
    # import anyway.
    if name in ("__version__", "USER_AGENT"):
        try:
            from importlib.metadata import version
            v = version("linecast")
        except Exception:
            v = "dev"
        globals()["__version__"] = v
        # The contact URL is part of the agent because FOSSGIS and
        # Nominatim ask for a client that can be reached, and a bare
        # "linecast/1.17.0" is not enough. Every host sees the same
        # string, so there is one place to change it.
        globals()["USER_AGENT"] = (
            f"linecast/{v} (+https://github.com/ashuttl/linecast)")
        return globals()[name]
    raise AttributeError(name)


def user_agent():
    """The User-Agent header value, resolved on first call and cached."""
    return globals().get("USER_AGENT") or __getattr__("USER_AGENT")


def _use_utf8():
    """Keep output UTF-8, whatever the locale says.

    A redirected stdout on Windows gets the locale encoding — usually
    cp1252 — and braille, box drawing and Nerd Font glyphs are not in it,
    so `weather --print > out.txt` or piping to another command dies with
    UnicodeEncodeError.  Elsewhere Python only strays from UTF-8 when
    asked to, by PYTHONIOENCODING or a legacy locale such as
    de_DE.ISO-8859-1, usually on a terminal that is UTF-8 all the same;
    nothing linecast draws survives those encodings, and JSON is UTF-8.
    """
    import sys
    for stream in (sys.stdout, sys.stderr):
        try:
            if (stream.encoding or "").lower().replace("-", "") != "utf8":
                stream.reconfigure(encoding="utf-8")
        except Exception:
            pass  # replaced or non-reconfigurable stream: leave it alone


_use_utf8()
