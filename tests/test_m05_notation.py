import math
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]/'modules/M05'

class TestM05Notation(unittest.TestCase):
    def test_matrices(self):
        for path in ('U01/L02.qmd','U02/L01.qmd','U08/L01.qmd','lab.qmd'):
            s=(ROOT/path).read_text()
            self.assertIn(r'\begin{pmatrix}',s)
            self.assertNotIn('[[',s)
    def test_derivative(self):
        s=(ROOT/'U01/L01.qmd').read_text()
        self.assertIn(r'\lim_{h\to0}\frac{f(x+h)-f(x)}{h}',s)
    def test_normal_and_regression(self):
        s=(ROOT/'U04/L02.qmd').read_text()
        self.assertIn(r'\operatorname{erf}',s)
        self.assertIn(r'\operatorname{erfc}',s)
        self.assertIn('[@nist_dlmf_erf]',s)
        s=(ROOT/'U06/L01.qmd').read_text()
        self.assertIn(r'\mathcal N(f(x),\sigma^2)',s)
        self.assertIn(r'\frac{1}{n-p}',s)
        self.assertIn(r'\sigma^2(I-H)',s)
        self.assertAlmostEqual(.5*math.erfc(1/math.sqrt(2)),.158655253931457)

    def test_prose_contains_no_raw_tex(self):
        from scripts.math_notation import unwrapped_math
        for path in sorted(ROOT.parent.glob('M*/**/*.qmd')):
            with self.subTest(path=path.relative_to(ROOT.parent)):
                self.assertEqual(unwrapped_math(path.read_text()), [])

    def test_lint_distinguishes_typeset_math_and_code(self):
        from scripts.math_notation import unwrapped_math
        self.assertTrue(unwrapped_math("Media x_i y potencia e^{x}."))
        self.assertTrue(unwrapped_math("Integral ∫_0^1"))
        self.assertFalse(unwrapped_math(r"Media $x_i$ y $$\int_0^1 x^2\,dx$$."))
        self.assertFalse(unwrapped_math("Código `x_i`.\n~~~python\nx_i = 1\n~~~"))
