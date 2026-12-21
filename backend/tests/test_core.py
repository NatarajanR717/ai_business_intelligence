"""Unit tests for core configuration, exceptions, and logging."""

from __future__ import annotations

import logging
from dataclasses import FrozenInstanceError
from pathlib import Path

import pytest

from app.core.config import PROJECT_ROOT, Settings, load_settings
from app.core.exceptions import BIPlatformError, ConfigurationError
from app.core.logging import setup_logging


def test_load_settings_returns_defaults(monkeypatch: pytest.MonkeyPatch) -> None:
    """Default settings should resolve under the repository data directory."""
    monkeypatch.delenv("BI_APP_NAME", raising=False)
    monkeypatch.delenv("BI_ENV", raising=False)
    monkeypatch.delenv("BI_LOG_LEVEL", raising=False)
    monkeypatch.delenv("BI_DATA_DIR", raising=False)

    settings = load_settings()

    assert isinstance(settings, Settings)
    assert settings.app_name == "AI Business Intelligence Platform"
    assert settings.environment == "development"
    assert settings.log_level == "INFO"
    assert settings.data_dir == PROJECT_ROOT / "data"
    assert settings.raw_data_dir == PROJECT_ROOT / "data" / "raw"
    assert settings.processed_data_dir == PROJECT_ROOT / "data" / "processed"


def test_load_settings_reads_env_overrides(
    monkeypatch: pytest.MonkeyPatch, tmp_path: Path
) -> None:
    """Environment variables should override default settings values."""
    monkeypatch.setenv("BI_APP_NAME", "Custom BI")
    monkeypatch.setenv("BI_ENV", "testing")
    monkeypatch.setenv("BI_LOG_LEVEL", "debug")
    monkeypatch.setenv("BI_DATA_DIR", str(tmp_path))

    settings = load_settings()

    assert settings.app_name == "Custom BI"
    assert settings.environment == "testing"
    assert settings.log_level == "DEBUG"
    assert settings.data_dir == tmp_path
    assert settings.raw_data_dir == tmp_path / "raw"


def test_load_settings_rejects_invalid_log_level(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """An unrecognized BI_LOG_LEVEL should raise ConfigurationError."""
    monkeypatch.setenv("BI_LOG_LEVEL", "VERBOSE")

    with pytest.raises(ConfigurationError, match="VERBOSE"):
        load_settings()


def test_configuration_error_inherits_base_exception() -> None:
    """Custom errors should inherit from BIPlatformError for unified handling."""
    error = ConfigurationError("bad config")
    assert isinstance(error, BIPlatformError)
    assert isinstance(error, Exception)


def test_settings_is_immutable() -> None:
    """Frozen dataclass settings must reject accidental mutation."""
    settings = load_settings()
    with pytest.raises(FrozenInstanceError):
        settings.log_level = "ERROR"  # type: ignore[misc]


def test_setup_logging_formats_output_without_duplicate_handlers(
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Repeated setup_logging calls should keep exactly one handler."""
    setup_logging("INFO")
    logger = setup_logging("DEBUG")

    assert len(logger.handlers) == 1
    assert logger.level == logging.DEBUG

    logger.info("hello bi platform")
    captured = capsys.readouterr()

    assert "INFO" in captured.out
    assert "app" in captured.out
    assert "hello bi platform" in captured.out


def test_setup_logging_rejects_invalid_level() -> None:
    """Unsupported log levels should fail fast with ValueError."""
    with pytest.raises(ValueError, match="NOPE"):
        setup_logging("NOPE")
