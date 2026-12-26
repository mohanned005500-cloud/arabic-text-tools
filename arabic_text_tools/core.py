"""Core utilities for working with Arabic text.

The library is intentionally dependency-free so it can be dropped into
search indexing, data-cleaning, and content pipelines without pulling in
a heavyweight NLP stack.
"""

from __future__ import annotations

import re
import unicodedata

__all__ = [
    "arabic_ratio",
    "clean_for_search",
    "contains_arabic",
    "count_words",
    "extract_hashtags",
    "extract_mentions",
    "is_arabic_char",
    "normalize_arabic",
    "normalize_digits",
    "number_to_arabic_words",
    "reading_time_minutes",
    "slugify_arabic",
    "strip_diacritics",
    "strip_tatweel",
    "to_arabic_digits",
    "tokenize",
    "truncate_words",
]

_DIACRITICS = re.compile(r"[\u064b-\u065f\u0670\u06d6-\u06ed]")
_TATWEEL = "\u0640"
_WHITESPACE = re.compile(r"\s+")
_WORD = re.compile(r"[^\W_]+", re.UNICODE)
_HASHTAG = re.compile(r"#([^\W_]+)", re.UNICODE)
_MENTION = re.compile(r"@([^\W_]+)", re.UNICODE)

_ALEF_FORMS = str.maketrans({"إ": "ا", "أ": "ا", "آ": "ا", "ٱ": "ا"})
_HAMZA_FORMS = str.maketrans({"ؤ": "و", "ئ": "ي", "ء": ""})
_DIGITS_TO_WESTERN = str.maketrans(
    "٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789"
)
_DIGITS_TO_ARABIC = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")

_TRANSLITERATION = {
    "ا": "a", "ب": "b", "ت": "t", "ث": "th", "ج": "j", "ح": "h",
    "خ": "kh", "د": "d", "ذ": "dh", "ر": "r", "ز": "z", "س": "s",
    "ش": "sh", "ص": "s", "ض": "d", "ط": "t", "ظ": "z", "ع": "a",
    "غ": "gh", "ف": "f", "ق": "q", "ك": "k", "ل": "l", "م": "m",
    "ن": "n", "ه": "h", "و": "w", "ي": "y", "ة": "a", "ى": "a",
    "ؤ": "w", "ئ": "y", "ء": "",
}


def strip_diacritics(text: str) -> str:
    """Remove Arabic vowel marks (tashkeel) from *text*."""
    return _DIACRITICS.sub("", text)


def strip_tatweel(text: str) -> str:
    """Remove tatweel/kashida elongation characters from *text*."""
    return text.replace(_TATWEEL, "")


def normalize_digits(text: str) -> str:
    """Convert Arabic-Indic and Eastern Arabic-Indic digits to 0-9."""
    return text.translate(_DIGITS_TO_WESTERN)


def to_arabic_digits(text: str | int) -> str:
    """Convert Western digits in *text* to Arabic-Indic digits (٠-٩)."""
    return str(text).translate(_DIGITS_TO_ARABIC)


def normalize_arabic(
    text: str,
    *,
    teh_marbuta: bool = False,
    alef_maksura: bool = True,
    hamza: bool = False,
    digits: bool = True,
    diacritics: bool = True,
    tatweel: bool = True,
    collapse_whitespace: bool = True,
) -> str:
    """Normalize Arabic text for comparison, indexing, and search.

    Alef variants (إ أ آ ٱ) always become ا. The remaining, more lossy
    conversions are opt-in so callers can choose how aggressive to be:

    - ``teh_marbuta``: ة → ه
    - ``alef_maksura``: ى → ي (on by default; very common in search)
    - ``hamza``: ؤ → و, ئ → ي, and standalone ء is removed
    - ``digits``: ٠١٢٣ and ۰۱۲۳ become 0123
    """
    result = unicodedata.normalize("NFC", text)
    if diacritics:
        result = strip_diacritics(result)
    if tatweel:
        result = strip_tatweel(result)
    result = result.translate(_ALEF_FORMS)
    if teh_marbuta:
        result = result.replace("ة", "ه")
    if alef_maksura:
        result = result.replace("ى", "ي")
    if hamza:
        result = result.translate(_HAMZA_FORMS)
    if digits:
        result = normalize_digits(result)
    if collapse_whitespace:
        result = _WHITESPACE.sub(" ", result).strip()
    return result


def is_arabic_char(char: str) -> bool:
    """Return True if *char* is a single character in an Arabic block."""
    if len(char) != 1:
        return False
    code = ord(char)
    return (
        0x0600 <= code <= 0x06FF
        or 0x0750 <= code <= 0x077F
        or 0x08A0 <= code <= 0x08FF
        or 0xFB50 <= code <= 0xFDFF
        or 0xFE70 <= code <= 0xFEFF
    )


