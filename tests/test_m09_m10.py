import unittest
from pathlib import Path
import tempfile
from labs.M09 import model as g
from labs.M10 import model as r

class M09Tests(unittest.TestCase):
    def test_graph(self):
        self.assertEqual(g.kmers('ACGTA',3),['ACG','CGT','GTA'])
        edges=g.edges(['ACGTA'],3)
        self.assertEqual(g.euler_spell(edges,'AC'),'ACGTA')
        self.assertEqual(g.spell(['AAC','ACC','CCT']),'AACCT')
        with self.assertRaises(ValueError):g.euler_spell(g.edges(['ACG','TTA'],3),'AC')
        with self.assertRaises(ValueError):g.kmers('ANC',3)
        with self.assertRaises(ValueError):g.spell(['AAC','TTG'])
    def test_nx_coordinates(self):
        self.assertEqual(g.nx([8,5,3]),8)
        self.assertEqual(g.nx([8,5,3],genome_size=20),5)
        self.assertIsNone(g.nx([8,5,3],genome_size=40))
        self.assertEqual(g.gff_to_bed(1,1),(0,1))
        self.assertEqual(g.gff_to_bed(3,7),(2,7))
        with self.assertRaises(ValueError):g.gff_to_bed(0,2)
    def test_depth_graph_and_intervals(self):
        from collections import Counter
        repeated=g.edges(['AAAAC'],3)
        self.assertEqual(repeated,Counter({('AA','AA'):2,('AA','AC'):1}))
        self.assertEqual(g.euler_spell(repeated,'AA'),'AAAAC')
        with self.assertRaises(ValueError):g.euler_spell(repeated,'AC')
        self.assertIsNone(g.nx([6,6,2],genome_size=30))
        self.assertEqual(g.nx([6,6,2,2],genome_size=30),2)
        self.assertEqual(g.nx([12,4,4]),12)
        self.assertEqual(g.nx([6,6,4,4]),6)
        self.assertEqual(len(set(range(*g.gff_to_bed(5,9))) | set(range(*g.gff_to_bed(8,12)))),8)
    def test_pan(self):
        p=g.pan(g.GENOMES)
        self.assertEqual(p['core'],set('AB'))
        self.assertEqual(p['accessory'],set('CDEFG'))
        self.assertEqual(g.accumulation(g.GENOMES),[4,5,6,7])
        self.assertEqual(g.pan(g.GENOMES[::-1]),p)
        self.assertEqual(g.jaccard(*g.GENOMES[:2]),.6)
        with self.assertRaises(ValueError):g.jaccard(set(),set())
    def test_likelihood_and_population(self):
        l=g.genotype_likelihood(5,5,.01)
        self.assertEqual(max(l,key=l.get),'0/1')
        l=g.genotype_likelihood(0,8,.02)
        self.assertEqual(max(l,key=l.get),'1/1')
        self.assertEqual(set(g.genotype_likelihood(0,0,.01).values()),{0})
        self.assertEqual(g.allele_frequency([0,1,2,None]),.5)
        with self.assertRaises(ValueError):g.allele_frequency([None])
        d,rr=g.ld([40,10,10,40])
        self.assertAlmostEqual(d,.15); self.assertAlmostEqual(rr,.36)
        self.assertAlmostEqual(g.ld([10,40,40,10])[0],-.15)
        self.assertIsNone(g.ld([0,0,10,10])[1])
    def test_project_nonunique_graph_and_relative_likelihoods(self):
        from math import log
        graph=g.edges(['ACAGA'],2)
        self.assertEqual(graph,g.edges(['AGACA'],2))
        self.assertEqual(g.euler_spell(graph,'A'),'ACAGA')
        self.assertNotEqual(g.edges(['ACAGA'],3),g.edges(['AGACA'],3))
        order=('0/0','0/1','1/1')
        ll=g.genotype_likelihood(5,5,.01)
        self.assertEqual([round(10*(max(ll.values())-ll[k])/log(10)) for k in order],[70,0,70])
        zero=g.genotype_likelihood(0,0,.01)
        self.assertEqual({k for k in order if zero[k]==max(zero.values())},set(order))

    def test_distances_association(self):
        self.assertEqual(g.slope([0,1,2],[1,3,5]),2)
        self.assertEqual(g.p_distance('ACGT','ACGA'),.25)
        self.assertEqual(g.p_distance('AC-T','ACTT'),0)
        with self.assertRaises(ValueError):g.p_distance('---','NNN')
        self.assertEqual(g.project(),g.project())
    def test_depth_missing_confounding_saturation(self):
        self.assertEqual(g.allele_frequency_bounds([0,1,2,None]),(.375,.625))
        self.assertEqual(g.allele_frequency_bounds([None]),(0,1))
        with self.assertRaises(ValueError):g.allele_frequency_bounds([3])
        x=[0,0,1,1,2,2]; y=[1,1,1,5,5,5]
        self.assertEqual(g.slope(x,y),2)
        self.assertEqual(g.within_group_slope(x,y,[0,0,0,1,1,1]),0)
        with self.assertRaises(ValueError):g.within_group_slope([0,1],[1,2],[0,1])
        self.assertAlmostEqual(g.jc69_distance(.25),.30409883108112323)
        self.assertEqual(g.jc69_distance(0),0)
        self.assertIsNone(g.jc69_distance(.75))
        self.assertIsNone(g.jc69_distance(1))
        with self.assertRaises(ValueError):g.jc69_distance(-.1)
        self.assertEqual(g.p_distance("AA-","A-A"),0)
        self.assertEqual(g.p_distance("A-A","-CA"),0)
        self.assertEqual(g.p_distance("AA-","-CA"),1)
