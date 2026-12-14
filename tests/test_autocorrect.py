import unittest

from core.autocorrect import autocorrect_word


class TestAutocorrect(unittest.TestCase):

    def test_close_word_is_fixed(self):
        self.assertEqual(autocorrect_word("helo", "english"), "hello")

    def test_distant_word_is_kept(self):
        self.assertEqual(autocorrect_word("xyzq", "english"), "xyzq")

    def test_short_word_is_kept(self):
        self.assertEqual(autocorrect_word("hi", "english"), "hi")

    def test_correct_word_is_unchanged(self):
        self.assertEqual(autocorrect_word("computer", "english"), "computer")

    def test_custom_threshold(self):
        self.assertEqual(autocorrect_word("helo", "english", min_ratio=0.99), "helo")


if __name__ == "__main__":
    unittest.main()
