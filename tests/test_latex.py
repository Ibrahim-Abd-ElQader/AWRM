import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_math import check_math


class LatexTests(unittest.TestCase):
    def test_greek_and_summation(self):
        text = r"\[\sum_{i=1}^{n} \alpha_i = \Omega(n)\]"
        self.assertEqual(check_math(text), [])

    def test_multiline_aligned_environment(self):
        text = r"\begin{aligned}x &= y+1\\ y &= z-2\end{aligned}"
        self.assertEqual(check_math(text), [])

    def test_unclosed_brace(self):
        items = check_math(r"\(\frac{a+b}{c\)")
        self.assertTrue(items)


if __name__ == "__main__":
    unittest.main()
