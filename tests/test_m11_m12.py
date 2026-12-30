import unittest
from math import sqrt
from labs.M11 import model as s
from labs.M12 import model as p

class M11Tests(unittest.TestCase):
    def test_capture_and_qc(self):
        self.assertAlmostEqual(s.multiplet(.1),.0491668055)
        self.assertEqual(s.umi_distinct(2,4),1.75)
        self.assertEqual(s.qc([8,2,0,10],(3,)),(20,3,.5))
        self.assertEqual(s.qc([0,0],()),(0,0,None))
        with self.assertRaises(ValueError):s.multiplet(0)
        with self.assertRaises(ValueError):s.qc([-1],())
        with self.assertRaises(ValueError):s.normalize([0,0])
        self.assertEqual(s.normalize([1,3]),s.normalize([2,6]))
    def test_measurement_controls(self):
        self.assertEqual(s.captured_proportions([.5,.5],[.25,.75]),[.25,.75])
        with self.assertRaises(ValueError):s.captured_proportions([.5,.5],[0,0])
        self.assertEqual(s.collision_probability(3,4),.625)
        self.assertEqual(s.collision_probability(5,4),1.)
        self.assertEqual(s.collision_probability(0,4),0.)
        self.assertEqual(s.csr_arrays([[0,4,0,0],[2,0,0,7],[0,0,0,3]]),([4,2,7,3],[1,0,3,3],[0,1,3,4]))
        self.assertEqual(s.csr_arrays([[0,0],[0,2]]),([2],[1],[0,0,1]))
        with self.assertRaises(ValueError):s.csr_arrays([[1],[2,0]])
        for a,b in zip(s.ambient_profile([.16,.84],[.4,.6],.2),[.1,.9]):self.assertAlmostEqual(a,b)
        with self.assertRaises(ValueError):s.ambient_profile([.2,.8],[.6,.4],.5)
        with self.assertRaises(ValueError):s.ambient_profile([.2,.8],[.6,.4],1)
        self.assertAlmostEqual(s.gaussian_affinities([1,2],1)[0],.8175744762)
        self.assertAlmostEqual(sum(s.gaussian_affinities([1,2],1)),1)
        self.assertAlmostEqual(s.fuzzy_union(.8,.5),.9)
        with self.assertRaises(ValueError):s.fuzzy_union(-.1,.5)
    def test_graph(self):
        edges=[(0,1),(1,2),(2,0),(3,4),(4,5),(5,3)]
        self.assertEqual(s.modularity(edges,{i:i//3 for i in range(6)}),.5)
        self.assertEqual(s.modularity(edges,{i:0 for i in range(6)}),0)
        self.assertEqual(s.distances([('A','B',1),('B','C',2),('A','C',5),('D','E',1)],'A')['C'],3)
        self.assertEqual(s.distances([('A','B',1),('D','E',1)],'A')['E'],float('inf'))
        with self.assertRaises(ValueError):s.distances([('A','B',-1)],'A')
    def test_graph_and_inference_controls(self):
        edges=[(0,1),(1,2),(2,0),(3,4),(4,5),(5,3),(2,3)]
        labels={i:i//3 for i in range(6)}
        self.assertAlmostEqual(s.modularity(edges,labels),5/14)
        self.assertAlmostEqual(s.modularity(edges,labels,gamma=2),-1/7)
        self.assertAlmostEqual(s.modularity(edges,{i:0 for i in range(6)},gamma=2),-1)
        self.assertEqual(s.annotation_metrics(20,12,9),(.6,.75,.45))
        self.assertEqual(s.annotation_metrics(20,0,0),(0,None,0))
        with self.assertRaises(ValueError):s.annotation_metrics(20,12,13)
        self.assertAlmostEqual(s.design_effect(100,.1),10.9)
        self.assertEqual(s.design_effect(100,0),1)
        with self.assertRaises(ValueError):s.design_effect(0,.1)
        for counts,pool in [([(10,20),(10,100)],1/6), ([(50,100),(2,20)],52/120)]:
            macro,actual=s.proportion_summary(counts)
            self.assertAlmostEqual(macro,.3)
            self.assertAlmostEqual(actual,pool)
        with self.assertRaises(ValueError):s.proportion_summary([(0,0)])
        self.assertEqual(s.proportion_summary([(0,5)]),(0,0))

    def test_trajectory_and_communication_controls(self):
        edges=[('A','B',1),('B','C',2),('A','C',5),('B','D',1)]
        self.assertEqual(s.distances(edges,'A',nodes=['E']),{'A':0,'B':1,'C':3,'D':2,'E':float('inf')})
        self.assertEqual(s.distances(edges,'C'),{'A':3,'B':2,'C':0,'D':3})
        self.assertEqual(s.distances([],'E',nodes=['E']),{'E':0})
        self.assertEqual(s.distances([(0,'a',1),(0,2,1)],0),{0:0,'a':1,2:1})
        with self.assertRaises(ValueError):s.distances([], 'E')
        self.assertEqual(s.velocity_spliced(8,10,1,.5),3)
        self.assertEqual(s.velocity_spliced(2,10,1,.5),-3)
        self.assertEqual(s.bound_fraction(2,2),.5)
        self.assertAlmostEqual(s.bound_fraction(4,2),2/3)
        self.assertEqual(s.bound_fraction(0,2),0)
        with self.assertRaises(ValueError):s.bound_fraction(2,0)
        scores,macro,pooled=s.donor_lr_scores([(2,3),(4,1),(1,6)])
        self.assertEqual(scores,[6,4,6])
        self.assertAlmostEqual(macro,16/3)
        self.assertAlmostEqual(pooled,70/9)
        with self.assertRaises(ValueError):s.donor_lr_scores([])
        with self.assertRaises(ValueError):s.donor_lr_scores([(-1,2)])

    def test_project_sensitivity(self):
        sum42,rows,pb,props,e=s.project()
        self.assertEqual(sum(pb[('D000','T')]),827)
        self.assertTrue(all(p['T']==20/61 for p in props.values()))
        for d in props:
            self.assertEqual(sum(r['donor']==d for r in rows),61)
        q,*_,e43=s.project(seed=43)
        self.assertEqual(q['retained'],732)
        self.assertAlmostEqual(e43['T'],.11805925873649631)
        q,*_,e18=s.project(margin=1.8)
        self.assertEqual(q['unknown'],28)
        self.assertAlmostEqual(e18['T'],.1184321524940633)

    def test_project_qc_attrition(self):
        summary,rows,pb,props,effects=s.project(min_total=55)
        self.assertEqual((summary['input_donors'],summary['donors'],summary['retained']),(12,11,33))
        self.assertEqual(len(summary['zero_retained_donors']),1)
        self.assertEqual(sum(v['input'] for v in summary['donor_qc'].values()),756)
        self.assertEqual(sum(v['retained'] for v in summary['donor_qc'].values()),33)
        self.assertTrue(summary['conserved'])
        summary,rows,pb,props,effects=s.project(min_total=10000)
        self.assertEqual((summary['input_donors'],summary['donors'],summary['retained']),(12,0,0))
        self.assertEqual(len(summary['zero_retained_donors']),12)
        self.assertIsNone(summary['normal_accuracy'])
        self.assertEqual((rows,pb,props),([],{},{}))
        self.assertTrue(all(v is None for v in effects.values()))
        with self.assertRaises(ValueError):s.project(max_mito=1.1)

    def test_project(self):
        summary,rows,pb,proportions,effects=s.project()
        self.assertEqual((summary['raw'],summary['retained'],summary['donors'],summary['unknown'],summary['pseudobulk_groups']),(756,732,12,12,48))
        self.assertTrue(summary['conserved'])
        self.assertEqual(summary['normal_accuracy'],1)
        self.assertGreater(effects['T'],.1)
        self.assertLess(abs(effects['B']),.02)
        self.assertLess(abs(effects['Mono']),.02)
        for d,p in proportions.items(): self.assertAlmostEqual(sum(p.values()),1)
        with self.assertRaises(ValueError): s.pseudobulk([rows[0],rows[0]])
        self.assertTrue(s.project(seed=43)[0]['conserved'])
        self.assertEqual(s.project(),s.project())

class M12Tests(unittest.TestCase):
    def test_level_heading_separation(self):
        from pathlib import Path
        root=Path(__file__).resolve().parents[1]/'modules'/'M12'
        paths=list(root.glob('U*/L*.qmd'))
        self.assertEqual(len(paths),10)
        for path in paths:
            for level in ('fundamental','riguroso','avanzado'):
                self.assertRegex(path.read_text(),rf'\n\n## Nivel {level}\n',str(path))


    def test_mass(self):
        self.assertAlmostEqual(p.neutral_mass('AG'),146.069143)
        self.assertAlmostEqual(p.mz(1000,2),501.007276)
        self.assertAlmostEqual(p.fragments('AG')[0][1],72.044390)
        self.assertAlmostEqual(p.fragments('AG')[0][2],76.039305)
        self.assertEqual(p.neutral_mass('I'),p.neutral_mass('L'))
        self.assertAlmostEqual(p.ppm(500.002,500),4)
        with self.assertRaises(ValueError):p.mz(1000,0)
        with self.assertRaises(ValueError):p.neutral_mass('X')
    def test_thermodynamics_and_mass_controls(self):
        from math import log
        self.assertAlmostEqual(p.folded_fraction(-8.314*298*log(3),298),.75)
        self.assertEqual(p.folded_fraction(0,298),.5)
        self.assertEqual(p.folded_fraction(1e8,298),0)
        self.assertEqual(p.folded_fraction(-1e8,298),1)
        with self.assertRaises(ValueError):p.folded_fraction(0,0)
        self.assertEqual(p.folding_kinetics(3,1),(.75,.25))
        self.assertEqual(p.folding_kinetics(.03,.01),(.75,25))
        with self.assertRaises(ValueError):p.folding_kinetics(0,0)
        self.assertAlmostEqual(p.modified_mass('AGK',[79.966331,79.966331,15.994915])-p.neutral_mass('AGK'),175.927577)
        for z in (1,2,3):self.assertAlmostEqual(p.neutral_from_mz(p.mz(1000,z),z),1000)
        with self.assertRaises(ValueError):p.neutral_from_mz(1,2)
        f=p.fragments('AGK')
        self.assertAlmostEqual(f[0][1]+f[1][2],p.neutral_mass('AGK')+2*p.PROTON)
        self.assertAlmostEqual(f[1][1]+f[0][2],p.neutral_mass('AGK')+2*p.PROTON)
        self.assertEqual(p.neutral_mass('AG'),p.neutral_mass('GA'))
        self.assertNotEqual(p.fragments('AG'),p.fragments('GA'))

    def test_dia_sampling_controls(self):
        n,t=p.dia_cycle(400,20,.1,.05)
        self.assertEqual(n,20);self.assertAlmostEqual(t,1.1)
        self.assertAlmostEqual(11/t,10)
        self.assertEqual(p.dia_cycle(410,20,.1,.05)[0],21)
        self.assertAlmostEqual(p.dia_cycle(400,40,.2,.08,.2)[1],1.2)
        self.assertEqual(p.dia_cycle(5,10,0,.1)[0],1)
        with self.assertRaises(ValueError):p.dia_cycle(400,0,.1,.05)

    def test_peak_matching_and_decoy_sensitivity(self):
        self.assertEqual(p.match_peaks([100,100.04,200],[100.02,200.01],.03),[(100,100.02),(200,200.01)])
        self.assertEqual(p.match_peaks([3,2,1],[1,2,3],.01),[(1,1),(2,2),(3,3)])
        self.assertEqual(p.match_peaks([1],[],.01),[])
        with self.assertRaises(ValueError): p.match_peaks([1],[1],0)
        psms=[(101.,True)]+p.fixture()[0]
        q,_=p.qvalues(psms)
        self.assertEqual(sum(not d and v<=.01 for (_,d),v in zip(psms,q)),0)
        q1,stats1=p.qvalues([(3.,False),(2.,True),(2.,False)])
        q2,stats2=p.qvalues([(2.,False),(2.,True),(3.,False)])
        self.assertEqual(stats1,stats2)
        self.assertEqual(q1,list(reversed(q2)))

    def test_target_decoy_boundary(self):
        for n,expected in [(99,0),(100,100),(101,101)]:
            q,table=p.qvalues([(1.,False)]*n)
            self.assertEqual(len(table),1)
            self.assertEqual(sum(x<=.01 for x in q),expected)
            self.assertAlmostEqual(q[0],1/n)
        q,_=p.qvalues([(1.,True)]*100)
        self.assertTrue(all(x==1 for x in q))

    def test_fdr(self):
        q,table=p.qvalues(p.fixture()[0])
        self.assertEqual(sum(not decoy and v<=.01 for (_,decoy),v in zip(p.fixture()[0],q)),120)
        self.assertTrue(all(a[4]<=b[4] for a,b in zip(table,table[1:])))
        q,_=p.qvalues([(1.,False),(1.,True)])
        self.assertEqual(q,[1.,1.])
        self.assertEqual(p.qvalues([(1.,False)])[0],[1.])
        self.assertEqual(p.qvalues([]),([],[]))
        self.assertEqual(p.bh([.01,.04,.03]),[.03,.04,.04])
        with self.assertRaises(ValueError):p.bh([1.1])
    def test_structure(self):
        a=[(0,0,0),(1,0,0),(1,2,0)]
        self.assertEqual(p.contacts(a,2),{(0,1),(1,2)})
        self.assertAlmostEqual(p.rmsd_aligned(a,[(0,0,0),(1,0,0),(1,5,0)]),sqrt(3))
        self.assertEqual(p.distance((1,2,3),(4,6,3)),5.)
        with self.assertRaises(ValueError):p.rmsd_aligned(a,[])
    def test_fixture(self):
        psms,samples,mat=p.fixture()
        self.assertEqual(len(samples),12)
        self.assertEqual(len(set(x[0] for x in samples)),12)
        self.assertEqual(len(mat),24)
        self.assertEqual(p.fixture(),p.fixture())
