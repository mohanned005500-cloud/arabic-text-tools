"""arabic-text-tools: small, dependency-free utilities for Arabic text."""

from .core import (
    arabic_ratio,
    clean_for_search,
    contains_arabic,
    count_words,
    extract_hashtags,
    extract_mentions,
    is_arabic_char,
    normalize_arabic,
    normalize_digits,
    number_to_arabic_words,
    reading_time_minutes,
    slugify_arabic,
    strip_diacritics,
    strip_tatweel,
    to_arabic_digits,
    tokenize,
    truncate_words,
)

__version__ = "0.1.0"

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
    "__version__",
]
