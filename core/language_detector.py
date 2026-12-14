
PERSIAN_CHARS = set(
    "ءآأؤإئابةپتثجچحخدذرزژسشصضطظعغفقکگلمنوهیۀة"  # Persian
    "يكدـ"  # common Arabic look-alikes / tatweel
)

ENGLISH_CHARS = set(
    "abcdefghijklmnopqrstuvwxyz"
)


def detect_language(text: str) -> str:
    """one of: persian | english | mixed | unknown.

    Digits/punctuation alone produce ``unknown``. Case is ignored.
    """
    has_persian = False
    has_english = False

    for char in text.lower():
        if char in PERSIAN_CHARS:
            has_persian = True

        elif char in ENGLISH_CHARS:
            has_english = True

    if has_persian and has_english:
        return "mixed"

    if has_persian:
        return "persian"

    if has_english:
        return "english"

    return "unknown"
