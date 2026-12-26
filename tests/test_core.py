import unittest

from arabic_text_tools import (
    arabic_ratio,
    clean_for_search,
    contains_arabic,
    count_words,
    extract_hashtags,
    extract_mentions,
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


class TestNormalization(unittest.TestCase):
    def test_strip_diacritics(self):
        self.assertEqual(strip_diacritics("السَّلَامُ عَلَيْكُم"), "السلام عليكم")

    def test_strip_tatweel(self):
        self.assertEqual(strip_tatweel("جميـــل"), "جميل")

    def test_alef_variants(self):
        self.assertEqual(normalize_arabic("إسلام أحمد آمن"), "اسلام احمد امن")

    def test_teh_marbuta_is_opt_in(self):
        self.assertEqual(normalize_arabic("مدرسة"), "مدرسة")
        self.assertEqual(normalize_arabic("مدرسة", teh_marbuta=True), "مدرسه")

    def test_alef_maksura(self):
        self.assertEqual(normalize_arabic("على موسى"), "علي موسي")

    def test_hamza_is_opt_in(self):
        self.assertEqual(normalize_arabic("سؤال", hamza=True), "سوال")

    def test_digits(self):
        self.assertEqual(normalize_digits("١٢٣ و ۴۵۶"), "123 و 456")
        self.assertEqual(to_arabic_digits(2026), "٢٠٢٦")
        self.assertEqual(normalize_arabic("عام ٢٠٢٦"), "عام 2026")

    def test_whitespace_collapsed(self):
        self.assertEqual(normalize_arabic("  مرحبا   بالعالم \n"), "مرحبا بالعالم")


class TestDetection(unittest.TestCase):
    def test_contains_arabic(self):
        self.assertTrue(contains_arabic("hello مرحبا"))
        self.assertFalse(contains_arabic("hello world 123"))

    def test_arabic_ratio(self):
        self.assertEqual(arabic_ratio("مرحبا"), 1.0)
        self.assertEqual(arabic_ratio("hello"), 0.0)
        self.assertEqual(arabic_ratio("123 !!!"), 0.0)
        self.assertAlmostEqual(arabic_ratio("اب cd"), 0.5)


class TestTextUtilities(unittest.TestCase):
    def test_tokenize_and_count(self):
        text = "مرحبا بالعالم، hello world!"
        self.assertEqual(tokenize(text), ["مرحبا", "بالعالم", "hello", "world"])
        self.assertEqual(count_words(text), 4)

    def test_clean_for_search_matches_variants(self):
        self.assertEqual(
            clean_for_search("الإسكندرية!"),
            clean_for_search("الاسكندريه"),
        )

    def test_slugify(self):
        self.assertEqual(slugify_arabic("مرحبا بالعالم"), "mrhba-balaalm")
        self.assertEqual(slugify_arabic("Python بالعربي"), "python-balarby")

    def test_hashtags_and_mentions(self):
        text = "أهلا @مهند، تابع #برمجة و #Python"
        self.assertEqual(extract_mentions(text), ["مهند"])
        self.assertEqual(extract_hashtags(text), ["برمجة", "Python"])

    def test_truncate_words(self):
        self.assertEqual(truncate_words("واحد اثنان ثلاثة", 2), "واحد اثنان…")
        self.assertEqual(truncate_words("واحد اثنان", 5), "واحد اثنان")
        with self.assertRaises(ValueError):
            truncate_words("نص", -1)

    def test_reading_time(self):
        self.assertAlmostEqual(reading_time_minutes("كلمة " * 180), 1.0)


class TestNumberWords(unittest.TestCase):
    def test_values(self):
        cases = {
            0: "صفر",
            5: "خمسة",
            10: "عشرة",
            11: "أحد عشر",
            21: "واحد وعشرون",
            100: "مائة",
            250: "مائتان وخمسون",
            1000: "ألف",
            2026: "ألفان وستة وعشرون",
            9999: "تسعة آلاف وتسعمائة وتسعة وتسعون",
        }
        for number, expected in cases.items():
            with self.subTest(number=number):
                self.assertEqual(number_to_arabic_words(number), expected)

    def test_out_of_range(self):
        with self.assertRaises(ValueError):
            number_to_arabic_words(10000)
        with self.assertRaises(ValueError):
            number_to_arabic_words(-1)


if __name__ == "__main__":
    unittest.main()
