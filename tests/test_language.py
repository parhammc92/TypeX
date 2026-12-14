import unittest

from core.language_detector import detect_language


class TestLanguageDetector(unittest.TestCase):

    def test_persian(self):
        self.assertEqual(detect_language("سلام دنیا"), "persian")

    def test_english_case_insensitive(self):
        self.assertEqual(detect_language("HELLO"), "english")

    def test_mixed(self):
        self.assertEqual(detect_language("سلام hello"), "mixed")

    def test_numbers_are_unknown(self):
        self.assertEqual(detect_language("12345"), "unknown")

    def test_empty(self):
        self.assertEqual(detect_language(""), "unknown")

    def test_arabic_lookalike_is_persian(self):
        self.assertEqual(detect_language("كتاب"), "persian")


if __name__ == "__main__":
    unittest.main()
