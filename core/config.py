"""TypeX configuration loader.

.config.json is the single source of truth for colours, feature flags,
dictionary paths and thresholds. Missing keys fall back to DEFAULTS so a
partially edited config file never crashes the application.
"""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path
from typing import Any

PROJECT_DIR = Path(__file__).resolve().parent.parent
CONFIG_PATH = PROJECT_DIR / "config.json"

DEFAULTS: dict[str, Any] = {
    "app": {"name": "TypeX", "title": "TypeX", "version": "0.1.0", "language": "fa"},
    "window": {
        "geometry": "850x620",
        "min_size": [700, 500],
        "theme": "clam",
        "colors": {
            "background": "#111318",
            "panel": "#191d26",
            "input": "#222733",
            "text": "#ffffff",
            "muted": "#999999",
            "accent": "#55d6a7",
            "button": "#30394a",
            "button_active": "#46536b",
        },
    },
    "features": {
        "autocorrect": True,
        "layout_detection": True,
        "spell_check": True,
        "suggestions": True,
        "rtl": True,
    },
    "paths": {
        "persian_dictionary": "dictionaries/persian.json",
        "english_dictionary": "dictionaries/english.json",
        "native_library": "build/libtypex.so",
    },
    "limits": {
        "suggestion_limit": 5,
        "autocorrect_min_ratio": 0.75,
        "short_word_autocorrect_min_length": 3,
        "suggestion_min_ratio": 0.6,
    },
    "layout_detection": {"min_word_length": 2, "preserve_whitespace": True},
}


def _deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    result = dict(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(result.get(key), dict):
            result[key] = _deep_merge(result[key], value)
        else:
            result[key] = value
    return result


@lru_cache(maxsize=8)
def load_config(path: str | Path | None = None) -> dict[str, Any]:
    """Config.json + DEFAULTS, cached. Pass a path to load another file."""
    config_path = Path(path) if path is not None else CONFIG_PATH
    if not config_path.is_absolute():
        config_path = PROJECT_DIR / config_path

    if not config_path.exists():
        return _deep_merge(DEFAULTS, {})

    with config_path.open("r", encoding="utf-8") as file:
        try:
            user_config = json.load(file)
        except json.JSONDecodeError as exc:
            raise ValueError(f"Invalid JSON in {config_path}: {exc}") from exc

    if not isinstance(user_config, dict):
        raise ValueError(f"Config must be a JSON object: {config_path}")

    return _deep_merge(DEFAULTS, user_config)


def get(section: str, key: str | None = None, default: Any = None) -> Any:
    """config.get('features', 'autocorrect') or config.get('features')."""
    data = load_config().get(section, default if key is None else {})
    if key is None:
        return data
    if isinstance(data, dict):
        return data.get(key, default)
    return default


def resolve_path(relative_or_absolute: str | Path) -> Path:
    path = Path(relative_or_absolute)
    return path if path.is_absolute() else PROJECT_DIR / path


def reset_cache() -> None:
    """Call after editing config.json at runtime."""
    load_config.cache_clear()
