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


if __name__ == "__main__":
    unittest.main()
