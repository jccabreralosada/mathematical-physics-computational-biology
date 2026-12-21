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
