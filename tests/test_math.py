import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_math import check_math


class MathTests(unittest.TestCase):
    def test_inline_equation(self):
        self.assertEqual(check_math(r"إذا كان \(f(x)=x^2+3x+2\)، احسب المشتقة."), [])

    def test_unbalanced_inline(self):
        items = check_math(r"قيمة \(x=25.")
        self.assertTrue(any(i.code == "UNBALANCED_DELIMITER" for i in items))

    def test_nested_fraction_and_matrix_no_false_error(self):
        text = r"\[ A=\begin{bmatrix}1 & 2\\3 & 4\end{bmatrix},\quad f(x)=\frac{1}{1+x^2} \]"
        self.assertEqual(check_math(text), [])

    def test_environment_mismatch(self):
        text = r"\[\begin{aligned}x=y\end{cases}\]"
        items = check_math(text)
        self.assertTrue(any(i.code == "ENVIRONMENT_MISMATCH" for i in items))

    def test_unclosed_brace_in_math(self):
        items = check_math(r"\(\frac{a+b}{c\)")
        self.assertTrue(any(i.code == "UNCLOSED_DELIMITER" for i in items))

    def test_prose_parentheses_are_not_math_errors(self):
        self.assertEqual(check_math("This sentence has (ordinary prose) brackets."), [])

    def test_mixed_interval_delimiters(self):
        text = r"Intervals: \([a,b]\), \((a,b)\), \([a,b)\), and \((a,b]\)."
        self.assertEqual(check_math(text), [])

    def test_markdown_code_is_ignored(self):
        text = "`\\(not math` and\n```latex\n\\(still code\n```\n"
        self.assertEqual(check_math(text), [])

    def test_environment_order_is_checked(self):
        items = check_math(r"\[\begin{aligned}x=y\end{cases}\]")
        self.assertTrue(any(i.code == "ENVIRONMENT_MISMATCH" for i in items))

    def test_orphan_closing_delimiter(self):
        items = check_math(r"broken \)")
        self.assertTrue(any(i.code == "ORPHAN_DELIMITER" for i in items))


if __name__ == "__main__":
    unittest.main()
