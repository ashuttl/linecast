"""Every module that talks to a provider is in the live check.

A provider added without a live test is one whose failure nobody hears
of. This reads the source for modules that name a network address and
asks that each has a test in test_live_providers.py."""

import ast
import re
from pathlib import Path

import test_live_providers as live
from linecast.weather.alert_feeds import ALERT_FEEDS

SRC = Path(__file__).resolve().parent.parent / "src" / "linecast"
_ADDRESS = re.compile(r"(?:https?|ftp)://[\w-]+(?:\.[\w-]+)+")

# Modules that name an address and ask nothing of it.
LINKS_ONLY = {
    "__init__": "the project's page, in the user agent",
    "astro.calendars.pacific": "the source of the printed calendars",
    "weather.alert_feeds": "the roots doctor probes",
}


def _module(path):
    name = ".".join(path.relative_to(SRC).with_suffix("").parts)
    return name.removesuffix(".__init__")


def _names_an_address(path):
    """Whether a string of the module's code, not a docstring, holds one."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    prose = {id(node.value) for node in ast.walk(tree) if isinstance(node, ast.Expr)}
    return any(isinstance(node, ast.Constant) and isinstance(node.value, str)
               and id(node) not in prose and _ADDRESS.search(node.value)
               for node in ast.walk(tree))


def _asking():
    return {_module(p) for p in SRC.rglob("*.py") if _names_an_address(p)}


def test_every_provider_has_a_live_test():
    feeds = {f"weather.alert_feeds.{feed.module}" for feed in ALERT_FEEDS.values()}
    unchecked = _asking() - feeds - set(LINKS_ONLY) - set(live.CHECKED)
    assert not unchecked, (
        f"{sorted(unchecked)}: add a test to test_live_providers.py that asks the "
        "provider, and whether its answer is current, and name it in CHECKED")


def test_every_alert_service_has_a_live_test():
    asked = {ALERT_FEEDS[country].module for country, _point, _name in live.ALERT_FEEDS}
    assert {feed.module for feed in ALERT_FEEDS.values()} == asked


def test_the_lists_are_true():
    assert set(live.CHECKED) | set(LINKS_ONLY) <= _asking()
    for module, tests in live.CHECKED.items():
        for name in tests:
            assert callable(getattr(live, name, None)), f"{module}: no test {name}"
