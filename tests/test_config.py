import json
import tempfile
import unittest
from pathlib import Path

from core.config import load_config, resolve_path


class TestConfig(unittest.TestCase):

    def test_defaults_are_loaded(self):
        config = load_config()
        self.assertEqual(config["app"]["name"], "TypeX")
        self.assertTrue(config["features"]["autocorrect"])

    def test_partial_config_is_merged(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "config.json"
            path.write_text(json.dumps({"app": {"name": "Custom"}}), encoding="utf-8")
            config = load_config(path)
            self.assertEqual(config["app"]["name"], "Custom")
            self.assertEqual(config["app"]["version"], "0.1.0")
            self.assertTrue(config["features"]["spell_check"])

    def test_invalid_json(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "bad.json"
            path.write_text("{not json", encoding="utf-8")
            with self.assertRaises(ValueError):
                load_config(path)

    def test_resolve_path(self):
        self.assertTrue(resolve_path("dictionaries/english.json").is_absolute())


if __name__ == "__main__":
    unittest.main()
