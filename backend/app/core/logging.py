"""Logging configuration for the AI Business Intelligence Platform."""

from __future__ import annotations

import logging
import sys

DEFAULT_LOG_FORMAT = "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"


def setup_logging(level: str = "INFO") -> logging.Logger:
    """Configure and return the platform logger under the 'app' namespace.

    Clears existing handlers so calling this function multiple times will not
    emit duplicate log lines.

    Args:
        level: Standard Python logging level name (e.g., 'DEBUG', 'INFO').

    Returns:
        The configured 'app' logger instance.

    Raises:
        ValueError: If the provided level is not a valid logging level name.
    """
    numeric_level = getattr(logging, level.upper(), None)
    if not isinstance(numeric_level, int):
        raise ValueError(f"Unsupported logging level: {level!r}")

    logger = logging.getLogger("app")
    logger.setLevel(numeric_level)
    logger.handlers.clear()

    handler = logging.StreamHandler(stream=sys.stdout)
    handler.setFormatter(logging.Formatter(DEFAULT_LOG_FORMAT))
    logger.addHandler(handler)
    logger.propagate = False

    return logger
