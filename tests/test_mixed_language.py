import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_bidi import check_bidi
from check_numbers import check_numbers


class MixedLanguageTests(unittest.TestCase):
    def test_arabic_english_term(self):
        self.assertEqual(check_bidi("احسب Mean للقيم التالية"), [])

    def test_arabic_numbers(self):
        self.assertFalse(check_numbers("قيمة المتغير x تساوي 25"))

    def test_currency_is_not_rewritten(self):
        self.assertTrue(check_numbers("السعر 125.50 USD"))

    def test_nested_parentheses_mixed(self):
        self.assertEqual(check_bidi("الصيغة (إذا كانت x ≥ 0 (خيار آمن))، تابع."), [])


if __name__ == "__main__":
    unittest.main()
