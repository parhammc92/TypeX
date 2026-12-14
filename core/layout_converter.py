"""Convert text typed with one keyboard layout into the other one.

The mapping mirrors the standard Persian (Windows) keyboard: the English key
'q' produces 'ض', 'w' -> 'ص', ... The reverse table is built with **first
winner** semantics on purpose: two keys share a Persian glyph ('.'/'c' -> 'ز',
'`'/'\\' -> 'پ'), so a plain dict comprehension would lose letters and keep
punctuation. Keeping the first (letter) mapping makes the round trip sane.
"""

from __future__ import annotations

ENGLISH_TO_PERSIAN = {
    "q": "ض", "w": "ص", "e": "ث", "r": "ق",
    "t": "ف", "y": "غ", "u": "ع", "i": "ه",
    "o": "خ", "p": "ح", "[": "ج", "]": "چ",
    "a": "ش", "s": "س", "d": "ی", "f": "ب",
    "g": "ل", "h": "ا", "j": "ت", "k": "ن",
    "l": "م", ";": "ک", "'": "گ",
    "z": "ظ", "x": "ط", "c": "ز", "v": "ر",
    "b": "ذ", "n": "د", "m": "ئ",
    ",": "و", ".": "ز", "/": "؟",
    "`": "پ", "\\": "پ",
}

PERSIAN_TO_ENGLISH: dict[str, str] = {}
for _english, _persian in ENGLISH_TO_PERSIAN.items():
    PERSIAN_TO_ENGLISH.setdefault(_persian, _english)

AMBIGUOUS_PERSIAN = {
    persian: [english for english, value in ENGLISH_TO_PERSIAN.items() if value == persian]
    for persian in set(ENGLISH_TO_PERSIAN.values())
    if list(ENGLISH_TO_PERSIAN.values()).count(persian) > 1
}


def convert_to_persian(text: str) -> str:
    """English-layout keystrokes -> Persian glyphs."""
    result: list[str] = []
    for char in text:
        if char in ENGLISH_TO_PERSIAN:
            result.append(ENGLISH_TO_PERSIAN[char])
        elif char.lower() in ENGLISH_TO_PERSIAN:
            result.append(ENGLISH_TO_PERSIAN[char.lower()])
        else:
            result.append(char)
    return "".join(result)


def convert_to_english(text: str) -> str:
    """Persian-layout keystrokes -> English glyphs."""
    return "".join(PERSIAN_TO_ENGLISH.get(char, char) for char in text)
