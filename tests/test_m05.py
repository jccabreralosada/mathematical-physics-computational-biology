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
    def test_collisions(self):
        from itertools import product
        for n,mcode in [(0,3),(1,3),(2,3),(3,3),(4,3)]:
            worlds=list(product(range(mcode),repeat=n))
            exact=sum(len(set(w))<len(w) for w in worlds)/len(worlds)
            self.assertAlmostEqual(m.collision_probability(n,mcode),exact)
        self.assertAlmostEqual(m.collision_probability(23),.5072972343239854)
        self.assertLess(m.collision_probability(22),.5)
        self.assertGreater(m.collision_probability(23),.5)
        a=m.collision_mc(23,reps=10000,seed=2026,batch=131)
        b=m.collision_mc(23,reps=10000,seed=2026,batch=1000)
        self.assertEqual(a["hits"],b["hits"])
        self.assertLess(abs(a["estimate"]-a["exact"]),.025)
        self.assertTrue(a["lo"]<=a["estimate"]<=a["hi"])
        self.assertEqual(m.collision_mc(0,3,17)["hits"],0)
        self.assertEqual(m.collision_mc(4,3,17)["hits"],17)
        for n,mcode in [(-1,365),(1,0),(True,2)]:
            with self.assertRaises(ValueError):m.collision_probability(n,mcode)
        with self.assertRaises(ValueError):m.collision_mc(2,batch=0)
        w=[sum(a==b for a,b in __import__("itertools").combinations(row,2))
           for row in product(range(3),repeat=3)]
        self.assertAlmostEqual(st.mean(w),1)
        self.assertAlmostEqual(st.pvariance(w),2/3)
    def test_u03_u07_controls(self):
        self.assertAlmostEqual(m.bayes(.1,.9,.05),2/3)
        self.assertEqual(st.pvariance([1,3,5,7]),5)
        self.assertAlmostEqual(m.power(16,.5),.29298893644798724)
        self.assertAlmostEqual(m.power(64,.5),.807430419432557)
        self.assertAlmostEqual(m.power(16,.7),.5079931528290483)
        self.assertAlmostEqual(3/8+1/160,.38125)

    def test_u01_u02_quantitative_controls(self):
        inv=lambda y:3*y/(12-y)
        self.assertAlmostEqual(inv(7.8),39/7)
        self.assertAlmostEqual(inv(11.2),42)
        self.assertAlmostEqual(math.log2((300/20000)/(100/10000)),math.log2(1.5))
        from fractions import Fraction as F
        a,b=F(7,3),F(4,3)
        residual=[2-a,1-b,4-a-b]
        self.assertAlmostEqual(m.dot(residual,[1,0,1]),0)
        self.assertAlmostEqual(m.dot(residual,[0,1,1]),0)
        self.assertAlmostEqual(m.dot(residual,residual),1/3)
        _,ev,axes,_=m.pca2([(-3,-1),(-1,-3),(1,3),(3,1)])
        self.assertAlmostEqual(ev[0],32/3)
        self.assertAlmostEqual(ev[1],8/3)
        self.assertAlmostEqual(ev[0]/sum(ev),.8)
        self.assertAlmostEqual(m.dot(axes[0],axes[1]),0)
        _,ev,_,_=m.pca2([(-1,1),(1,-1),(-1,1),(1,-1)])
        self.assertAlmostEqual(ev[0],8/3)
        self.assertAlmostEqual(ev[1],0)
        self.assertAlmostEqual(st.mean([2]*10+[4]*90),3.8)
        self.assertAlmostEqual(st.mean([2]*10+[4]*180),740/190)
        self.assertEqual(st.mean([2,4]),3)

    def test_u04_u05_quantitative_controls(self):
        self.assertAlmostEqual(m.poisson(0,10),math.exp(-10))
        self.assertAlmostEqual(m.negbin(0,10,2),1/36)
        self.assertAlmostEqual(sum(m.negbin(k,10,2) for k in range(16,400)),.19832227408545)
        self.assertAlmostEqual(st.variance([0,2,8,12,18,20]),67.2)
        self.assertAlmostEqual(m.poisson_rate([8,22,11],[1,2,1])[0],10.25)
        self.assertAlmostEqual(m.poisson_rate([8,22,11],[1,2,1])[1],math.sqrt(10.25/4))
        self.assertEqual(m.poisson_rate([0],[1]),(0,0))
        with self.assertRaises(ValueError):m.poisson_rate([1],[0])
        with self.assertRaises(ValueError):m.poisson_rate([.5],[1])
        from itertools import product
        self.assertAlmostEqual(st.pvariance([st.mean(v) for v in product([8,10,12],repeat=3)]),8/9)
        self.assertAlmostEqual(m.binomial_interval_coverage(10,.05,"wald"),.4002345628237303)
        self.assertAlmostEqual(m.binomial_interval_coverage(10,.05),.9138616441006833)
        self.assertAlmostEqual(m.binomial_interval_coverage(10,.5),.978515625)
        self.assertEqual(m.binomial_interval_coverage(10,0),1)
        self.assertEqual(m.paired_randomization_p([1,2,0,3,2,4]),(4,64,.0625))
        self.assertEqual(m.paired_randomization_p([-1,-2,0,-3,-2,-4]),(4,64,.0625))
        self.assertEqual(m.paired_randomization_p([0,0]),(4,4,1))
        with self.assertRaises(ValueError):m.paired_randomization_p([])

    def test_u06_u08_quantitative_controls(self):
        y=[9,10,11,12,16,17,18,19];t=[0,0,0,1,0,1,1,1];b=[0]*4+[1]*4
        self.assertAlmostEqual(m.ols(t,y)[1],5)
        a,dt,db,sse,se=m.binary_adjusted_ols(y,t,b)
        self.assertEqual((a,dt,db,sse),(10,2,6,4))
        self.assertAlmostEqual(se,math.sqrt(.8/1.5))
        self.assertAlmostEqual(m.binary_adjusted_ols([v+3*w for v,w in zip(y,b)],t,b)[2],9)
        with self.assertRaises(ValueError):m.binary_adjusted_ols(y,t,t)
        self.assertEqual(m.multiplicity([.0005,.003,.011,.019,.041,.08,.32,.8]),
                         {"bonferroni":[0,1],"holm":[0,1],"bh":[0,1,2,3],"by":[0,1]})
        # Superuniform dependent pair: all 3 rare worlds reject, remaining world does not.
        self.assertTrue(all(any(m.bh(p)[1]) for p in [(.025,1),(1,.025),(.05,.05)]))
        self.assertFalse(any(m.bh((1,1))[1]))
        rows=[(-3,1),(-2,-2),(-1,1),(1,1),(2,-2),(3,1)]
        means,ev,axes,score=m.pca2(rows)
        self.assertEqual(means,(0,0))
        self.assertAlmostEqual(ev[0],5.6)
        self.assertAlmostEqual(ev[1],2.4)
        self.assertAlmostEqual(sum(v[1]**2 for v in score),12)
        z=[(x/math.sqrt(5.6),y/math.sqrt(2.4)) for x,y in rows]
        _,ev,_,_=m.pca2(z)
        self.assertAlmostEqual(ev[0],1)
        self.assertAlmostEqual(ev[1],1)
        points=[(0,0),(0,10),(2,0),(2,10)]
        self.assertEqual(m.bipartition_optimum(points),(4.,(0,1,0,1)))
        self.assertEqual(m.bipartition_optimum([(x,y/10) for x,y in points]),(1.,(0,0,1,1)))
        self.assertEqual(m.bipartition_optimum([(x+8,y-3) for x,y in points]),(4.,(0,1,0,1)))

    def test_project_individual_power_calibration(self):
        from statistics import NormalDist
        for n in (8,16,64):
            result=m.simulate(n=n,m=100,m1=20,reps=500)
            for method,q in (("raw",.05),("bonferroni",.05/100)):
                critical=NormalDist().inv_cdf(1-q/2)
                theory=m.power(n,1,critical=critical)
                estimate,se=result[method]["power"]
                self.assertLess(abs(estimate-theory),4*se+.002)
        self.assertAlmostEqual(m.power(16,0),.05)
