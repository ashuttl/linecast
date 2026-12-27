"""Whose list of trusted roots a connection is checked against."""

import sys
import types

import pytest

from linecast import _http


@pytest.fixture
def injected(monkeypatch):
    """A stand-in for truststore; the list grows by one for each time it
    is put in place."""
    calls = []
    fake = types.SimpleNamespace(inject_into_ssl=lambda: calls.append(True))
    monkeypatch.setitem(sys.modules, "truststore", fake)
    monkeypatch.setattr(_http, "_os_certificates_asked", False)
    monkeypatch.setattr(_http._local, "conns", {}, raising=False)
    monkeypatch.delenv("SSL_CERT_FILE", raising=False)
    monkeypatch.delenv("SSL_CERT_DIR", raising=False)
    return calls


@pytest.mark.parametrize("platform, times", [("darwin", 1), ("win32", 1), ("linux", 0)])
def test_the_os_is_asked_once_where_pythons_list_falls_short(
        injected, monkeypatch, platform, times):
    monkeypatch.setattr(_http, "sys", types.SimpleNamespace(platform=platform))
    _http._connection(("https", "a.example", None), 1)
    _http._connection(("https", "b.example", None), 1)
    assert len(injected) == times


def test_plain_http_does_not_ask(injected, monkeypatch):
    monkeypatch.setattr(_http, "sys", types.SimpleNamespace(platform="darwin"))
    _http._connection(("http", "a.example", None), 1)
    assert injected == []


@pytest.mark.parametrize("name", ["SSL_CERT_FILE", "SSL_CERT_DIR"])
def test_a_list_the_user_names_comes_first_on_macos(injected, monkeypatch, tmp_path, name):
    monkeypatch.setattr(_http, "sys", types.SimpleNamespace(platform="darwin"))
    monkeypatch.setenv(name, str(tmp_path))
    _http._use_os_certificates()
    assert injected == []


def test_without_truststore_pythons_own_list_stands(injected, monkeypatch):
    monkeypatch.setattr(_http, "sys", types.SimpleNamespace(platform="darwin"))
    monkeypatch.setitem(sys.modules, "truststore", None)    # import raises
    _http._use_os_certificates()
    assert injected == []
