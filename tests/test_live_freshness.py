"""The live check's test for a feed that is no longer written, against
captured answers. The check itself runs in test_live_providers.py."""

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from conftest import answering
from test_live_providers import WRITTEN_FEEDS, meteoalarm_stopped, newest_entry

FIXTURES = Path(__file__).parent / "fixtures"


def _load(name):
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


@pytest.mark.parametrize("provider, fixture, newest", [
    # captured in September 2026, from the file JMA stopped writing in May
    ("JMA", "jma_warning_izu.json", "2026-05-28T10:16:00+09:00"),
    ("CMA", "cma_warnings.json", None),
    ("SACHET", "sachet_alerts.json", "2035-01-01T09:00:00+05:30"),
])
def test_the_newest_entry_is_found(monkeypatch, tmp_path, provider, fixture, newest):
    data = _load(fixture)
    if provider == "CMA":
        issued = max(e["issuetime"] for e in data["data"]["page"]["list"])
        newest = issued.replace("/", "-").replace(" ", "T") + ":00+08:00"
    with answering(data):
        found = newest_entry(provider, monkeypatch, tmp_path)
    assert found.isoformat() == newest


def test_every_point_is_asked(monkeypatch, tmp_path):
    asked = []

    def answer(url):
        if url.endswith("flood_xml.json"):
            return []
        asked.append(url)
        day = 10 + len(asked)
        return {"reportDatetime": f"2026-12-{day}T09:00:00+09:00", "areaTypes": []}

    with answering(answer):
        found = newest_entry("JMA", monkeypatch, tmp_path)
    assert len(set(asked)) == len(WRITTEN_FEEDS["JMA"][3]) == 4
    assert found.day == 14


def test_a_meteoalarm_feed_that_stopped_is_told_from_a_quiet_one():
    now = datetime(2026, 12, 24, tzinfo=timezone.utc)

    def feed(*days_ago):
        return {"warnings": [{"alert": {"info": [
            {"expires": (now - timedelta(days=d)).isoformat()}]}} for d in days_ago]}

    assert meteoalarm_stopped(feed(), now) is None
    assert meteoalarm_stopped(feed(210, 6), now) is None
    assert meteoalarm_stopped(feed(210, 200), now) == now - timedelta(days=200)
