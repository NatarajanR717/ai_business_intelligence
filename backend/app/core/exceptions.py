"""Custom exception hierarchy for the AI Business Intelligence Platform."""


class BIPlatformError(Exception):
    """Base exception for all domain-specific errors in the platform."""


class ConfigurationError(BIPlatformError):
    """Raised when application configuration is missing or invalid."""
