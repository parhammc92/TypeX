"""Detect text that was typed with the wrong keyboard layout.

Only ASCII-letter words are considered, only words that are *not* valid
English words are converted, and all whitespace/newlines are preserved.
"""

from __future__ import annotations

import re

from core.config import get as config_get
from core.layout_converter import convert_to_persian
from core.spell_checker import check_word

WORD_RE = re.compile(r"[A-Za-z]+")


def detect_layout_error(text: str) -> dict:
    """Return {has_error, original, converted, confidence}.

    confidence = suspicious words / number of word tokens (0.0 - 1.0).
    """
    empty = {
        "has_error": False,
        "original": text,
        "converted": text,
        "confidence": 0.0,
    }
    if not text.strip():
        return empty

    min_length = int(config_get("layout_detection", "min_word_length", 2))
    parts: list[str] = []
    suspicious = 0
    position = 0

    for match in WORD_RE.finditer(text):
        word = match.group()
        parts.append(text[position:match.start()])

        if len(word) >= min_length and not check_word(word, "english"):
            converted = convert_to_persian(word)
            if converted != word:
                parts.append(converted)
                suspicious += 1
            else:
                parts.append(word)
        else:
            parts.append(word)

        position = match.end()

    parts.append(text[position:])
    converted_text = "".join(parts)
    tokens = WORD_RE.findall(text)

    return {
        "has_error": suspicious > 0,
        "original": text,
        "converted": converted_text,
        "confidence": round(suspicious / max(len(tokens), 1), 2),
    }
