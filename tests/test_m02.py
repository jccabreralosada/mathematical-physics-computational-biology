import unittest,math
from labs.M02 import model as m
class TestM02(unittest.TestCase):
    def test_geometry(self):
        a,v,r=m.sphere(5);self.assertAlmostEqual(a/v,r);self.assertEqual(r,.6)
        self.assertGreater(m.relaxation(30,5,.1),m.relaxation(30,15,.1))
    def test_u01_capacity_and_segmentation(self):
        self.assertEqual(m.flux_capacity(3,12,6),(12,2))
        self.assertEqual(m.flux_capacity(6,12,6),(6,1))
        self.assertEqual(m.flux_capacity(9,12,6),(4,2/3))
        self.assertEqual(m.flux_capacity(3,12,12),(12,1))
        self.assertEqual(m.flux_capacity(3,0,6),(0,0))
        with self.assertRaises(ValueError): m.flux_capacity(0,12,6)
        image=[[1,1,2,1],[1,8,6,2],[2,5,7,1],[1,2,1,1]]
        ref=[[0,0,0,0],[0,1,1,0],[0,1,1,0],[0,0,0,0]]
        for t,expected in ((2,((4,4,0,8),.5,.5)),(5,((4,0,0,12),.25,1)),(7,((2,0,2,12),.125,.5))):
            self.assertEqual(m.mask_metrics(image,ref,t,.25),expected)
        self.assertEqual(m.mask_metrics([[0]],[[0]],1,.25),((0,0,0,1),0,None))
        self.assertEqual(m.mask_metrics([[1,0]],[[0,1]],1,.25),((0,1,1,0),.0625,0))
        with self.assertRaises(ValueError): m.mask_metrics([[1]],[[1,0]],1,.25)
        with self.assertRaises(ValueError): m.mask_metrics([[1]],[[2]],1,.25)
    def test_u02_closed_diffusion_osmosis_and_rc(self):
        c=[0,0,10,0,0]
        self.assertEqual(m.closed_diffusion_step(c,.4),[0,4,2,4,0])
        for _ in range(200):
            c=m.closed_diffusion_step(c,.4)
            self.assertAlmostEqual(sum(c),10)
            self.assertGreaterEqual(min(c),0)
        for x in c: self.assertAlmostEqual(x,2)
        self.assertEqual(m.closed_diffusion_step([2]*5,.5),[2]*5)
        self.assertEqual(m.closed_diffusion_step([2],.5),[2])
        with self.assertRaises(ValueError): m.closed_diffusion_step([0,10,0],.8)
        self.assertAlmostEqual(m.osmotic_volume_ratio(300,400,.2),.8)
        self.assertEqual(m.osmotic_volume_ratio(300,400),.75)
        self.assertEqual(m.osmotic_volume_ratio(300,300,.2),1)
        v,eq,tau=m.parallel_rc(5,-20,20,[3,1],[-90,60])
        self.assertAlmostEqual(v,-52.5+32.5/math.e)
        self.assertEqual((eq,tau),(-52.5,5))
        self.assertAlmostEqual(3*(eq+90)+(eq-60),0)
        self.assertEqual(m.parallel_rc(0,-20,20,[6,2],[-90,60]),(-20,-52.5,2.5))
        self.assertEqual(m.parallel_rc(10,-20,20,[0,0],[-90,60]),(-20,None,None))
        self.assertAlmostEqual(m.parallel_rc(0,-20,20,[3,.5],[-90,60])[1],-240/3.5)
        self.assertAlmostEqual(m.rc_euler(-20,-52.5,5,.005,1000),v,delta=.01)
        self.assertAlmostEqual(m.rc_euler(-20,-52.5,5,15,2),77.5)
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
    def test_u03_cohort_and_binding(self):
        e,c,g=m.endosomal_fates(5,1000,.12,.08)
        self.assertAlmostEqual(e,1000/math.e)
        self.assertAlmostEqual(e+c+g,1000)
        self.assertAlmostEqual(c/g,1.5)
        ee,cc,gg=m.endosomal_fates(5,1000,.08,.12)
        for a,b in zip((e,c,g),(ee,gg,cc)): self.assertAlmostEqual(a,b)
        self.assertEqual(m.endosomal_fates(5,1000,0,0),(1000,0,0))
        self.assertEqual(m.endosomal_fates(0,1000,.12,.08),(1000,0,0))
        self.assertAlmostEqual(m.endosomal_fates(5,1000,.24,.16)[0],1000*math.exp(-2))
        for kon,koff in ((.1,.2),(.02,.04)):
            theta=m.binding_kinetics(2,2,kon,koff)
            self.assertAlmostEqual(theta,.5*(1-math.exp(-2*(2*kon+koff))))
            self.assertAlmostEqual(m.binding_kinetics(2,0,kon,koff,theta),theta*math.exp(-2*koff))
            self.assertAlmostEqual(m.binding_kinetics(1000,2,kon,koff),.5)
        self.assertEqual(m.binding_kinetics(0,2,.1,.2,.4),.4)
        self.assertEqual(m.binding_kinetics(9,0,.1,0,.4),.4)
        with self.assertRaises(ValueError): m.binding_kinetics(1,2,.1,.2,1.1)
        x=m.finite_binding(2,2,5)
        self.assertAlmostEqual(x,(9-math.sqrt(65))/2)
        self.assertAlmostEqual((2-x)**2/x,5)
        self.assertEqual(m.finite_binding(0,2,5),0)
        self.assertAlmostEqual(m.finite_binding(2,2,1e-12),2,delta=2e-6)
        self.assertAlmostEqual(m.finite_binding(1,1e6,2),1,delta=3e-6)
    def test_u04_cycle_age_and_tetrads(self):
        self.assertAlmostEqual(m.cycle_age_boundary(.6,24),12.3497561485)
        self.assertAlmostEqual(m.cycle_age_boundary(0,24),0)
        self.assertAlmostEqual(m.cycle_age_boundary(1,24),24)
        for f in (0,.2,.6,.85,1):
            self.assertAlmostEqual(m.cycle_age_fraction(m.cycle_age_boundary(f,24),24),f)
        self.assertEqual(m.tetrad_counts(80,20),(180,180,20,20))
        self.assertEqual(m.tetrad_counts(0,100),(100,100,100,100))
        self.assertEqual(m.tetrad_counts(100,0),(200,200,0,0))
        sd,naive=m.tetrad_uncertainty(100,.2)
        self.assertAlmostEqual(sd,.02)
        self.assertAlmostEqual(naive,.015)
        self.assertEqual(m.tetrad_uncertainty(100,0),(0,0))
        self.assertEqual(m.tetrad_uncertainty(100,1)[0],0)
        from statistics import mean,stdev
        v=m.simulate_tetrads(100,.2)
        self.assertAlmostEqual(mean(v),.1,delta=.002)
        self.assertAlmostEqual(stdev(v),sd,delta=.002)
        self.assertEqual(v,m.simulate_tetrads(100,.2))
        with self.assertRaises(ValueError): m.tetrad_counts(2,-1)
        with self.assertRaises(ValueError): m.cycle_age_boundary(1.1,24)
