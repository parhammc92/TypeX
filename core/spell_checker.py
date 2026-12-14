"""Spell checking against the local JSON dictionaries.

Dictionaries are loaded once and cached. Persian letters that are commonly
typed with an Arabic keyboard (ي, ك, ـ) are normalised before lookup.
"""

from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

from core.config import get as config_get, resolve_path

PROJECT_DIR = Path(__file__).resolve().parent.parent
PERSIAN_DICT = resolve_path(config_get("paths", "persian_dictionary"))
ENGLISH_DICT = resolve_path(config_get("paths", "english_dictionary"))

NORMALIZATION = {"ي": "ی", "ك": "ک", "ـ": ""}


def normalize_word(word: str) -> str:
    """Lowercase + unify Arabic/Persian look-alike letters."""
    return "".join(NORMALIZATION.get(char, char) for char in word.lower())


@lru_cache(maxsize=8)
def _load_cached(path: str) -> frozenset[str]:
    dict_path = Path(path)
    if not dict_path.exists():
        return frozenset()
    with dict_path.open("r", encoding="utf-8") as file:
        words = json.load(file)
    return frozenset(normalize_word(str(word)) for word in words)


def load_dictionary(path: Path) -> set[str]:
    """Public API: uncached wrapper kept for backwards compatibility."""
    return set(_load_cached(str(path)))


def dictionary_for(language: str) -> set[str]:
    if language == "persian":
        return load_dictionary(PERSIAN_DICT)
    if language == "english":
        return load_dictionary(ENGLISH_DICT)
    return set()


def check_word(word: str, language: str) -> bool:
    """True when *word* exists in the dictionary for *language*."""
    return normalize_word(word) in dictionary_for(language)


def reload_dictionaries() -> None:
    """Call after editing a dictionary file on disk."""
    _load_cached.cache_clear()
