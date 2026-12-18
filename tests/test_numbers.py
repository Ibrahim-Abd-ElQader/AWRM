import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_numbers import check_numbers


class NumberTests(unittest.TestCase):
    def test_mixed_decimal_separators_is_warning(self):
        items = check_numbers("القيم 12.5 و 8,25.")
        self.assertTrue(any(i.code == "MIXED_DECIMAL_SEPARATORS" for i in items))

    def test_scientific_notation_is_not_rewritten(self):
        self.assertFalse(check_numbers("الكثافة = 6.022e23"))

    def test_spaced_percentage(self):
        items = check_numbers("النمو 12 %.")
        self.assertTrue(any(i.code == "SPACED_PERCENT" for i in items))

    def test_ambiguous_date(self):
        items = check_numbers("التاريخ 03/04/2026.")
        self.assertTrue(any(i.code == "AMBIGUOUS_DATE" for i in items))

    def test_unit_spacing(self):
        items = check_numbers("المسافة 25km.")
        self.assertTrue(any(i.code == "MISSING_UNIT_SPACE" for i in items))

    def test_inconsistent_unit_spacing(self):
        items = check_numbers("المسافة 25 km و 30km.")
        self.assertTrue(any(i.code == "INCONSISTENT_UNIT_SPACING" for i in items))

    def test_code_and_url_not_treated_as_numbers(self):
        text = "```text\nالمسافة 25km والكود 12.3\n```\nراجع https://example.com/12.34"
        self.assertEqual(check_numbers(text), [])

    def test_thousands_separator_is_not_decimal_comma(self):
        self.assertEqual(check_numbers("السكان: 1,024 نسمة"), [])

    def test_high_precision_decimal_is_preserved(self):
        self.assertEqual(check_numbers("الدقة = 12.12345"), [])


if __name__ == "__main__":
    unittest.main()
