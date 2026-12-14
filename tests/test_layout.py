import unittest

from core.layout_converter import convert_to_english, convert_to_persian
from core.layout_detector import detect_layout_error


class TestLayoutConverter(unittest.TestCase):

    def test_typed_english_to_persian(self):
        # On the standard Persian keyboard: س=s, ل=g, ا=h, م=l
        self.assertEqual(convert_to_persian("sghl"), "سلام")

    def test_round_trip(self):
        self.assertEqual(convert_to_english(convert_to_persian("python")), "python")

    def test_ambiguous_letter_preferred_over_punctuation(self):
        # 'ز' can come from 'c' or '.'; the reverse map keeps the letter.
        self.assertEqual(convert_to_english("ز"), "c")


class TestLayoutDetector(unittest.TestCase):

    def test_valid_english_has_no_error(self):
        result = detect_layout_error("hello world")
        self.assertFalse(result["has_error"])
        self.assertEqual(result["converted"], "hello world")
        self.assertEqual(result["confidence"], 0.0)

    def test_common_english_word_is_not_flagged(self):
        self.assertFalse(detect_layout_error("the and with")["has_error"])

    def test_wrong_layout_is_detected(self):
        result = detect_layout_error("slm")
        self.assertTrue(result["has_error"])
        self.assertEqual(result["converted"], convert_to_persian("slm"))
        self.assertEqual(result["confidence"], 1.0)

    def test_whitespace_and_newlines_are_preserved(self):
        result = detect_layout_error("hello\n  slm")
        self.assertIn("\n  ", result["converted"])
        self.assertTrue(result["converted"].startswith("hello\n"))

    def test_empty(self):
        self.assertEqual(detect_layout_error("   ")["confidence"], 0.0)


if __name__ == "__main__":
    unittest.main()
