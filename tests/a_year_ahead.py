"""A pytest plugin that runs the suite as though it were some other day.

    pip install time-machine
    PYTHONPATH=tests pytest tests -p a_year_ahead

DAYS_AHEAD in the environment says how many days on, 365 when unset.
What fails under it and passes today has a date in it that will run
out: a table that ends, a test that compares a fixture with the clock.

time-machine moves the clock but not the disk, so a file's times are
moved here, or everything kept in a cache would look a year old."""

import os
from datetime import datetime, timedelta, timezone

import time_machine

_AHEAD = timedelta(days=int(os.environ.get("DAYS_AHEAD") or 365))
# How far a file's times are moved: a hair less, as the clock is started
# a moment after it is read, and a file just written must not be from
# the future.
_FILES = _AHEAD.total_seconds() - 1 / 16
_stat, _utime = os.stat, os.utime
# the fields a stat_result takes by position, not by name
_BY_PLACE = {"st_mode", "st_ino", "st_dev", "st_nlink", "st_uid", "st_gid", "st_size"}


def _moved_stat(*args, **kwargs):
    st = _stat(*args, **kwargs)
    named = {name: getattr(st, name) for name in dir(st)
             if name.startswith("st_") and name not in _BY_PLACE}
    for name in ("st_atime", "st_mtime", "st_ctime"):
        named[name] += _FILES
        named[f"{name}_ns"] += int(_FILES * 10 ** 9)
    times = [int(named[name]) for name in ("st_atime", "st_mtime", "st_ctime")]
    return os.stat_result((*tuple(st)[:7], *times), named)


def _moved_utime(path, times=None, **kwargs):
    if times is not None:
        times = tuple(t - _FILES for t in times)
    if kwargs.get("ns") is not None:
        kwargs["ns"] = tuple(t - int(_FILES * 10 ** 9) for t in kwargs["ns"])
    return _utime(path, times, **kwargs) if times is not None else _utime(path, **kwargs)


def pytest_configure(config):
    time_machine.travel(datetime.now(timezone.utc) + _AHEAD, tick=True).start()
    os.stat, os.utime = _moved_stat, _moved_utime


def pytest_unconfigure(config):
    os.stat, os.utime = _stat, _utime
