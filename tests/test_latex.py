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

    def test_comprehensive_mathematics_syntax(self):
        text = r"""
\[
\begin{aligned}
f(x)&=\frac{x^2}{\sqrt{1+x}},&
\lim_{x\to0}\frac{\sin x}{x}&=1,\\
\int_a^b f(x)\,dx&=F(b)-F(a),&
\sum_{i=1}^{n}i&=\frac{n(n+1)}{2},\\
A&=\begin{bmatrix}1&2\\3&4\end{bmatrix},&
\det(A)&=-2,\\
\vec{v}\cdot\vec{w}&=v_1w_1+v_2w_2,&
P(A\mid B)&=\frac{P(B\mid A)P(A)}{P(B)},\\
\frac{dy}{dx}+2y&=e^x,&
z&=a+bi
\end{aligned}
\]
"""
        self.assertEqual(check_math(text), [])


if __name__ == "__main__":
    unittest.main()
