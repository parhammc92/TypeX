import unittest

from core.spell_checker import (
    PERSIAN_DICT,
    check_word,
    load_dictionary,
    normalize_word,
    reload_dictionaries,
)


class TestSpellChecker(unittest.TestCase):

    def test_known_english(self):
        self.assertTrue(check_word("hello", "english"))
        self.assertTrue(check_word("HELLO", "english"))

    def test_unknown_english(self):
        self.assertFalse(check_word("helo", "english"))

    def test_known_persian(self):
        self.assertTrue(check_word("سلام", "persian"))

    def test_arabic_kaf_is_normalized(self):
        self.assertEqual(normalize_word("كتاب"), "کتاب")
        self.assertTrue(check_word("كتاب", "persian"))

    def test_unsupported_language(self):
        self.assertFalse(check_word("hello", "german"))

    def test_dictionary_is_a_set(self):
        self.assertIsInstance(load_dictionary(PERSIAN_DICT), set)
        reload_dictionaries()
        self.assertTrue(check_word("python", "english"))


if __name__ == "__main__":
    unittest.main()
