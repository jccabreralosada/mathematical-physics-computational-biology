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
    def test_u03_processing_identifiability_and_flux(self):
        for k,pre,mature in ((.5,10,50),(1.5,5,75)):
            p,m,flux,loss=processing_equilibrium(10,k,.5,.1)
            self.assertEqual(p,pre)
            self.assertEqual(m,mature)
            self.assertAlmostEqual(flux+loss,10)
            self.assertAlmostEqual(flux,.1*m)
        self.assertEqual(processing_equilibrium(10,0,.5,.1)[1],0)
        self.assertEqual(processing_equilibrium(10,.5,0,.1)[1],100)
        with self.assertRaises(ValueError): processing_equilibrium(10,0,0,.1)
        self.assertEqual(calibrated_isoforms(100,70),(70,30))
        self.assertEqual(calibrated_isoforms(100,25),(25,75))
        self.assertEqual(calibrated_isoforms(0,0),(0,0))
        with self.assertRaises(ValueError): calibrated_isoforms(100,110)
        for d,expected in ((.1,79.9152801787456),(.2,59.39941502901618)):
            m,p=coupled_step(8,.2,.5,d,10)
            self.assertAlmostEqual(m,40*(1-exp(-2)))
            self.assertAlmostEqual(p,expected)
            # Independent numerical midpoint quadrature of the convolution.
            h=10/10000
            q=.5*h*sum(exp(-d*(10-(i+.5)*h))*40*(-expm1(-.2*(i+.5)*h)) for i in range(10000))
            self.assertAlmostEqual(q,p,places=5)
            self.assertEqual(coupled_step(8,.2,.5,d,0),(0,0))
            self.assertAlmostEqual(coupled_step(8,.2,.5,d,1000)[1],20/d)
        self.assertAlmostEqual(coupled_step(8,.2,.5,.2+1e-12,10)[1],59.39941502901618,places=8)
        t=1e-8
        self.assertAlmostEqual(coupled_step(8,.2,.5,.1,t)[1]/(2*t*t),1,places=7)
        self.assertEqual(completed_flux(6,2),3)
        self.assertEqual(completed_flux(6,4),1.5)
        self.assertEqual(completed_flux(0,2),0)
        with self.assertRaises(ValueError): completed_flux(1,0)
    def test_u04_binding_and_methylation_controls(self):
        c=finite_site_complex(10,12,4)
        self.assertAlmostEqual(c,6)
        self.assertAlmostEqual((10-c)*(12-c)/c,4)
        self.assertEqual(finite_site_complex(0,12,4),0)
        self.assertEqual(finite_site_complex(10,0,4),0)
        self.assertAlmostEqual(finite_site_complex(10,1e-7,4)/1e-7,10/14)
        with self.assertRaises(ValueError): finite_site_complex(10,12,0)
        p=competitive_states(4,1)
        self.assertAlmostEqual(sum(p),1)
        self.assertAlmostEqual(p[1],2/3)
        self.assertAlmostEqual(competitive_states(4,0)[1],.8)
        self.assertEqual(competitive_states(0,0),(1,0,0))
        self.assertAlmostEqual(methylation_dilution(.8,.9,3),.6859)
        self.assertAlmostEqual(methylation_dilution(.8,0,3),.1)
        self.assertAlmostEqual(methylation_dilution(.8,1,999),.8)
        self.assertEqual(methylation(.3,0,0,100),.3)
        self.assertAlmostEqual(methylation(.8,.03,.01,50)-methylation(.2,.03,.01,50),.6*exp(-2))
        self.assertAlmostEqual(recover_rate(.59,.95,.05),.6)
        for w,f,q in ((.2,.26,.284),(.6,.58,.572)):
            self.assertAlmostEqual(methylation_mixture(w,.9,.1),f)
            self.assertAlmostEqual(positive_rate(f,.95,.05),q)
        with self.assertRaises(ValueError): methylation_mixture(1.1,.9,.1)
    def test_genetics(self):
        self.assertEqual(cross("Aa","Aa"),{"AA":.25,"Aa":.5,"aa":.25})
        self.assertEqual(linkage(.1)["AB"],.45)
        self.assertEqual(linkage(.1,False)["AB"],.05)
        self.assertAlmostEqual(sum(linkage(.2).values()),1)
        self.assertAlmostEqual(bayes(.1,.8,.2),4/13)
        self.assertAlmostEqual(binomial(4,2,.25),.2109375)
    def test_u05_linkage_and_penetrance(self):
        peak=linkage_loglik(40,200,.2)
        self.assertAlmostEqual(peak-linkage_loglik(40,200,.5),38.5489514043515)
        for r in (.01,.1,.19,.21,.3,.5):
            self.assertLess(linkage_loglik(40,200,r),peak)
        self.assertEqual(linkage_loglik(0,200,0),0)
        self.assertEqual(linkage_loglik(1,200,0),-float("inf"))
        self.assertAlmostEqual(observed_recombination(.2,.5,1),1/9)
        self.assertAlmostEqual(observed_recombination(.2,.5,.5),.2)
        with self.assertRaises(ValueError): observed_recombination(.2,0,0)
        with self.assertRaises(ValueError): linkage_loglik(201,200,.2)
        p=[.25,.5,.25]; s=[.05,.1,.8]
        for present,a in ((True,.2/.2625),(False,.05/.7375)):
            post=phenotype_posterior(p,s,present)
            self.assertAlmostEqual(sum(post),1)
            self.assertAlmostEqual(post[-1],a)
        self.assertAlmostEqual(phenotype_posterior(p,[positive_rate(x,.9,.05) for x in s])[-1],.6681922196796338)
        self.assertEqual(phenotype_posterior(p,[.5]*3),p)
        with self.assertRaises(ValueError): phenotype_posterior(p,[0]*3)
        with self.assertRaises(ValueError): phenotype_posterior([.4,.4],[.5,.5])
    def test_measurement(self):
        self.assertEqual(amplification(100,1,5),3200)
        self.assertEqual(relative_cq(-2),4)
    def test_notebook(self):
        nb=json.loads((Path(__file__).parents[1]/"labs/M03/M03.ipynb").read_text())
        self.assertEqual(sum(c["cell_type"]=="code" for c in nb["cells"]),7)
        self.assertTrue(all(c["execution_count"] for c in nb["cells"] if c["cell_type"]=="code"))
