import random
import unittest
from labs.M07.discovery import mutate, coverage, experiment, summarize

class DiscoveryTests(unittest.TestCase):
    def test_limits(self):
        r = random.Random(4)
        self.assertEqual(mutate("ACGT",0,r),"ACGT")
        self.assertTrue(all(a!=b for a,b in zip("ACGT",mutate("ACGT",1,r))))
        self.assertEqual(coverage(20,0,5,r),0)
        self.assertEqual(coverage(20,1,20,r),1)
        with self.assertRaises(ValueError): mutate("N",.5,r)
        with self.assertRaises(ValueError): coverage(20,1,21,r)

    def test_reproducibility(self):
        self.assertEqual(experiment(42,5),experiment(42,5))
        for kind,x,estimate,se,truth in summarize(experiment()):
            self.assertLessEqual(abs(estimate-truth),4*se+1e-12)
