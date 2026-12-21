"""Application configuration loaded from environment variables."""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

from app.core.exceptions import ConfigurationError

VALID_LOG_LEVELS = frozenset({"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"})
PROJECT_ROOT = Path(__file__).resolve().parents[3]


@dataclass(frozen=True)
class Settings:
    """Immutable runtime settings for the platform."""

    app_name: str
    environment: str
    log_level: str
    data_dir: Path
    raw_data_dir: Path
    processed_data_dir: Path


def load_settings() -> Settings:
    """Load and validate application settings from environment variables.

    Returns:
        An immutable Settings instance with resolved project paths.

    Raises:
        ConfigurationError: If BI_LOG_LEVEL is not a valid logging level name.
    """
    raw_log_level = os.getenv("BI_LOG_LEVEL", "INFO").upper()
    if raw_log_level not in VALID_LOG_LEVELS:
        valid = ", ".join(sorted(VALID_LOG_LEVELS))
        raise ConfigurationError(
            f"Invalid BI_LOG_LEVEL '{raw_log_level}'. Expected one of: {valid}."
        )

    data_dir_env = os.getenv("BI_DATA_DIR")
    data_dir = Path(data_dir_env) if data_dir_env else PROJECT_ROOT / "data"

    return Settings(
        app_name=os.getenv("BI_APP_NAME", "AI Business Intelligence Platform"),
        environment=os.getenv("BI_ENV", "development"),
        log_level=raw_log_level,
        data_dir=data_dir,
        raw_data_dir=data_dir / "raw",
        processed_data_dir=data_dir / "processed",
    )
