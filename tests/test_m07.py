import unittest
from itertools import product
from math import prod, exp, isfinite
from pathlib import Path
import json
from labs.M07 import model as m

class M07Tests(unittest.TestCase):
    def test_formats(self):
        self.assertEqual(m.parse_fasta('>r\nAC\nGT\n'),{'r':'ACGT'})
        for bad in ('AC','>r\n','>r\nAC\n>r\nGT','>r\nZZ'):
            with self.assertRaises(ValueError): m.parse_fasta(bad)
        self.assertEqual(m.parse_fastq('@r\nAC\n+\nII'),{'r':('AC',[40,40])})
        with self.assertRaises(ValueError):m.parse_fastq('@r\nAC\n+\nI')
        self.assertAlmostEqual(m.expected_errors([20,30]),.011)
        self.assertEqual(m.gc_summary('GGNN'),{'known':1,'bounds':(.5,1)})
        self.assertEqual(m.gff_to_bed(3,5),(2,5))
        self.assertEqual(m.bed_to_gff(2,5),(3,5))
        self.assertEqual(m.overlap((2,5),(5,8)),0)
        self.assertEqual(m.cigar_consumption('3M1I2M1D2M'),(8,8))
        self.assertEqual(m.sam_interval(10,'3M1I2M1D2M'),(9,17))
        with self.assertRaises(ValueError):m.cigar_consumption('2Mxx')
        self.assertAlmostEqual(m.ppm(500.001,500),2)
        self.assertTrue(m.validate_axes([[1,2],[3,4]],['s1','s2'],['g1','g2']))
        self.assertFalse(m.validate_axes([[1,2],[3,4]],['s1','s1'],['g1','g2']))
    def test_discrete_coordinates_and_finite_geometry(self):
        for bad in (4.25, True, float("inf"), float("nan")):
            with self.assertRaises(ValueError): m.gff_to_bed(bad,7)
            with self.assertRaises(ValueError): m.bed_to_gff(bad,7)
            with self.assertRaises(ValueError): m.overlap((bad,7),(3,9))
            with self.assertRaises(ValueError): m.sam_interval(bad,"5M")
        self.assertEqual(m.gff_to_bed(8,8),(7,8))
        self.assertEqual(m.sam_interval(8,"5M"),(7,12))
        self.assertEqual(m.overlap((4,4),(3,9)),0)
        for bad in (float("inf"), float("nan"), "?", True):
            with self.assertRaises(ValueError): m.rmsd([(1,2,3)],[(1,bad,3)])
            with self.assertRaises(ValueError): m.centered_rmsd([(1,2,3)],[(1,bad,3)])
        self.assertEqual(m.rmsd([(0,0,0)],[(1e200,0,0)]),1e200)
        with self.assertRaises(ValueError): m.rmsd([(1e308,0,0)],[(-1e308,0,0)])

    def test_controlled_formats(self):
        self.assertEqual(m.parse_fastq('@r\nAC\n+\n@+')['r'][1],[31,10])
        self.assertAlmostEqual(m.expected_errors([10,30]),.101)
        self.assertAlmostEqual(m.any_error_independent([10,30]),.1009)
        self.assertAlmostEqual(m.expected_errors([10]*50+[30]*50),5.05)
        self.assertEqual(m.union_overlap((12,18),[(14,20),(10,16),(14,20)]),6)
        self.assertEqual(m.union_overlap((20,23),[(10,20)]),0)
        self.assertEqual(m.union_overlap((0,10),[(1,3),(5,7)]),4)
        with self.assertRaises(ValueError): m.union_overlap((0,2),[(3,1)])
        records=[(0,60,'A'),(16,40,'G'),(0,10,'G'),(256,10,'G'),
                 (1024,60,'G'),(4,0,None)]
        self.assertEqual([b for f,q,b in records if m.retain_mapping(f,q)],['A','G'])
        self.assertEqual([b for f,q,b in records if m.retain_mapping(f,q,10)],['A','G','G'])
        for f,q in [(272,60),(2048,60),(0,255)]:
            self.assertFalse(m.retain_mapping(f,q))
        self.assertEqual(m.reorder_rows([[20],[10]],['D2','D1'],['D1','D2']),[[10],[20]])
        for ids in (['D1','D1'],['D1','D3']):
            with self.assertRaises(ValueError): m.reorder_rows([[20],[10]],['D2','D1'],ids)
    def test_matrices(self):
        self.assertEqual(m.align('AC','AG').matrix,[[0,-2,-4],[-2,2,0],[-4,0,1]])
        self.assertEqual(m.align('TAC','ACG',True).matrix,[[0,0,0,0],[0,0,0,0],[0,2,0,0],[0,0,4,2]])
        self.assertEqual(m.align('AG','G').score,0)
    def test_exhaustive_small(self):
        def brute(x,y):
            if not x:return -2*len(y)
            if not y:return -2*len(x)
            return max((2 if x[0]==y[0] else -1)+brute(x[1:],y[1:]),-2+brute(x[1:],y),-2+brute(x,y[1:]))
        seqs=[''.join(s) for n in range(1,4) for s in product('AC',repeat=n)]
        for x,y in product(seqs,repeat=2):
            self.assertEqual(m.align(x,y).score,brute(x,y))
            oracle=max([0]+[brute(x[i:j],y[k:l]) for i in range(len(x)) for j in range(i+1,len(x)+1) for k in range(len(y)) for l in range(k+1,len(y)+1)])
            a=m.align(x,y,True)
            self.assertEqual(a.score,oracle)
            self.assertEqual(m.alignment_score(a.x,a.y),oracle)
    def test_msa_and_hmm(self):
        self.assertEqual(m.sum_pairs(['ACGT','AC-T','ATGT']),10)
        self.assertAlmostEqual(m.column_stats(tuple('CCT'))['entropy'],.6365141683)
        p=m.pssm(['A','A','C'])[0]
        self.assertGreater(p['A'],p['C'])
        self.assertAlmostEqual(sum(2**v/4 for v in p.values()),1)
        for n in range(1,4):
            for obs in map(''.join,product('AG',repeat=n)):
                paths=[(m.PI[z[0]]*prod(m.TRANS[z[i-1]][z[i]] for i in range(1,n))*prod(m.EMIT[j][c] for j,c in zip(z,obs)),z) for z in product(range(2),repeat=n)]
                f,v,z=m.hmm(obs)
                self.assertAlmostEqual(f,sum(p for p,_ in paths))
                self.assertAlmostEqual(v,max(p for p,_ in paths))
                self.assertAlmostEqual(v,next(p for p,w in paths if w==z))
        self.assertAlmostEqual(m.hmm('AG')[0],.20625)
        self.assertAlmostEqual(m.rmsd([(0,0,0),(2,0,0)],[(0,0,0),(3,0,0)]),2**-.5)
    def test_scientific_extensions(self):
        for x,y,score in [('ATGAACTTT','ATGTTT',6),('ATGAACTTT','ATGACTTT',14)]:
            self.assertEqual(m.align(x,y).score,score)
            self.assertEqual(m.align(y,x).score,score)
        for s,score in [('ACGT',8),('ACGTTCGT',13)]:
            self.assertEqual(m.align('ACGTACGT',s,True).score,score)
        self.assertEqual(m.p_distance('ACGT','AC-T'),(0,3))
        self.assertEqual(m.p_distance('ACGT','AC-T',True),(1,4))
        self.assertEqual(m.p_distance('AC-T','ATGT'),(1,3))
        self.assertEqual(m.p_distance('----','----'),(0,0))
        p=m.pssm(['ACT','AGT','CCT'])
        for threshold,expected in [(2.5,{'ACT'}),(2,{'ACT','AGT','CCT'})]:
            found={s for cs in product('ACGT',repeat=3)
                   if m.scan_profile(p,s:=''.join(cs))[0][1]>=threshold}
            self.assertEqual(found,expected)
        f,post=m.scaled_forward('AG')
        self.assertAlmostEqual(exp(f),.20625)
        self.assertAlmostEqual(post[1],.121875/.20625)
        self.assertTrue(isfinite(m.scaled_forward('AG'*1000)[0]))
        self.assertEqual(m.scaled_forward('G',pi=(1,),trans=((1,),),emit=({'A':1,'G':0},)),(float('-inf'),None))
        self.assertAlmostEqual(m.centered_rmsd([(0,0,0),(2,0,0)],[(0,0,0),(3,0,0)]),.5)
        self.assertAlmostEqual(m.centered_rmsd([(0,0,0),(2,0,0)],[(2,3,4),(4,3,4)]),0)
        for k,expected in [(3,3),(5,1)]:
            rows=m.project(k=k)['results']
            relevant=[r for r in rows if r['local_score']>=8]
            self.assertEqual(sum(bool(r['seeds']) for r in relevant),expected)

    def test_project_alignment_sensitivity_and_ties(self):
        for gap,expected in [(-1,(9,9,4,8)),(-2,(8,8,2,8)),(-4,(6,6,-2,8))]:
            rows={r['candidate']:r for r in m.project(gap=gap)['results']}
            self.assertEqual(tuple(rows[n][s] for n in ('deletion','local')
                                   for s in ('global_score','local_score')),expected)
        self.assertEqual(m.align('A','AA').score,0)
        self.assertEqual(m.alignment_score('A-','AA'),m.alignment_score('-A','AA'))
        self.assertEqual(m.evalue_example(20,100,100000),10*m.evalue_example(20,100,10000))
        with self.assertRaises(ValueError):m.evalue_example(20,0,10000)

    def test_project(self):
        r=m.project()['results'];self.assertEqual(r[0]['global_score'],12);self.assertEqual(r[1]['global_score'],8)
        self.assertEqual(m.align('AAAA','CCCC',True).score,0)
        self.assertEqual(m.align('AAAA','CCCC').score,-4)
        self.assertEqual(len(r),4)
if __name__=='__main__':unittest.main()
