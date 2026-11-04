"""Keep runtime translations and shipped documentation in sync."""
import json
import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
COMPONENT = ROOT / "custom_components" / "ro_etoll"


def leaf_paths(data, prefix=""):
    if isinstance(data, dict):
        for key, value in data.items():
            yield from leaf_paths(value, f"{prefix}.{key}" if prefix else key)
    else:
        yield prefix


class DocumentationTests(unittest.TestCase):
    def test_english_translation_matches_strings_exactly(self):
        self.assertEqual(
            (COMPONENT / "strings.json").read_bytes(),
            (COMPONENT / "translations" / "en.json").read_bytes(),
        )

    def test_all_translations_include_runtime_keys(self):
        source = json.loads((COMPONENT / "strings.json").read_text(encoding="utf-8"))
        source_keys = set(leaf_paths(source))
        for path in sorted((COMPONENT / "translations").glob("*.json")):
            with self.subTest(language=path.stem):
                translated = json.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(source["title"], translated["title"])
                self.assertEqual(source_keys, set(leaf_paths(translated)))

    def test_readme_local_file_links_exist(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        for target in re.findall(r"(?<!!)\[[^]]+\]\(([^)]+)\)", text):
            path = urlsplit(target).path
            if not path or urlsplit(target).scheme or target.startswith("#"):
                continue
            with self.subTest(link=target):
                self.assertTrue((ROOT / unquote(path)).is_file(), f"Missing link: {target}")

    def test_readme_no_old_beta_claim(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertNotIn("nu sunt implementate în beta.4", text)


if __name__ == "__main__":
    unittest.main()
