import unittest, math, statistics as st
from labs.M05 import model as m
class TestM05(unittest.TestCase):
    def test_projection(self):
        self.assertEqual(m.projection([3,1],[1,2]),[1,2])
        with self.assertRaises(ValueError):m.projection([1],[0])
    def test_covariance(self):
        self.assertAlmostEqual(m.covariance([1,2,3],[2,4,3]),.5)
    def test_bayes(self):
        self.assertAlmostEqual(m.bayes(.01,.9,.05),.009/.0585)
        with self.assertRaises(ValueError):m.bayes(0,0,0)
    def test_distributions(self):
        self.assertAlmostEqual(sum(m.binomial(20,k,.5) for k in range(21)),1)
        self.assertAlmostEqual(sum(m.poisson(k,10) for k in range(100)),1)
        p=[m.negbin(k,10,2) for k in range(300)]
        self.assertAlmostEqual(sum(p),1)
        self.assertAlmostEqual(sum(k*v for k,v in enumerate(p)),10)
        self.assertAlmostEqual(sum((k-10)**2*v for k,v in enumerate(p)),60)
        self.assertEqual(m.poisson(0,0),1)
        self.assertAlmostEqual(m.normal_cdf(0),.5)
    def test_inference(self):
        self.assertAlmostEqual(m.wilson(0,10)[1],.2775328,places=6)
        self.assertAlmostEqual(m.permutation_p([1,2,5,6],[0,1]),1/3)
        self.assertAlmostEqual(m.z_interval(12,4,16)[0],10.04,places=2)
    def test_ols(self):
        b,a,e=m.ols([0,1,2],[1,2,4])
        self.assertAlmostEqual(a,1.5);self.assertAlmostEqual(b,5/6)
        self.assertAlmostEqual(sum(e),0);self.assertAlmostEqual(m.dot(e,[0,1,2]),0)
    def test_bh(self):
        a,r=m.bh([.04,.002,.08,.02]);self.assertEqual(r,[False,True,False,True]);self.assertAlmostEqual(a[1],.008)
        self.assertEqual(m.bh([.015,.02,.049,.9])[1],[True,True,False,False])
        self.assertEqual(m.bh([]),([],[]))
    def test_pca(self):
        _,vals,axes,s=m.pca2([(-2,-1),(0,0),(2,1)])
        self.assertAlmostEqual(vals[0],5);self.assertAlmostEqual(vals[1],0)
        self.assertAlmostEqual(m.dot(axes[0],axes[1]),0)
        self.assertAlmostEqual(st.variance([t[0] for t in s]),5)
    def test_kmeans(self):
        l,c,h=m.kmeans([(0,),(1,),(5,),(6,)],[(0,),(6,)])
        self.assertEqual(c,[(.5,),(5.5,)]);self.assertAlmostEqual(h[-1],1)
        self.assertTrue(all(b<=a+1e-10 for a,b in zip(h,h[1:])))
    def test_simulation(self):
        a=m.simulate(m=20,m1=0,reps=600,seed=11)
        self.assertAlmostEqual(a["raw"]["fwer"][0],1-.95**20,delta=.07)
        self.assertIsNone(a["bh"]["power"])
        self.assertEqual(a,m.simulate(m=20,m1=0,reps=600,seed=11))
        self.assertGreater(m.power(64,1),m.power(8,1))
        rows=m.realization();self.assertEqual(sum(t==1 and b==1 for t,b,_ in rows),8)
