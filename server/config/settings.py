"""Application configuration"""

import os


def _get_int(name: str, default: int) -> int:
    try:
        return int(os.getenv(name, default))
    except (TypeError, ValueError):
        return default


def _get_list(name: str, default: str) -> list[str]:
    raw = os.getenv(name, default)
    return [item.strip() for item in raw.split(",") if item.strip()]


# In-memory storage settings
LATEST_DATA_MAX_SIZE = _get_int("LATEST_DATA_MAX_SIZE", 100)
DASHBOARD_INITIAL_DATA_COUNT = _get_int("DASHBOARD_INITIAL_DATA_COUNT", 10)

# WebSocket settings
FLUSH_INTERVAL_SECONDS = _get_int("FLUSH_INTERVAL_SECONDS", 5)

# API settings
API_TITLE = os.getenv("API_TITLE", "Audio Analysis Platform API")
API_VERSION = os.getenv("API_VERSION", "1.0.0")
ALLOWED_ORIGINS = _get_list("ALLOWED_ORIGINS", "*")
