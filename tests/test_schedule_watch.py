"""scripts/schedule_watch.sh, run against a stand-in for gh: it fails
when a scheduled workflow has not run for longer than it should."""

import os
import shutil
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "schedule_watch.sh"

pytestmark = [
    pytest.mark.skipif(
        sys.platform == "win32" or shutil.which("sh") is None or shutil.which("jq") is None,
        reason="a POSIX shell script, and jq"),
    pytest.mark.skipif("a_year_ahead" in sys.modules, reason="jq keeps the real time"),
]

# `gh run list --workflow NAME ...` prints what the test put in NAME.
FAKE_GH = """#!/bin/sh
cat "$GH_RUNS/$4"
"""


@pytest.fixture
def watch(tmp_path):
    gh = tmp_path / "gh"
    gh.write_text(FAKE_GH)
    gh.chmod(0o755)

    def go(**days_ago):
        for name, days in days_ago.items():
            when = "" if days is None else (
                datetime.now(timezone.utc) - timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")
            (tmp_path / f"{name}.yml").write_text(f"{when}\n")
        env = dict(os.environ, PATH=f"{tmp_path}{os.pathsep}{os.environ['PATH']}",
                   GH_RUNS=str(tmp_path))
        return subprocess.run(["sh", str(SCRIPT), "live.yml", "3", "editions.yml", "15"],
                              env=env, capture_output=True, text=True)

    return go


def test_schedules_that_run_pass(watch):
    done = watch(live=1, editions=8)
    assert done.returncode == 0, done.stdout + done.stderr
    assert "::error" not in done.stdout


def test_one_that_has_stopped_fails_and_is_named(watch):
    done = watch(live=4, editions=8)
    assert done.returncode == 1
    assert "live.yml last ran on schedule" in done.stdout.split("::error", 1)[1]
    assert done.stdout.count("::error") == 1


def test_one_that_never_ran_fails(watch):
    done = watch(live=1, editions=None)
    assert done.returncode == 1
    assert "editions.yml has no scheduled run" in done.stdout
