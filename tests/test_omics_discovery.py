import random
import unittest
from labs.M10.discovery_omics import (
    agreement, bulk, contrasts, poisson, run, summary, two_means,
)

class OmicsDiscoveryTest(unittest.TestCase):
    def test_exact_contrasts(self):
        # Exact expected counts, imbalanced, beta 5 and batch effect 15.
        rows=[(c,b,20+5*c+15*b)
              for c,b,n in [(0,0,4),(0,1,2),(1,0,2),(1,1,4)]
              for _ in range(n)]
        self.assertEqual(contrasts(rows),(10,5))
        self.assertEqual(contrasts([(0,0,20),(1,1,40)]),(20,None))
        self.assertIsNone(bulk(random.Random(1),5,15,"confounded")[1])

    def test_clusters(self):
        labels=two_means([(0,0),(0,0),(9,9),(9,9)],random.Random(5))
        # Random identical initial centers can fail explicitly, never invent a label.
        if labels is None:
            labels=two_means([(0,0),(9,9)],random.Random(1))
            self.assertEqual(agreement(labels,[0,1]),1)
        else:
            self.assertEqual(agreement(labels,[0,0,1,1]),1)
        self.assertEqual(agreement([0,1,1],[1,0,0]),1)
        self.assertIsNone(two_means([(0,0),(0,0)],random.Random(1)))
        self.assertIsNone(agreement(None,[0,1]))

    def test_repeatability_and_zero(self):
        self.assertEqual(poisson(random.Random(1),0),0)
        with self.assertRaises(ValueError):
            poisson(random.Random(1),-1)
        self.assertEqual(run(1,3),run(1,3))
        rows=summary(run(42,100))
        r=next(x for x in rows if x[:4]==("bulk",5,15,"imbalanced"))
        self.assertLess(abs(r[5]-10),4*r[6])
        self.assertLess(abs(r[8]-5),4*r[9])
        r=next(x for x in rows if x[:4]==("cells",0,15,"1.0"))
        self.assertGreater(r[8],r[5])
