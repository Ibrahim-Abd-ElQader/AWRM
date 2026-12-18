import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_bidi import check_bidi


class BidiTests(unittest.TestCase):
    def test_balanced_isolates(self):
        self.assertEqual(check_bidi("عربى \u2066API\u2069 نص"), [])

    def test_unbalanced_isolate(self):
        items = check_bidi("خطأ \u2066LTR")
        self.assertTrue(any(i.code == "UNBALANCED_ISOLATE" for i in items))

    def test_orphan_pdi(self):
        items = check_bidi("نص \u2069")
        self.assertTrue(any(i.code == "ORPHAN_PDI" for i in items))

    def test_arabic_english_url_does_not_rewrite(self):
        text = "راجع https://example.com/docs?q=1 ثم تابع."
        self.assertEqual(check_bidi(text), [])

    def test_nested_balanced_isolates(self):
        text = "\u2066outer \u2067داخل\u2069 more\u2069"
        self.assertEqual(check_bidi(text), [])

    def test_mixed_isolate_unbalanced(self):
        text = "\u2067مرحبا \u2066English"
        items = check_bidi(text)
        self.assertTrue(any(i.code == "UNBALANCED_ISOLATE" for i in items))


if __name__ == "__main__":
    unittest.main()
