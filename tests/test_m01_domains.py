import math
import unittest
from labs.M01 import model as m

class DomainTests(unittest.TestCase):
    def test_mass_kinetics_and_dilution(self):
        self.assertEqual(m.dilution(1e308,1e308,1e308),1e308)
        self.assertEqual(m.velocity(1e308,1e308,12),6)
        self.assertEqual(m.velocity(0,1e308,1e308),0)
        with self.assertRaises(ValueError): m.moles(1e308,1e-308)
        with self.assertRaises(ValueError): m.fraction(True,1)
        with self.assertRaises(ValueError): m.moles(10**1000,1)
        self.assertEqual(m.complex_fraction(1,1e308,1,1,1e308),1)
        self.assertEqual(m.complex_fraction(0,1e308,1,1,1e308),0)

    def test_acid_and_buffer(self):
        self.assertTrue(math.isclose(m.weak_acid(1e-308,1e308),1,rel_tol=1e-14))
        self.assertTrue(math.isclose(m.weak_acid_with_water(1e-308,1e308),1,rel_tol=1e-13))
        self.assertEqual(m.weak_acid_with_water(1e-308,0,1e-300),1e-150)
        self.assertTrue(math.isclose(m.buffer_capacity(1e308,6,6),math.log(10)/4*1e308,rel_tol=1e-14))
        self.assertGreater(m.buffer_capacity(1e308,400,0),0)
        self.assertEqual(m.amino_fractions(1e308,1e308,1e308),(1/3,)*3)

    def test_calibration_and_tracer(self):
        self.assertEqual(m.standard_addition(1,1e-308,2e-308,0,1e-308),(1e-308,1e308))
        self.assertEqual(m.born_transfer(1e308,1,80,80),0)
        self.assertEqual(m.tracer_flux(1e-308,1e308,.8,0),0)
        self.assertEqual(m.tracer_fraction(1e308,1e308,1e308,.8),.8)
        self.assertEqual(m.tracer_fraction(0,1e-308,1e308,.8,.1),.1)

    def test_balance_and_regression(self):
        with self.assertRaises(ValueError): m.metabolic_balance(1e308)
        with self.assertRaises(ValueError): m.atp_estimate(1e308,'malate_aspartate')
        self.assertEqual(m.proton_energy(1e308,0,0),0)
        self.assertEqual(m.gibbs_reaction(5,1e308,1),5)
        with self.assertRaises(ValueError): m.steady_state(1e308,1e-308)
        self.assertEqual(m.approach_steady_state(0,1e308,1e-308,2),2)
        self.assertAlmostEqual(m.approach_steady_state(1e-308,1e308,1e-308,0),1)
        self.assertTrue(math.isclose(m.assay_rate([1e308,1.1e308],[1,2],[0,0],1)[0],1e-307,rel_tol=1e-14))
        self.assertEqual(m.assay_rate([1e308,1.1e308],[1,2],[0,0],1)[1],0)

    def test_survival_avoid_cancellation(self):
        self.assertTrue(math.isclose(m.approach_steady_state(40,0,1,1e308),1e308*math.exp(-40),rel_tol=1e-14))
        self.assertGreater(m.approach_steady_state(800,0,1,1e308),0)
        self.assertTrue(math.isclose(m.tracer_fraction(40,1,1,0,1),math.exp(-40),rel_tol=1e-14))

    def test_remaining_domain_and_charge_plateau(self):
        self.assertAlmostEqual(m.peptide_pi([90],[-70]),10,places=10)
        self.assertAlmostEqual(m.peptide_pi([-90,-90],[90]),math.log10(2)/2,places=10)
        with self.assertRaises(ValueError): m.peptide_pi([1e308],[1e308])
        self.assertEqual(m.pc_chain_pairs(34,10**20),[])
        with self.assertRaises(ValueError): m.pc_mass(10**400,1)
        with self.assertRaises(ValueError): m.complement(123)
        with self.assertRaises(ValueError): m.atp_estimate(1,'unknown')
        self.assertEqual(m.respiration_metrics(1e308,1e308,1e308,0)['reserve'],0)

    def test_independent_transfer_cases(self):
        self.assertEqual(m.standard_addition(.5,92,132,12,.25),(80.,4.))
        self.assertEqual(m.standard_addition(1,92,172,12,.25),(80.,4.))
        h=m.weak_acid_with_water(1e-5,1e-9)
        self.assertAlmostEqual(-math.log10(h),6.9978501417,places=9)
        self.assertGreater(-math.log10(m.weak_acid(1e-5,1e-9)),9.)
        self.assertTrue(math.isclose(h,1e-14/h+1e-9*1e-5/(1e-5+h),rel_tol=1e-12))
        self.assertEqual(m.pc_chain_pairs(36,2),[
            ((16,0),(20,2)),((16,1),(20,1)),((16,2),(20,0)),
            ((18,0),(18,2)),((18,1),(18,1))])
        self.assertAlmostEqual(m.pc_mass(36,2)[0],785.59345566673,places=8)
        self.assertAlmostEqual(m.pc_mass(36,2)[1],786.60073213335,places=8)
        s=[.1,.2,.4]; y=[.47619,.90909,1.66667]
        rss=lambda km,vm: sum((m.velocity(x,km,vm)-v)**2 for x,v in zip(s,y))
        self.assertAlmostEqual(rss(2,10),1.2164314762e-11,places=15)
        self.assertAlmostEqual(rss(4,20),.0249648429989,places=12)
        self.assertGreater(m.velocity(10,4,20)-m.velocity(10,2,10),5)

    def test_independent_flux_and_ocr_sensitivity(self):
        j=m.tracer_flux(4,8,.75,.45)
        self.assertAlmostEqual(j,-2*math.log(.4),places=12)
        self.assertAlmostEqual(m.tracer_fraction(4,8,j,.75),.45,places=12)
        self.assertAlmostEqual(m.tracer_flux(4,8,1,.45),-2*math.log(.55),places=12)
        self.assertAlmostEqual((8/(4*(.75-.74)))/(8/(4*(.75-.45))),30.)
        with self.assertRaises(ValueError):m.tracer_flux(4,8,.75,.75)
        r=m.respiration_metrics(90,52,130,12)
        self.assertEqual([r[k] for k in ('mito_basal','atp_linked','leak','maximum','reserve')],[78,38,40,118,40])
        self.assertAlmostEqual(r['coupling'],38/78)
        self.assertEqual((90-18)-(52-12),32)
        with self.assertRaises(ValueError):m.respiration_metrics(12,12,130,12)
