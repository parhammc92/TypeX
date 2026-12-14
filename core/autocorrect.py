"""Conservative autocorrect: only replace a word when the suggestion is
actually close to what the user typed. A tiny dictionary otherwise turns
any unknown English word into unrelated Persian/English gibberish.
"""

from __future__ import annotations

from core.config import get as config_get
from core.spell_checker import check_word
from core.suggestion_engine import similarity, suggest_words


def autocorrect_word(word: str, language: str, min_ratio: float | None = None) -> str:
    if check_word(word, language):
        return word

    suggestions = suggest_words(word, language, limit=1)
    if not suggestions:
        return word

    limits = config_get("limits", default={})
    threshold = (
        float(min_ratio)
        if min_ratio is not None
        else float(limits.get("autocorrect_min_ratio", 0.75))
    )
    min_length = int(limits.get("short_word_autocorrect_min_length", 3))

    if len(word) < min_length:
        return word
    if similarity(word, suggestions[0]) < threshold:
        return word
    return suggestions[0]
