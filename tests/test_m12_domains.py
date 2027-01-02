import math
import unittest
from labs.M12 import model as m


class M12DomainTests(unittest.TestCase):
    def test_thermodynamics_scaled(self):
        expected=1/(1+math.exp(1/8.314))
        self.assertAlmostEqual(m.folded_fraction(1e308,1e308),expected)
        self.assertAlmostEqual(m.folded_fraction(-1e308,1e308),1-expected)
        self.assertEqual(m.folded_fraction(1e308,5e-324),0.)
        self.assertEqual(m.folded_fraction(-1e308,5e-324),1.)
        self.assertEqual(m.folding_kinetics(1e308,1e308),(.5,5e-309))
        self.assertEqual(m.folding_kinetics(0,1e308),(0.,1e-308))
        with self.assertRaises(ValueError):m.folding_kinetics(5e-324,0)
        for value in (True,float('inf'),float('nan')):
            with self.subTest(value=value),self.assertRaises(ValueError):m.folded_fraction(value,298)
            with self.subTest(value=value),self.assertRaises(ValueError):m.folding_kinetics(value,1)

    def test_mass_and_cycle_ranges(self):
        self.assertEqual(m.modified_mass('A',[1e308,-1e308]),m.neutral_mass('A'))
        self.assertEqual(m.modified_mass('A',[1e308,1e308,-1e308]),1e308)
        with self.assertRaises(ValueError):m.modified_mass('A',[1e308,1e308])
        with self.assertRaises(ValueError):m.neutral_from_mz(1e308,2)
        with self.assertRaises(ValueError):m.mz(5e-324,1)
        with self.assertRaises(ValueError):m.neutral_mass(['A'])
        self.assertAlmostEqual(m.ppm(1.1e308,1e308),100000.,places=7)
        with self.assertRaises(ValueError):m.ppm(1e308,5e-324)
        self.assertEqual(m.dia_cycle(5e-324,1e308,0,.1),(1,.1))
        self.assertEqual(m.dia_cycle(.9,.3,0,1),(3,3.))
        self.assertEqual(m.dia_cycle(1.0000000000000002,1,0,1),(2,2.))
        with self.assertRaises(ValueError):m.dia_cycle(1e308,5e-324,0,1.)
        with self.assertRaises(ValueError):m.mz(True,1)
        with self.assertRaises(ValueError):m.match_peaks([True],[1],.1)
        with self.assertRaises(ValueError):m.qvalues([(True,False)])
        with self.assertRaises(ValueError):m.bh([True])

    def test_geometry_scaled_and_contacts(self):
        zero=(0,0,0); huge=(1e200,0,0); tiny=(1e-200,0,0)
        self.assertEqual(m.distance(huge,zero),1e200)
        self.assertEqual(m.distance(tiny,zero),1e-200)
        self.assertEqual(m.rmsd_aligned([huge],[zero]),1e200)
        self.assertEqual(m.rmsd_aligned([tiny],[zero]),1e-200)
        self.assertEqual(m.rmsd_aligned([(1e308,0,0),zero,zero,zero],[(-1e308,0,0),zero,zero,zero]),1e308)
        with self.assertRaises(ValueError):m.distance((1e308,0,0),(-1e308,0,0))
        self.assertEqual(m.contacts([(1e308,0,0),(-1e308,0,0)],1e308),set())
        self.assertEqual(m.contacts([zero,tiny],1e-200),{(0,1)})
        self.assertEqual(m.contacts([zero,tiny],5e-201),set())
        with self.assertRaises(ValueError):m.contacts([(True,0,0)],1.)

    def test_one_pass_iterables(self):
        rows = [(2., False), (1., True), (1., False)]
        self.assertEqual(m.qvalues(iter(rows)), m.qvalues(rows))
        self.assertEqual(m.qvalues(iter([])), ([], []))
        p = [.01, .05, 1., 0.]
        self.assertEqual(m.bh(iter(p)), m.bh(p))
        self.assertEqual(m.bh(iter([])), [])
        with self.assertRaises(ValueError):
            m.qvalues(iter([(True, False)]))
        with self.assertRaises(ValueError):
            m.bh(iter([.01, float('nan')]))
