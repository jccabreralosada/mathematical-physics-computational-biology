"""Arithmetic extremes for synthetic models, not biological parameters."""
import math
import unittest
from labs.M03 import model as a
from labs.M04 import model as b

class M03Domains(unittest.TestCase):
    def test_coordinates_and_cpm(self):
        self.assertEqual(a.interval(1,1),(0,1))
        with self.assertRaises(ValueError): a.interval(1.5,3)
        self.assertEqual(a.counts_per_million(1e308,1e308),1e6)
        with self.assertRaises(ValueError): a.counts_per_million(float('inf'),float('inf'))

    def test_relaxation_and_flux(self):
        self.assertEqual(a.coupled_step(1e308,1e-308,1e308,1,0),(0,0))
        self.assertAlmostEqual(a.relaxation(0,1,1,1e-17)/1e-17,1)
        self.assertEqual(a.relaxation(0,1e308,1e-308,0),0)
        self.assertAlmostEqual(a.relaxation(0,1e308,1e-308,1e-308),1)
        self.assertEqual(a.processing_equilibrium(1e308,1e308,1e308,1),(.5,5e307,5e307,5e307))
        self.assertEqual(a.methylation(.3,1e308,1e308,1),.5)

    def test_binding_and_probability(self):
        self.assertEqual(a.hill(1e308,1e308,2),.5)
        self.assertEqual(a.hill(1e308,1e-308,2),1)
        self.assertEqual(a.hill(1e-308,1e308,2),0)
        self.assertAlmostEqual(a.finite_site_complex(1e308,1e-308,1e308)/5e-309,1)
        self.assertEqual(a.bayes(5e-324,.5,0),1)
        self.assertEqual(a.phenotype_posterior([5e-324,1],[.5,0]),[1,0])

class M04Domains(unittest.TestCase):
    def test_composition(self):
        self.assertEqual(b.composition([1e308,1e308]),[.5,.5])
        self.assertEqual(b.weighted_composition([1e308,1e308],[2,2]),[.5,.5])
        self.assertEqual(b.corrected_composition([1e308,1e308],[1e-308,1e-308]),[.5,.5])
        self.assertEqual(b.bray([1e308,0],[0,1e308]),1)
        self.assertAlmostEqual(b.shannon([1e308,1e308]),math.log(2))
        with self.assertRaises(ValueError): b.composition([float('nan'),1])

    def test_relaxation_and_integration(self):
        self.assertAlmostEqual(b.relaxation(0,1,1e-17,1)/1e-17,1)
        self.assertEqual(b.relaxation(2,1e-308,0,1e308),2)
        self.assertAlmostEqual(b.relaxation(0,1e-308,1e-308,1e308),1)
        self.assertAlmostEqual(b.inferred_relaxation_rate(-1e308,0,1e308,1),math.log(2))
        self.assertEqual(b.euler(0,1e308,1e308,1),[0,0])
        self.assertAlmostEqual(b.backward_euler(1e308,1e308,1e308,1)[-1]/1e-308,1)
        self.assertAlmostEqual(b.zero_detection(1e-17,10**17),math.exp(-1))

    def test_growth_and_frequency(self):
        self.assertEqual(b.logistic(1e-308,1,1e308,0),1e-308)
        self.assertEqual(b.logistic(1e-308,1,1e308,1e308),1e308)
        self.assertEqual(b.exponential(0,1e308,1e308),0)
        self.assertTrue(math.isfinite(b.exponential(1e-308,1,800)))
        self.assertAlmostEqual(b.selection(.5,1e308,1e308,1e308),.5)
        self.assertGreater(b.fst([.5,math.nextafter(.5,1)]),0)
        self.assertTrue(math.isfinite(b.jc(math.nextafter(.75,0))))
        with self.assertRaises(ValueError): b.exponential(1,1,1000)
