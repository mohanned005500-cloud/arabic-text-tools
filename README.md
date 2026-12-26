# arabic-text-tools

أدوات صغيرة وبدون أي تبعيات لمعالجة النص العربي في بايثون: التطبيع،
التنظيف للبحث، اكتشاف النص العربي، تحويل الأرقام إلى كلمات، والمزيد.

Small, dependency-free utilities for normalizing, searching, and
analyzing Arabic text in Python.

## لماذا؟ / Why

Arabic text arrives in many shapes: the same word may appear with
diacritics, tatweel, different alef forms, ة or ه, ى or ي, and Eastern
or Western digits. Search indexes, deduplication, and data cleaning all
break unless that variation is normalized consistently. Existing options
often pull in a full NLP stack; this library covers the everyday
text-hygiene layer with zero dependencies and predictable, opt-in
conversions.

## التثبيت / Installation

```bash
pip install arabic-text-tools
```

Or from source:

```bash
git clone https://github.com/mohanned005500-cloud/arabic-text-tools.git
cd arabic-text-tools
pip install -e .
```

## الاستخدام / Usage

```python
from arabic_text_tools import (
    clean_for_search,
    normalize_arabic,
    number_to_arabic_words,
    slugify_arabic,
)

normalize_arabic("السَّلَامُ عَلَيْكُم في عام ٢٠٢٦")
# 'السلام عليكم في عام 2026'

# Lossy conversions are opt-in:
normalize_arabic("مدرسة الإسكندرية", teh_marbuta=True)
# 'مدرسه الاسكندريه'

# Make spelling variants match in a search index:
clean_for_search("الإسكندرية!") == clean_for_search("الاسكندريه")
# True

slugify_arabic("مرحبا بالعالم")
# 'mrhba-balaalm'

number_to_arabic_words(2026)
# 'ألفان وستة وعشرون'
```

## الدوال / API

| Function | What it does |
| --- | --- |
| `normalize_arabic(text, ...)` | Normalize alef forms, diacritics, tatweel, digits; ة/ى/همزة conversions are opt-in |
| `strip_diacritics(text)` | Remove tashkeel |
| `strip_tatweel(text)` | Remove kashida elongation |
| `normalize_digits(text)` | ٠١٢٣ / ۰۱۲۳ → 0123 |
| `to_arabic_digits(text)` | 0123 → ٠١٢٣ |
| `contains_arabic(text)` | Whether any Arabic character is present |
| `arabic_ratio(text)` | Share of letters that are Arabic (0.0–1.0) |
| `tokenize(text)` / `count_words(text)` | Word tokens / word count |
| `clean_for_search(text)` | Aggressive cleanup so spelling variants match |
| `slugify_arabic(text)` | URL-friendly Latin slug |
| `extract_hashtags(text)` / `extract_mentions(text)` | Social-media entities |
| `truncate_words(text, n)` | Truncate by words, not characters |
| `reading_time_minutes(text)` | Reading-time estimate |
| `number_to_arabic_words(n)` | Spell out 0–9,999 in Arabic |

## الاختبارات / Tests

```bash
python -m unittest discover -s tests -v
```

## خارطة الطريق / Roadmap

- [ ] Publish to PyPI
- [ ] Hijri/Gregorian date parsing helpers
- [ ] Arabic pluralization helpers
- [ ] Stop-word lists and light stemming
- [ ] TypeScript port for web search UIs

## المساهمة / Contributing

Issues and pull requests are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).
If you hit an Arabic spelling variant this library mishandles, please open
an issue with the example text.

## الترخيص / License

[MIT](LICENSE) © مهند صالح
