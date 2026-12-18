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

    def test_environment_outside_delimiters_is_checked(self):
        items = check_math(r"\begin{aligned}x=y\end{cases}")
        self.assertTrue(any(i.code == "ENVIRONMENT_MISMATCH" for i in items))

    def test_orphan_closing_delimiter(self):
        items = check_math(r"broken \)")
        self.assertTrue(any(i.code == "ORPHAN_DELIMITER" for i in items))

    def test_mismatched_math_delimiters(self):
        items = check_math(r"\(x=1\]")
        self.assertTrue(any(i.code == "MISMATCHED_DELIMITER" for i in items))

    def test_balanced_markdown_dollar_math(self):
        self.assertEqual(check_math("The expression $x^2+1$ is short."), [])

    def test_unbalanced_markdown_dollar_math(self):
        items = check_math("The expression $x^2+1 is short.")
        self.assertTrue(any(i.code == "UNBALANCED_DOLLAR" for i in items))

    def test_currency_dollar_decimals(self):
        for text in ("$125.50", "The total is $125.50.", "Price: $0.75"):
            with self.subTest(text=text):
                self.assertFalse(any(i.code == "UNBALANCED_DOLLAR" for i in check_math(text)))

    def test_currency_dollar_thousands_separator(self):
        for text in ("$1,250", "The amount is $12,345.67.", "USD $125"):
            with self.subTest(text=text):
                self.assertFalse(any(i.code == "UNBALANCED_DOLLAR" for i in check_math(text)))

    def test_negative_and_signed_currency(self):
        for text in ("-$125.50", "$-125", "($125.50)"):
            with self.subTest(text=text):
                self.assertFalse(any(i.code == "UNBALANCED_DOLLAR" for i in check_math(text)))

    def test_escaped_dollar_sign(self):
        for text in (r"\$125", r"The price is \$125.50.", r"\$1,250"):
            with self.subTest(text=text):
                self.assertFalse(any(i.code == "UNBALANCED_DOLLAR" for i in check_math(text)))

    def test_multiple_currency_values_do_not_pair_as_math(self):
        text = "Prices are $125.50 and $1,250. Total $2,000."
        self.assertFalse(any(i.code == "UNBALANCED_DOLLAR" for i in check_math(text)))

    def test_legitimate_inline_dollar_math(self):
        for text in ("The value $x$ is positive.", "Evaluate $x^2+1$.", "$2$"):
            with self.subTest(text=text):
                self.assertFalse(any(i.code == "UNBALANCED_DOLLAR" for i in check_math(text)))


if __name__ == "__main__":
    unittest.main()
