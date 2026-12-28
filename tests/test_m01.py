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
    def test_u02_water_and_pc(self):
        ka,kw=1e-5,1e-14
        for c,expected in [(.01,3.50686649),(1e-6,6.03336882),(1e-8,6.97851982),(0,7)]:
            h=m.weak_acid_with_water(ka,c,kw)
            a=c/(1+h/ka)
            self.assertAlmostEqual(-math.log10(h),expected,places=7)
            self.assertAlmostEqual((h-kw/h-a)/h,0,places=10)
            self.assertGreaterEqual(c-a,0)
        self.assertGreater(-math.log10(m.weak_acid(ka,1e-8)),7)
        self.assertEqual(m.pc_chain_pairs(34,1),[((14,0),(20,1)),((14,1),(20,0)),((16,0),(18,1)),((16,1),(18,0))])
        self.assertAlmostEqual(m.pc_mass(34,1)[0],759.5778056,places=6)
        self.assertAlmostEqual(m.pc_mass(34,1)[1],760.5850821,places=6)
        self.assertAlmostEqual(m.pc_mass(34,1)[1]-m.pc_mass(34,2)[1],2.01565006446)
        for fn,args in [(m.weak_acid_with_water,(ka,-1)),(m.pc_mass,(34,-1)),(m.pc_chain_pairs,(34,1.2))]:
            with self.assertRaises(ValueError):fn(*args)
    def test_u03_charge_and_assay(self):
        for basic,acidic,charge,pi in [
            ((8,),(3.1,3.9,3.9),-2.089195819,3.288541960),
            ((8,10.5,10.5),(3.1,),1.908584530,10.502721056),
            ((8,),(3.1,),-.090783214,5.55)]:
            self.assertAlmostEqual(m.peptide_charge(7,basic,acidic),charge,places=8)
            self.assertAlmostEqual(m.peptide_pi(basic,acidic),pi,places=8)
            self.assertAlmostEqual(m.peptide_charge(pi,basic,acidic),0,places=7)
            self.assertAlmostEqual(m.peptide_charge(-100,basic,acidic),len(basic))
            self.assertAlmostEqual(m.peptide_charge(100,basic,acidic),-len(acidic))
        rate,residual=m.assay_rate([0,1,2],[.2,.225,.25],[.1,.105,.11],.005)
        self.assertAlmostEqual(rate,4);self.assertAlmostEqual(residual,0)
        self.assertAlmostEqual(m.assay_rate([0,1,2],[.2,.225,.25],[0,0,0],.005)[0],5)
        self.assertGreater(m.assay_rate([0,1,2],[.2,.225,.26],[.1,.105,.11],.005)[1],0)
        with self.assertRaises(ValueError):m.assay_rate([0,0],[1,2],[0,0],.005)
        with self.assertRaises(ValueError):m.peptide_pi((),(3.1,))
    def test_u04_tracer_and_ocr(self):
        for j in (1,5):
            f=m.tracer_fraction(2,10,j,.8)
            self.assertGreater(f,0);self.assertLess(f,.8)
            self.assertAlmostEqual(m.tracer_flux(2,10,.8,f),j)
            self.assertAlmostEqual(m.tracer_fraction(math.log(2)*10/j,10,j,.8),.4)
        self.assertEqual(m.tracer_fraction(4,10,0,.8,.1),.1)
        self.assertAlmostEqual(m.tracer_fraction(1000,10,5,.8),.8)
        with self.assertRaises(ValueError):m.tracer_flux(2,10,.8,.8)
        with self.assertRaises(ValueError):m.tracer_fraction(0,0,1,.8)
        for vals,expected in [((100,40,150,15),(60,25,135,50)),((100,70,120,15),(30,55,105,20))]:
            d=m.respiration_metrics(*vals)
            self.assertEqual(d['mito_basal'],85)
            self.assertEqual(tuple(d[k] for k in ('atp_linked','leak','maximum','reserve')),expected)
            self.assertEqual(d['atp_linked']+d['leak'],d['mito_basal'])
            self.assertAlmostEqual(d['coupling'],expected[0]/85)
        with self.assertRaises(ValueError):m.respiration_metrics(15,15,30,15)
        self.assertEqual(m.respiration_metrics(100,40,90,15)['reserve'],-10)
