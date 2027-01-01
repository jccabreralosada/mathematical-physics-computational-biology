import unittest
from math import log, log1p, isfinite
from collections import Counter
from fractions import Fraction
from labs.M09 import model as g

class M09DomainTests(unittest.TestCase):
    def test_discrete_and_finite_inputs(self):
        cases=[
            lambda:g.kmers('ACGT',2.5),
            lambda:g.spell(['']),
            lambda:g.spell(['AC','CGA']),
            lambda:g.euler_spell(Counter({('X','X'):1}),'X'),
            lambda:g.euler_spell(Counter({('A','C'):True}),'A'),
            lambda:g.euler_spell(Counter({('A','C'):float('inf')}),'A'),
            lambda:g.nx([2.5,1]),
            lambda:g.nx([3,float('nan')]),
            lambda:g.nx([3,2],genome_size=float('inf')),
            lambda:g.gff_to_bed(1.5,3),
            lambda:g.gff_to_bed(True,3),
            lambda:g.genotype_likelihood(.5,2,.01),
            lambda:g.allele_frequency([True,2]),
            lambda:g.allele_frequency_bounds([0,1.0,None]),
            lambda:g.ld([1.5,2,3,4]),
            lambda:g.ld([1,2,3,float('nan')]),
            lambda:g.slope([0,1],[2,float('nan')]),
            lambda:g.within_group_slope([0,1],[2,float('inf')],[0,0]),
            lambda:g.p_distance('A?','AT'),
            lambda:g.jc69_distance(False),
        ]
        for case in cases:
            with self.subTest(case=case),self.assertRaises(ValueError):case()

    def test_stable_likelihood_and_ld(self):
        e=1e-20
        l=g.genotype_likelihood(2,3,e)
        self.assertTrue(all(isfinite(v) for v in l.values()))
        self.assertAlmostEqual(l['0/0'],2*log1p(-e)+3*log(e))
        self.assertAlmostEqual(l['1/1'],2*log(e)+3*log1p(-e))
        self.assertEqual(set(g.genotype_likelihood(0,0,e).values()),{0})
        # Rare perfectly linked haplotype: no undefined denominator from rounding p to one.
        n=10**18
        d,r2=g.ld([1,0,0,n])
        self.assertGreater(d,0);self.assertEqual(r2,1)
        d,r2=g.ld([n,0,0,1])
        self.assertGreater(d,0);self.assertEqual(r2,1)
        self.assertIsNone(g.ld([0,0,3,2])[1])
        self.assertEqual(g.p_distance('ANR-','ATGA'),0)
        self.assertEqual(g.nx([2**53,2**53,1]),2**53)
        self.assertIsNone(g.nx([2**53],genome_size=2**54+1))
        self.assertEqual(g.nx([1],Fraction(1,10),10),1)
        self.assertIsNone(g.nx([1],.1,10))

    def test_extreme_scales_and_group_labels(self):
        self.assertEqual(g.slope([1e200,2e200],[1,2]),1e-200)
        self.assertEqual(g.slope([1e-200,2e-200],[1,2]),1e200)
        self.assertEqual(g.within_group_slope([1e200,2e200],[1,2],["A","A"]),1e-200)
        self.assertEqual(g.within_group_slope([1e-200,2e-200],[1,2],[0,0]),1e200)
        for fn in (
            lambda:g.slope([1e308,1e308],[2,3]),
            lambda:g.slope([0,1e-308],[0,1e308]),
            lambda:g.slope([0,1e308],[0,1e-308]),
            lambda:g.genotype_likelihood(10**400,1,.01),
            lambda:g.genotype_likelihood(10**308,0,.01),
            lambda:g.within_group_slope([0,1,2],[0,1,2],[float("nan"),"A","A"]),
            lambda:g.within_group_slope([0,1],[0,1],[None,None]),
            lambda:g.within_group_slope([0,1],[0,1],["",""]),
        ):
            with self.subTest(fn=fn), self.assertRaises(ValueError):
                fn()
