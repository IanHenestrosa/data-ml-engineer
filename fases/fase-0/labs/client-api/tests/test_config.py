"""Pruebas de la configuración. No dependen del archivo .env."""

import pytest

from client_api.config import Config


def test_reads_api_key_from_environment(monkeypatch):
    monkeypatch.setenv("NFL_API_KEY", "test-key")

    assert Config().nfl_api_key == "test-key"


def test_missing_api_key_raises_error(monkeypatch):
    monkeypatch.delenv("NFL_API_KEY", raising=False)

    with pytest.raises(ValueError, match="NFL_API_KEY"):
        Config()


def test_empty_api_key_raises_error(monkeypatch):
    monkeypatch.setenv("NFL_API_KEY", "")

    with pytest.raises(ValueError, match="NFL_API_KEY"):
        Config()


def test_repr_does_not_expose_api_key(monkeypatch):
    monkeypatch.setenv("NFL_API_KEY", "test-key")

    assert "test-key" not in repr(Config())
