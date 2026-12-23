"""Ranged and whole reads over HTTPS, with retries, side by side."""

import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

AGENT = "linecast-web-build"


def get(url, start=None, end=None, tries=5, timeout=60):
    """The bytes at *url*, or its [start, end) range."""
    headers = {"User-Agent": AGENT}
    if start is not None:
        headers["Range"] = f"bytes={start}-{'' if end is None else end - 1}"
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(
                    urllib.request.Request(url, headers=headers), timeout=timeout) as r:
                data = r.read()
            if start is not None and end is not None and len(data) != end - start:
                raise OSError(f"short read: {len(data)} of {end - start}")
            return data
        except Exception:
            if attempt == tries - 1:
                raise
            time.sleep(1.5 ** attempt)


def each(fn, items, workers=24):
    """fn over *items* on threads, in order."""
    with ThreadPoolExecutor(workers) as pool:
        return list(pool.map(fn, items))
