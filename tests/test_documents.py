import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from validate_documents import validate_document


class DocumentTests(unittest.TestCase):
    def test_markdown_valid(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "valid.md"
            path.write_text("# عنوان\n\n```python\nprint('ok')\n```\n", encoding="utf-8")
            self.assertFalse(validate_document(path))

    def test_markdown_unclosed_fence(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.md"
            path.write_text("# عنوان\n```python\nprint('ok')\n", encoding="utf-8")
            items = validate_document(path)
            self.assertTrue(any(i.code == "UNBALANCED_FENCE" for i in items))

    def test_markdown_fences_must_match_marker_and_length(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.md"
            path.write_text("~~~python\n```\n", encoding="utf-8")
            items = validate_document(path)
            self.assertTrue(any(i.code == "UNBALANCED_FENCE" for i in items))

    def test_html_language_direction(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "valid.html"
            path.write_text('<html lang="ar" dir="rtl"><body></body></html>', encoding="utf-8")
            self.assertFalse(validate_document(path))

    def test_html_missing_root_metadata_and_bad_direction(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.html"
            path.write_text('<html dir="sideways"><body><p dir="bad">text</p></body></html>',
                            encoding="utf-8")
            items = validate_document(path)
            self.assertTrue(any(i.code == "HTML_METADATA" and "lang" in i.message for i in items))
            self.assertEqual(sum(i.code == "INVALID_DIR" for i in items), 2)

    def test_broken_local_markdown_link(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            (base / ".git").mkdir()
            path = base / "README.md"
            path.write_text("# README\n\nSee [missing](docs/missing.md).\n", encoding="utf-8")
            items = validate_document(path)
            self.assertTrue(any(i.code == "BROKEN_LOCAL_LINK" for i in items))

    def test_link_in_code_is_ignored(self):
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            (base / ".git").mkdir()
            path = base / "README.md"
            path.write_text("```md\nSee [missing](docs/missing.md).\n```\n", encoding="utf-8")
            self.assertFalse(validate_document(path))

    def test_real_world_valid_and_malformed_fixtures(self):
        fixture_dir = Path(__file__).resolve().parent / "fixtures"
        valid = fixture_dir / "real-world-valid.md"
        malformed = fixture_dir / "real-world-malformed.md"
        valid_items = validate_document(valid)
        malformed_items = validate_document(malformed)
        self.assertFalse([item for item in valid_items if item.severity == "error"])
        self.assertTrue(any(item.code == "BAD_HEADING" for item in malformed_items))
        self.assertTrue(any(item.code == "UNBALANCED_FENCE" for item in malformed_items))


if __name__ == "__main__":
    unittest.main()
