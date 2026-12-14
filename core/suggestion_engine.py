"""Word suggestions based on difflib + prefix fallback."""

from __future__ import annotations

from difflib import SequenceMatcher, get_close_matches

from core.config import get as config_get
from core.spell_checker import (
    ENGLISH_DICT,
    PERSIAN_DICT,
    dictionary_for,
    normalize_word,
)


def similarity(first: str, second: str) -> float:
    return SequenceMatcher(
        None, normalize_word(first), normalize_word(second)
    ).ratio()


def suggest_words(word: str, language: str, limit: int = 5) -> list[str]:
    """Closest dictionary words, with a prefix-based fallback."""
    dictionary = dictionary_for(language)
    if not dictionary:
        return []

    target = normalize_word(word)
    cutoff = float(config_get("limits", "suggestion_min_ratio", 0.6))
    matches = get_close_matches(target, list(dictionary), n=limit, cutoff=cutoff)

    if len(matches) < limit:
        prefix_matches = [
            candidate
            for candidate in sorted(dictionary)
            if candidate.startswith(target) and candidate not in matches
        ]
        matches.extend(prefix_matches[: limit - len(matches)])

    return matches[:limit]


__all__ = ["suggest_words", "similarity", "PERSIAN_DICT", "ENGLISH_DICT"]
