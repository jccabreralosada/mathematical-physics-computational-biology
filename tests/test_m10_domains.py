"""Focused numerical-domain regression tests for the public teaching models."""
import random
import unittest
from fractions import Fraction
from math import log, log2, isfinite
from labs.M10 import model as m
from labs.M10 import discovery_omics as challenge

class M10DomainTests(unittest.TestCase):
    def test_invalid_domains(self):
        nan,inf=float("nan"),float("inf")
        cases=[
            lambda:m.qc_rates([(5.5,4,2)]),
            lambda:m.qc_rates([(True,1,1)]),
            lambda:m.abundance([nan,1],[1,1]),
            lambda:m.abundance([1,1],[nan,1]),
            lambda:m.abundance([True,1],[1,1]),
            lambda:m.size_factors([[nan,2],[2,4]]),
            lambda:m.normalized([[1,2]],[1,nan]),
            lambda:m.normalized([[-1,2]],[1,1]),
            lambda:m.normalized([[1,2]],[0,1]),
            lambda:m.fold([nan,1],[2,3]),
            lambda:m.full_rank([[1.,nan],[0.,1.]]),
            lambda:m.full_rank([[1.,inf],[0.,1.]]),
            lambda:m.nb_variance(nan,.1),
            lambda:m.nb_variance(1,inf),
            lambda:m.nb_variance(1e308,1),
            lambda:m.permutation_p([nan,1],[2,3]),
            lambda:m.bh([.01,True]),
            lambda:m.responsibilities([True,0],[1,1]),
            lambda:m.responsibilities([.5,.5],[0,0]),
            lambda:m.poisson(random.Random(4),nan),
            lambda:m.poisson(random.Random(4),-1),
            lambda:m.poisson(random.Random(4),100001),
        ]
        for case in cases:
            with self.subTest(case=case),self.assertRaises(ValueError):
                case()
    def test_scale_and_stability(self):
        a=m.abundance([1e308,1e308],[1000,2000])
        self.assertEqual(a,m.abundance([1,1],[1000,2000]))
        self.assertEqual(m.abundance([Fraction(1,2),Fraction(3,2)],[1000,1000])["tpm"],[250000,750000])
        self.assertEqual(m.responsibilities([1.,1e-300],[0.,1e-300]),[0,1])
        self.assertAlmostEqual(m.fold([1e-300],[1e300]),600*log2(10),places=10)
        self.assertAlmostEqual(m.fold([1e300],[1e-300]),-600*log2(10),places=10)
        self.assertEqual(m.nb_variance(1e200,0),1e200)
        self.assertTrue(m.full_rank([[1.,0.],[1.,1e-12]]))
        self.assertFalse(m.full_rank([[1,2],[2,4]]))
        sf=m.size_factors([[1e300,1e300],[1e-300,1e-300]])
        self.assertEqual(sf,[1,1])
        self.assertTrue(all(isfinite(x) and x>0 for x in m.size_factors([[1e-300,1e300],[1e-300,1e300]])))
        self.assertEqual(m.permutation_p([1,2,3],[7,8,9]),.1)
        self.assertEqual(m.permutation_p([1e-15,2e-15,3e-15],[7e-15,8e-15,9e-15]),.1)
        self.assertEqual(m.permutation_p([1,1],[1,1]),1)
        self.assertEqual(m.poisson(random.Random(4),0),0)
        self.assertEqual(challenge.poisson(random.Random(4),1e-20),0)

    def test_iterables_and_small_log_ratios(self):
        rows=[(10,8,5),(10,9,6)]
        self.assertEqual(m.qc_rates(iter(rows)),m.qc_rates(rows))
        self.assertEqual(m.qc_rates(iter([(0,0,0)])),(None,None,None))
        with self.assertRaises(ValueError): m.qc_rates(iter([]))
        # Ratio 3 * 2^-1075 cannot be represented without rounding,
        # but its logarithm is representable.
        self.assertAlmostEqual(m.fold([2],[3*5e-324]),log2(3)-1075,places=11)
        tiny=Fraction(1,2**54)
        self.assertGreater(m.fold([1],[1+tiny]),0)
        self.assertAlmostEqual(m.fold([1],[1+tiny])/float(tiny),1/log(2),places=12)
        sf=m.size_factors([[Fraction(1,10**400),1]])
        self.assertAlmostEqual(log2(sf[0]),-200*log2(10),places=10)
        self.assertAlmostEqual(log2(sf[1]),200*log2(10),places=10)
