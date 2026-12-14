import unittest

from core.native_engine import is_ascii_letter, library_path


@unittest.skipUnless(
    library_path().exists(),
    "native library not built (run ./build.sh on Linux x86-64)",
)
class TestNativeEngine(unittest.TestCase):

    def test_uppercase(self):
        self.assertTrue(is_ascii_letter("A"))

    def test_lowercase(self):
        self.assertTrue(is_ascii_letter("z"))

    def test_number(self):
        self.assertFalse(is_ascii_letter("7"))

    def test_symbol(self):
        self.assertFalse(is_ascii_letter("@"))

    def test_persian(self):
        self.assertFalse(is_ascii_letter("س"))

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            is_ascii_letter("AB")


if __name__ == "__main__":
    unittest.main()