def contains_arabic(text: str) -> bool:
    """Return True if *text* contains at least one Arabic character."""
    return any(is_arabic_char(char) for char in text)


def arabic_ratio(text: str) -> float:
    """Share of alphabetic characters in *text* that are Arabic (0.0-1.0)."""
    letters = [char for char in text if char.isalpha()]
    if not letters:
        return 0.0
    return sum(1 for char in letters if is_arabic_char(char)) / len(letters)


def tokenize(text: str) -> list[str]:
    """Split *text* into word tokens, keeping Arabic and Latin words."""
    return _WORD.findall(text)


def count_words(text: str) -> int:
    """Count word tokens in *text*."""
    return len(tokenize(text))


def clean_for_search(text: str) -> str:
    """Aggressively clean *text* into a search-index-friendly form.

    Normalizes letter variants, drops punctuation, and lowercases any
    Latin text, so ``الإسكندرية`` and ``الاسكندريه`` match the same query.
    """
    normalized = normalize_arabic(
        text, teh_marbuta=True, alef_maksura=True, hamza=True
    )
    without_punctuation = "".join(
        char if char.isalnum() or char.isspace() else " "
        for char in normalized
    )
    return _WHITESPACE.sub(" ", without_punctuation).strip().lower()


def slugify_arabic(text: str) -> str:
    """Turn Arabic (or mixed) text into a URL-friendly Latin slug."""
    normalized = normalize_arabic(text, teh_marbuta=False, alef_maksura=False)
    pieces: list[str] = []
    for char in normalized.lower():
        if char in _TRANSLITERATION:
            pieces.append(_TRANSLITERATION[char])
        elif char.isascii() and char.isalnum():
            pieces.append(char)
        else:
            pieces.append("-")
    slug = re.sub(r"-+", "-", "".join(pieces)).strip("-")
    return slug


def extract_hashtags(text: str) -> list[str]:
    """Return hashtags in *text*, without the leading ``#``."""
    return _HASHTAG.findall(text)


def extract_mentions(text: str) -> list[str]:
    """Return @mentions in *text*, without the leading ``@``."""
    return _MENTION.findall(text)


def truncate_words(text: str, max_words: int, ellipsis: str = "…") -> str:
    """Truncate *text* to at most *max_words* words."""
    if max_words < 0:
        raise ValueError("max_words must be non-negative")
    words = text.split()
    if len(words) <= max_words:
        return text
    return " ".join(words[:max_words]).rstrip() + ellipsis


def reading_time_minutes(text: str, words_per_minute: int = 180) -> float:
    """Estimate reading time in minutes (Arabic averages ~180 wpm)."""
    if words_per_minute <= 0:
        raise ValueError("words_per_minute must be positive")
    return count_words(text) / words_per_minute


_ONES = ["", "واحد", "اثنان", "ثلاثة", "أربعة", "خمسة", "ستة", "سبعة", "ثمانية", "تسعة"]
_TEENS = [
    "عشرة", "أحد عشر", "اثنا عشر", "ثلاثة عشر", "أربعة عشر",
    "خمسة عشر", "ستة عشر", "سبعة عشر", "ثمانية عشر", "تسعة عشر",
]
_TENS = ["", "", "عشرون", "ثلاثون", "أربعون", "خمسون", "ستون", "سبعون", "ثمانون", "تسعون"]
_HUNDREDS = [
    "", "مائة", "مائتان", "ثلاثمائة", "أربعمائة",
    "خمسمائة", "ستمائة", "سبعمائة", "ثمانمائة", "تسعمائة",
]


def _under_one_hundred(number: int) -> str:
    if number < 10:
        return _ONES[number]
    if number < 20:
        return _TEENS[number - 10]
    tens, ones = divmod(number, 10)
    if ones == 0:
        return _TENS[tens]
    return f"{_ONES[ones]} و{_TENS[tens]}"


def number_to_arabic_words(number: int) -> str:
    """Spell out an integer from 0 to 9,999 in Arabic words.

    >>> number_to_arabic_words(21)
    'واحد وعشرون'
    >>> number_to_arabic_words(2026)
    'ألفان وستة وعشرون'
    """
    if not isinstance(number, int) or isinstance(number, bool):
        raise TypeError("number must be an int")
    if not 0 <= number <= 9999:
        raise ValueError("number must be between 0 and 9999")
    if number == 0:
        return "صفر"

    parts: list[str] = []
    thousands, remainder = divmod(number, 1000)
    if thousands == 1:
        parts.append("ألف")
    elif thousands == 2:
        parts.append("ألفان")
    elif thousands > 2:
        parts.append(f"{_ONES[thousands]} آلاف")

    hundreds, remainder = divmod(remainder, 100)
    if hundreds:
        parts.append(_HUNDREDS[hundreds])
    if remainder:
        parts.append(_under_one_hundred(remainder))
    return " و".join(parts)
