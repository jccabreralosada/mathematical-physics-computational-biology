import unittest,math
from labs.M02 import model as m
class TestM02(unittest.TestCase):
    def test_geometry(self):
        a,v,r=m.sphere(5);self.assertAlmostEqual(a/v,r);self.assertEqual(r,.6)
        self.assertGreater(m.relaxation(30,5,.1),m.relaxation(30,15,.1))
    def test_nernst(self):
        e=m.nernst(145,12,1)
        self.assertAlmostEqual(m.electrochemical(145,12,1,e),0)
        self.assertAlmostEqual(m.nernst(145,12,-1),-e)
        self.assertAlmostEqual(m.nernst(12,145,1),-e)
    def test_diffusion(self):
        self.assertEqual(m.diffusion_time(10,2),25)
        self.assertAlmostEqual(m.walk_msd(100,5000),100,delta=7)
    def test_signal(self):
        self.assertEqual(m.occupancy(10,10),.5)
        self.assertAlmostEqual(m.signal(100,2,.5),4)
    def test_growth(self):
        self.assertAlmostEqual(m.growth(24,800,math.log(2)/24,0),1600)
        self.assertAlmostEqual(m.growth(5,1000,.4,.3),m.growth(5,1000,.15,.05))
    def test_meiosis(self):
        self.assertEqual(len(set(m.orientations(3))),8)
    def test_recovery(self):
        self.assertAlmostEqual(m.renewal(0,250,50,.1),250)
        self.assertGreater(m.renewal(5,250,100,.2),m.renewal(5,250,50,.1))
