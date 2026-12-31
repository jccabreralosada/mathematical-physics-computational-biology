import math
import unittest
from labs.M11 import model as s


class M11DomainTests(unittest.TestCase):
    def test_small_rates_and_large_barcodes(self):
        self.assertAlmostEqual(s.multiplet(1e-20)/5e-21,1.)
        self.assertAlmostEqual(s.umi_distinct(2,10**18),2.)
        self.assertAlmostEqual(s.collision_probability(2,10**18)/1e-18,1.)
        self.assertEqual(s.umi_distinct(0,1),0)
        self.assertEqual(s.umi_distinct(7,1),1)
        self.assertEqual(s.collision_probability(0,1),0)
        self.assertEqual(s.collision_probability(5,4),1)
        self.assertEqual(s.collision_probability(10**6,10**6),1)
        self.assertEqual(s.collision_probability(1_000_000,10**330),5e-319)
        self.assertEqual(s.poisson(s.Random(1),1e-20),0)
        self.assertEqual(s.poisson(s.Random(1),0),0)
        for value in (-1,701,float('nan'),float('inf'),True):
            with self.subTest(value=value),self.assertRaises(ValueError):s.poisson(s.Random(1),value)
        with self.assertRaises(ValueError):s.collision_probability(1_000_001,10**20)
        for value in (0,-1,float('nan'),float('inf'),True):
            with self.subTest(value=value),self.assertRaises(ValueError):s.multiplet(value)

    def test_scaled_probabilities_and_graph(self):
        self.assertEqual(s.gaussian_affinities([1e200,1e200],1),[.5,.5])
        self.assertEqual(s.gaussian_affinities([1.,2.],1e-200),[1.,0.])
        self.assertEqual(s.gaussian_affinities([1.,1.,2.],1e-200),[.5,.5,0.])
        self.assertAlmostEqual(s.gaussian_affinities([1e200,2e200],1e200)[0],.8175744762)
        self.assertEqual(s.captured_proportions([.5,.5,0.],[5e-324,5e-324,1.]),[.5,.5,0.])
        self.assertTrue(all(math.isfinite(x) for x in s.normalize([10**308,10**308],1e308)))
        self.assertAlmostEqual(s.normalize([10**308,10**308],1e308)[0],math.log1p(5e307))
        self.assertEqual(s.bound_fraction(1e308,1e308),.5)
        self.assertEqual(s.velocity_spliced(1e308,1e308,1e308,1e308),0.)
        with self.assertRaises(ValueError):s.velocity_spliced(1e308,1.,1e308,1.)
        with self.assertRaises(ValueError):s.donor_lr_scores([(1e308,1e308)])
        with self.assertRaises(ValueError):s.distances([('a','b',1e308),('b','c',1e308)],'a')
        # The overflow-length route is not the shortest; do not reject a representable shortest path.
        self.assertEqual(s.distances([('a','b',1e308),('b','c',1e308),('a','c',2)],'a')['c'],2)
        self.assertEqual(s.distances([('a','b',1)],'a',nodes=['c'])['c'],float('inf'))
        for value in (-1,float('nan'),float('inf'),True):
            with self.subTest(value=value),self.assertRaises(ValueError):s.modularity([(1,2)],{1:0,2:0},value)
        with self.assertRaises(ValueError):s.qc([1,2],(0.0,))
        with self.assertRaises(ValueError):s.qc([1,2],(True,))
        with self.assertRaises(ValueError):s.annotate([1]*10,float('nan'))
        with self.assertRaises(ValueError):s.retain([1]*10,max_mito=float('nan'))
        with self.assertRaises(ValueError):s.scientific([])
