import unittest

from core.suggestion_engine import similarity, suggest_words


class TestSuggestions(unittest.TestCase):

    def test_english_suggestion(self):
        self.assertIn("hello", suggest_words("helo", "english"))

    def test_persian_suggestion(self):
        self.assertIn("سلام", suggest_words("سلامم", "persian"))

    def test_unsupported_language(self):
        self.assertEqual(suggest_words("helo", "german"), [])

    def test_limit(self):
        self.assertLessEqual(len(suggest_words("helo", "english", limit=2)), 2)

    def test_similarity(self):
        self.assertGreater(similarity("helo", "hello"), 0.8)


if __name__ == "__main__":
    unittest.main()
