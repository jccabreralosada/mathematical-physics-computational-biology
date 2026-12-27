import importlib.util
import math
import unittest
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'labs/M01/model.py'
spec=importlib.util.spec_from_file_location('model',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class M01Tests(unittest.TestCase):
    def test_dilution(self): self.assertAlmostEqual(m.dilution(.2,.025,50),6.25)
    def test_fraction(self): self.assertEqual(m.fraction(6,6),.5);self.assertAlmostEqual(m.fraction(7,6),10/11)
    def test_buffer(self): self.assertAlmostEqual(m.buffer(5,3,7),5.367976785)
    def test_weak_acid(self):
        x=m.weak_acid(1e-5,.1);self.assertAlmostEqual(x*x/(.1-x),1e-5,places=12)
    def test_complement(self): self.assertEqual(m.complement('AGTCC'),'GGACT')
    def test_velocity(self): self.assertAlmostEqual(m.velocity(2,2,12),6);self.assertEqual(m.velocity(0,2,12),0)
    def test_fit(self):
        ss=[.2,.5,1,2,4,10]; ys=[m.velocity(s,2,12) for s in ss];err,k,v=m.fit_grid(ss,ys);self.assertAlmostEqual(err,0);self.assertEqual((k,v),(2,12))
    def test_metabolism(self):
        b=m.metabolic_balance(3);self.assertEqual(b['pyruvate']*3,b['glucose']*6);self.assertEqual(b['atp_gross']-b['atp_invest'],b['atp_glycolysis']);self.assertEqual(b['co2'],18)
    def test_shuttles(self): self.assertEqual(m.atp_estimate(1,'malate_aspartate'),32);self.assertEqual(m.atp_estimate(1,'glycerol_phosphate'),30)
    def test_proton(self): self.assertAlmostEqual(m.proton_energy(310,.5,-.15),-17.44,places=2)
    def test_flow(self): self.assertEqual(m.steady_state(4,2),(2,4));self.assertEqual(m.steady_state(8,4),(2,8))
    def test_invalid(self):
        with self.assertRaises(ValueError):m.buffer(5,0,2)
        with self.assertRaises(ValueError):m.velocity(-1,2,12)
    def test_domains_and_extremes(self):
        self.assertEqual(m.fraction(1000,0),1)
        self.assertEqual(m.fraction(-1000,0),0)
        self.assertEqual(m.complement('agtcc'),'GGACT')
        for fn,args in [(m.moles,(1,0)),(m.dilution,(.1,.2,50)),(m.weak_acid,(0,.1)),(m.complement,('AN',)),(m.proton_energy,(0,.5,-.15)),(m.steady_state,(4,0)),(m.velocity,(float('nan'),2,12))]:
            with self.subTest(fn=fn.__name__), self.assertRaises(ValueError): fn(*args)
    def test_depth_models(self):
        self.assertAlmostEqual(m.buffer_capacity(.04,6,6),.04*math.log(10)/4)
        self.assertGreater(m.buffer_capacity(.04,6,6),m.buffer_capacity(.04,7,6))
        c,z,a=m.amino_fractions(6,2,10)
        self.assertAlmostEqual(c,a);self.assertAlmostEqual(c+z+a,1)
        self.assertEqual(m.amino_fractions(-1000,2,10),(1.,0.,0.))
        self.assertEqual(m.amino_fractions(1000,2,10),(0.,0.,1.))
        self.assertEqual(m.complex_fraction(0,2,1,3,3),0)
        self.assertAlmostEqual(m.complex_fraction(.3,2,1,3,3),.6*(1-math.exp(-3)))
        self.assertAlmostEqual(m.gibbs_reaction(5,298,1),5)
        self.assertLess(m.gibbs_reaction(5,298,.01),0)
        self.assertAlmostEqual(m.approach_steady_state(1,6,3,0),2*(1-math.exp(-3)))
        self.assertAlmostEqual(m.approach_steady_state(0,6,3,1),1)
    def test_u01_calibration_and_born(self):
        self.assertEqual(m.standard_addition(.5,130,190,10,.2),(120,5))
        self.assertEqual(m.standard_addition(1,130,250,10,.2),(120,5))
        self.assertAlmostEqual(m.standard_addition(.5,130,190,0,.2)[1],130/24)
        with self.assertRaises(ValueError):m.standard_addition(.5,130,130,10,.2)
        x=m.born_transfer(1,.1,80,4)
        self.assertAlmostEqual(x,165,delta=.1)
        self.assertAlmostEqual(m.born_transfer(1,.14,80,4),x*.1/.14)
        self.assertAlmostEqual(m.born_transfer(2,.1,80,4),4*x)
        self.assertEqual(m.born_transfer(0,.1,80,4),0)
        self.assertEqual(m.born_transfer(1,.1,80,80),0)
        self.assertAlmostEqual(m.born_transfer(1,.1,4,80),-x)
        with self.assertRaises(ValueError):m.born_transfer(1,0,80,4)
