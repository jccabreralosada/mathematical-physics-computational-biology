import unittest
import json
from pathlib import Path
from labs.M03.model import *

class M03Tests(unittest.TestCase):
    def test_sequence(self):
        self.assertEqual(reverse_complement("ATGCCG"), "CGGCAT")
        self.assertAlmostEqual(gc("ATGCCG"), 2/3)
        self.assertEqual(transcript("TTACGCCAT",True),"AUGGCGUAA")
        self.assertEqual(translate("AUGGCUUAA"),"MA")
        self.assertEqual(translate("TAAGGG"),"")
        with self.assertRaises(ValueError): translate("AT")
        self.assertEqual(interval(101,106),(100,106))
        self.assertEqual(overlap((100,106),(103,110)),3)
    def test_u01_quantitative_controls(self):
        for c in (1e-6, 2e-6, 1e-5):
            f = duplex_fraction(1e6, c)
            self.assertAlmostEqual(f / (c*(1-f)**2), 1e6, places=7)
        self.assertEqual(duplex_fraction(0, 1e-6), 0)
        self.assertAlmostEqual(duplex_fraction(1e6, 2e-6), .5)
        self.assertAlmostEqual(duplex_fraction(1e6, 1e-5), .729843788)
        self.assertAlmostEqual(duplex_fraction(1e300, 1), 1)
        with self.assertRaises(ValueError): duplex_fraction(1, 0)
        self.assertAlmostEqual(calibrated_concentration(.42, .02, .02), 20)
        self.assertAlmostEqual(calibrated_concentration(.12, .02, .02), 5)
        self.assertAlmostEqual(calibrated_concentration(.42, .02, .02, .12), 14)
        with self.assertRaises(ValueError): calibrated_concentration(.42, .02, 0)
        exons = [(100,160), (220,280), (400,490)]
        self.assertEqual(exonic_overlap(exons,(145,245)), 40)
        self.assertEqual(exonic_overlap(exons[::2],(145,245)), 15)
        self.assertEqual(exonic_overlap(exons,(160,220)), 0)
        self.assertEqual(interval(5284832,5286439), (5284831,5286439))
        with self.assertRaises(ValueError): exonic_overlap([(0,5),(4,7)],(0,7))
        self.assertEqual([counts_per_million(n,t) for n,t in [(120,1000000),(240,2000000),(360,2000000)]],[120,120,180])
        self.assertEqual(counts_per_million(0,20), 0)
        with self.assertRaises(ValueError): counts_per_million(0,0)
    def test_replication(self):
        self.assertEqual([hybrid(n) for n in range(1,4)],[1,.5,.25])
        self.assertAlmostEqual(error_probability(1000,.0001),1-.9999**1000)
        self.assertEqual(error_probability(0,1),0)
        self.assertAlmostEqual(vaf([.4,.6],[1,0],[3,2]),1/6)
    def test_u02_measurement_and_simulation(self):
        r=positive_rate(1e-5,.8,2e-6)
        self.assertAlmostEqual(r,9.99998e-6)
        self.assertAlmostEqual(recover_rate(r,.8,2e-6),1e-5)
        self.assertEqual(positive_rate(0,.8,.01),.01)
        self.assertEqual(positive_rate(1,.8,.01),.8)
        with self.assertRaises(ValueError): recover_rate(.1,.5,.5)
        with self.assertRaises(ValueError): recover_rate(.001,.8,.01)
        with self.assertRaises(ValueError): synthetic_variant_calls(0,.1,.8,.01,1)
        self.assertEqual(synthetic_variant_calls(30,0,1,0,1),{"TP":0,"FN":0,"FP":0,"TN":30})
        self.assertEqual(synthetic_variant_calls(30,1,0,1,1),{"TP":0,"FN":30,"FP":0,"TN":0})
        self.assertEqual(synthetic_variant_calls(30,1,1,0,1),{"TP":30,"FN":0,"FP":0,"TN":0})
        for p in (0,.001,.01,.05):
            n=100000
            d=synthetic_variant_calls(n,p,.8,.01,20261226)
            self.assertEqual(d,synthetic_variant_calls(n,p,.8,.01,20261226))
            self.assertEqual(sum(d.values()),n)
            theory=positive_rate(p,.8,.01)
            estimate=(d["TP"]+d["FP"])/n
            self.assertLess(abs(estimate-theory),4*sqrt(theory*(1-theory)/n))
    def test_expression(self):
        self.assertEqual(relaxation(0,6,.3,0),0)
        self.assertAlmostEqual(relaxation(0,6,.3,100),20)
        self.assertEqual(hill(2,2,3),.5)
        self.assertAlmostEqual(methylation(.2,.3,.1,100),.75)
    def test_genetics(self):
        self.assertEqual(cross("Aa","Aa"),{"AA":.25,"Aa":.5,"aa":.25})
        self.assertEqual(linkage(.1)["AB"],.45)
        self.assertEqual(linkage(.1,False)["AB"],.05)
        self.assertAlmostEqual(sum(linkage(.2).values()),1)
        self.assertAlmostEqual(bayes(.1,.8,.2),4/13)
        self.assertAlmostEqual(binomial(4,2,.25),.2109375)
    def test_measurement(self):
        self.assertEqual(amplification(100,1,5),3200)
        self.assertEqual(relative_cq(-2),4)
    def test_notebook(self):
        nb=json.loads((Path(__file__).parents[1]/"labs/M03/M03.ipynb").read_text())
        self.assertEqual(sum(c["cell_type"]=="code" for c in nb["cells"]),7)
        self.assertTrue(all(c["execution_count"] for c in nb["cells"] if c["cell_type"]=="code"))
