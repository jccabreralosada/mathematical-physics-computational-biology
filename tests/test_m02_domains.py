"""Numerical domain cases; artificial values, not cell physiology."""
import math, unittest
from labs.M02 import model as m

class M02Domains(unittest.TestCase):
    def test_geometry_and_capacity(self):
        with self.assertRaises(ValueError): m.sphere(float('nan'))
        with self.assertRaises(ValueError): m.sphere(1e308)
        self.assertEqual(m.flux_capacity(1e308,1e308,3),(3,1))
        self.assertEqual(m.mask_metrics([[0]],[[0]],1,1e308),((0,0,0,1),0,None))

    def test_relaxation_and_parallel_rc(self):
        self.assertEqual(m.relaxation(0,1,1e308,0,1),0)
        self.assertAlmostEqual(m.relaxation(1e-17,3,1)/1e-17,1)
        self.assertGreater(m.relaxation(800,3,1,1e308,0),0)
        self.assertAlmostEqual(m.relaxation(800,3,1,1e308,0)/float('3.667874584177687e-40'),1,places=10)
        v,eq,tau=m.parallel_rc(1,0,1e308,[1e308,1e308],[1,3])
        self.assertEqual((eq,tau),(2,.5));self.assertAlmostEqual(v,2*(1-math.exp(-2)))
        self.assertEqual(m.parallel_rc(0,1,1e308,[1e308,1e308],[1,3]),(1,2,.5))

    def test_nernst_and_diffusion(self):
        v=m.nernst(1e308,1e-308,1)
        self.assertTrue(math.isfinite(v))
        self.assertAlmostEqual(v,-m.nernst(1e-308,1e308,1))
        self.assertAlmostEqual(m.electrochemical(1e308,1e-308,1,v),0,places=7)
        self.assertAlmostEqual(m.diffusion_time(1e154,1e308),.5)
        with self.assertRaises(ValueError): m.nernst(1,1,float('inf'))
        with self.assertRaises(ValueError): m.osmotic_pressure(1,-1)

    def test_binding_and_fates(self):
        self.assertEqual(m.occupancy(1e308,1e308),.5)
        self.assertEqual(m.binding_kinetics(1,1e308,1e308,1e308),1.)
        self.assertEqual(m.binding_kinetics(0,1e308,1e308,1e308,.4),.4)
        self.assertEqual(m.endosomal_fates(1,20,1e308,1e308),(0,10,10))
        self.assertEqual(m.endosomal_fates(0,20,1e308,1e308),(20,0,0))
        self.assertAlmostEqual(sum(m.endosomal_fates(.1,1000,.12,.08)),1000)
        with self.assertRaises(ValueError): m.occupancy(float('nan'),1)

    def test_signal_and_growth(self):
        self.assertAlmostEqual(m.signal(1e-17,2,1)/2e-17,1)
        self.assertEqual(m.signal(0,1e308,1e-308),0)
        self.assertAlmostEqual(m.signal(1e-308,1e308,1e-308),1)
        self.assertEqual(m.growth(1e308,0,1e308,0),0)
        self.assertTrue(math.isfinite(m.growth(800,1e-308,1,0)))
        with self.assertRaises(ValueError): m.growth(1000,1,1,0)
        with self.assertRaises(ValueError): m.signal(1,1,1,-1)

    def test_turnover_and_window(self):
        n,h,b,d=m.turnover_events(4,1000,.4,.3)
        self.assertAlmostEqual(n-1000,b-d)
        self.assertAlmostEqual(h,4918.2469764127)
        self.assertEqual(m.turnover_events(1e308,0,1e308,0),(0,0,0,0))
        self.assertAlmostEqual(m.marker_ratio(.3,1e-308,.5),.15)
        self.assertEqual(m.marker_ratio(0,1e308,1e308),0)
        self.assertEqual(m.turnover_events(1,1,1e308,1e308),(1,1,1e308,1e308))
        self.assertEqual(m.rc_euler(1,1,1e-308,1e308,1),1)
        self.assertEqual(m.walk_msd(0,5,1e308),0)

    def test_cycle_age_extremes(self):
        self.assertGreater(m.cycle_age_boundary(5e-324,1e308),0)
        self.assertAlmostEqual(m.cycle_age_boundary(1,1e308)/1e308,1)
        self.assertEqual(m.cycle_age_fraction(1e308,1e308),1)
        self.assertGreater(m.cycle_age_fraction(5e-324,1),0)