class M10Tests(unittest.TestCase):
    def test_scale(self):
        a=r.abundance([100,100],[1000,2000])
        self.assertAlmostEqual(sum(a['tpm']),1e6)
        self.assertAlmostEqual(sum(a['cpm']),1e6)
        self.assertAlmostEqual(sum(a['fpkm']),750000)
        self.assertEqual(a,r.abundance([200,200],[1000,2000]))
        with self.assertRaises(ValueError):r.abundance([0,0],[1,2])
    def test_size_factors(self):
        from math import sqrt
        matrix=[[10,20],[20,40],[40,80]]
        sf=r.size_factors(matrix)
        self.assertAlmostEqual(sf[0],1/sqrt(2)); self.assertAlmostEqual(sf[1],sqrt(2))
        for row in r.normalized(matrix,sf):self.assertAlmostEqual(*row)
        with self.assertRaises(ValueError):r.size_factors([[0,1],[2,0]])
    def test_depth_qc_mixture_composition(self):
        self.assertEqual(r.qc_rates([(100,95,90),(900,800,450)]),(895/1000,540/1000,540/895))
        self.assertEqual(r.qc_rates([(10,0,0)]),(0,0,None))
        self.assertEqual(r.qc_rates([(0,0,0)]),(None,None,None))
        with self.assertRaises(ValueError):r.qc_rates([(10,5,6)])
        for a,b in zip(r.responsibilities([.75,.25],[.1,.3]),[.5,.5]):self.assertAlmostEqual(a,b)
        self.assertEqual(r.responsibilities([.2,.8],[.5,.5]),[.2,.8])
        with self.assertRaises(ValueError):r.responsibilities([.5,.5],[0,0])
        self.assertEqual(r.abundance([100,100],[1000,1000])['tpm'],[500000,500000])
        self.assertEqual(r.abundance([100,300],[1000,1000])['tpm'],[250000,750000])
        matrix=[[100,200],[100,200],[100,1600]]
        factors=r.size_factors(matrix); norm=r.normalized(matrix,factors)
        self.assertAlmostEqual(factors[1]/factors[0],2)
        self.assertAlmostEqual(norm[2][1]/norm[2][0],8)
    def test_synthetic_discovery_summary(self):
        truth=set(range(10)); eligible=set(range(60))
        result=r.synthetic_discovery_summary([*range(9),10,15,16],eligible,truth)
        self.assertEqual(result,dict(tp=9,fp=3,fn=1,fdp=.25,sensitivity=.9))
        self.assertEqual(r.synthetic_discovery_summary([],eligible,truth)['fdp'],0)
        self.assertIsNone(r.synthetic_discovery_summary([],eligible,[])['sensitivity'])
        self.assertAlmostEqual(r.jaccard(range(12),range(6,14)),6/14)
        self.assertIsNone(r.jaccard([],[]))
        with self.assertRaises(ValueError):r.synthetic_discovery_summary([60],eligible,truth)
    def test_rank_nb(self):
        self.assertTrue(r.full_rank([[1,0,0],[1,1,0],[1,0,1],[1,1,1]]))
        self.assertFalse(r.full_rank([[1,0,0],[1,1,1]]))
        self.assertEqual(r.nb_variance(20,.1),60)
        self.assertEqual(r.nb_variance(20,0),20)
        with self.assertRaises(ValueError):r.nb_variance(10,-.1)
    def test_bh_and_permutation(self):
        result=r.bh([.01,.04,.03,.8])
        for a,b in zip(result,[.04,.16/3,.16/3,.8]):self.assertAlmostEqual(a,b)
        self.assertEqual(r.permutation_p([1,2,3],[7,8,9]),.1)
        self.assertEqual(r.fold([10,20],[20,40]),1)
        with self.assertRaises(ValueError):r.fold([0],[1])
    def test_fixture_project_export(self):
        names,mat=r.fixture(); self.assertEqual(len(names),60)
        self.assertEqual(len(set(names)),60)
        self.assertEqual(len(set(s[0] for s in r.SAMPLES)),12)
        self.assertEqual({(c,b):sum((cc,bb)==(c,b) for _,cc,bb in r.SAMPLES) for c,b in [(0,0),(0,1),(1,0),(1,1)]},{(0,0):3,(0,1):3,(1,0):3,(1,1):3})
        self.assertEqual(len(mat),60)
        self.assertTrue(all(len(row)==12 and min(row)>=0 for row in mat))
        p=r.project(); self.assertTrue(p['rank_ok']); self.assertFalse(p['confounded_ok'])
        self.assertAlmostEqual(p['median_up'],1.00602297765)
        self.assertAlmostEqual(p['median_down'],-1.02602255414)
        self.assertAlmostEqual(p['median_null'],-.00936374045)
        self.assertEqual({g for g,_ in p['top10']},{'g%03d'%i for i in range(10)})
        self.assertEqual(p,r.project())
        with tempfile.TemporaryDirectory() as d:
            folder=Path(d)/'fixture';r.export(folder)
            self.assertEqual(len((folder/'counts.csv').read_text().splitlines()),61)
            self.assertEqual(len((folder/'samples.csv').read_text().splitlines()),13)
            with self.assertRaises(FileExistsError):r.export(folder)
