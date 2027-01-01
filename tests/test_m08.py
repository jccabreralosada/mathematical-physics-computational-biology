import unittest
from labs.M08 import model as m

class M08Tests(unittest.TestCase):
    def test_selection_consensus(self):
        self.assertAlmostEqual(m.selected_fraction(.5,.8,.2),.8)
        self.assertAlmostEqual(m.majority_error(.2),.104)
        self.assertEqual(m.majority_error(0),0)
        with self.assertRaises(ValueError):m.selected_fraction(.5,0,0)
    def test_geometry_and_coverage(self):
        self.assertEqual(m.pair_geometry(250,150,150),dict(overlap=50,observed=250,unobserved=0))
        self.assertEqual(m.pair_geometry(350,150,150)['unobserved'],50)
        self.assertEqual(m.n50([12,7,5,4]),7)
        self.assertAlmostEqual(m.poisson_breadth(3,2),.8008517265)
        self.assertEqual(sum(m.circular_depth(100,40,5)),200)
    def test_qc_roundtrip_and_trim(self):
        self.assertEqual(m.parse_fastq(m.fastq(m.READS)),m.READS)
        r=m.Read('r','ACGT',(30,30,10,10))
        self.assertAlmostEqual(m.qc([r])['expected_errors'],.202)
        self.assertAlmostEqual(m.qc([m.trim(r,min_tail_q=20)])['expected_errors'],.002)
        self.assertIsNone(m.trim(r,min_tail_q=20,min_len=3))
        with self.assertRaises(ValueError):m.parse_fastq('@x\nAC\n+\nI\n')
        with self.assertRaises(ValueError):m.parse_fastq(m.fastq([r,r]))
    def test_pairs(self):
        a=m.Read('x/1','ACGT',(30,)*4);b=m.Read('x/2','AC',(10,)*2)
        p,o,d=m.trim_pairs([(a,b)],min_tail_q=20)
        self.assertEqual((p,o,d),([],[a],0))
        with self.assertRaises(ValueError):m.trim_pairs([(b,a)])
    def test_qc_iterable_and_pair_identity(self):
        self.assertEqual(m.qc(iter(m.READS)),m.qc(m.READS))
        self.assertEqual(m.qc(iter([])),m.qc([]))
        r=m.READS[0]
        with self.assertRaises(ValueError):m.qc([r,r])
        distinct=m.Read('distinct',r.seq,r.q)
        self.assertEqual(m.qc([r,distinct])['bases'],2*len(r.seq))
        a=m.Read('p/1','A',(30,));b=m.Read('p/2','A',(30,))
        with self.assertRaises(ValueError):m.trim_pairs([(a,b),(a,b)])
        with self.assertRaises(ValueError):m.trim_pairs([(a,b),(a,b)],min_len=2)
        c=m.Read('q/1','A',(30,));d=m.Read('q/2','A',(30,))
        self.assertEqual(m.trim_pairs(iter([(a,b),(c,d)])),([(a,b),(c,d)],[],0))
    def test_exact_hits_cigar(self):
        self.assertEqual(m.hits('AAGC','GCTT'),[(0,'-')])
        self.assertEqual(len(m.hits(m.REF,'AGGCT')),2)
        self.assertEqual(m.hits('AT','AT'),[(0,'+'),(0,'-')])
        self.assertEqual(m.hits('NN','NN'),[])
        self.assertEqual(m.cigar_positions(3,'2M1D2M'),dict(bed=(2,7),query=4,observed=[2,3,5,6]))
        self.assertEqual(m.cigar_positions(5,'2S3M1I2M1D')['query'],8)
        with self.assertRaises(ValueError):m.cigar_positions(1,'3Mfoo')
    def test_project_input_identity_and_cigar_accounting(self):
        with self.assertRaises(ValueError):m.evaluate(m.REF,[m.READS[0],m.READS[0]])
        with self.assertRaises(ValueError):m.evaluate('',[])
        r=m.READS[0]
        x=m.evaluate(m.REF,[r,m.Read('distinct',r.seq,r.q)])
        self.assertEqual(x['counts'],{'unique':2})
        self.assertEqual(x['mapped_bases'],10)
        for minimum,expected in [(4,(5,3,0,16)),(6,(2,1,3,6)),(10,(0,0,5,0))]:
            out=m.evaluate(m.REF,m.READS,dict(suffix='CCC',min_tail_q=20,min_len=minimum))
            c=out['counts']
            self.assertEqual(sum(c.values()),5)
            self.assertEqual((out['qc']['reads'],c.get('unique',0),c.get('discarded',0),
                              out['mapped_bases']),expected)
            self.assertEqual(sum(out['coverage']['depth']),out['mapped_bases'])
        self.assertIsNone(out['unique_rate'])
        self.assertEqual(out['coverage']['breadth1'],0)
        self.assertEqual(m.cigar_positions(5,'2H3S4M1I2=1X2D3N1M2S1H'),
                         dict(bed=(4,17),query=14,observed=[4,5,6,7,8,9,10,16]))

    def test_project(self):
        p=m.project();a,b=p['before'],p['after']
        self.assertEqual((a['qc']['bases'],b['qc']['bases']),(32,27))
        self.assertEqual((a['mapped_bases'],b['mapped_bases']),(5,16))
        self.assertEqual(b['counts'],dict(unique=3,multiple=1,unmapped=1))
        self.assertEqual(sum(b['coverage']['depth']),16)
        self.assertAlmostEqual(b['coverage']['breadth1'],15/31)
        self.assertAlmostEqual(b['coverage']['breadth2'],1/31)
        self.assertEqual(p,m.project())

    def test_discrete_and_finite_domains(self):
        checks=[
            lambda:m.Read('x','A',(True,)),
            lambda:m.pair_geometry(6.5,3,4),
            lambda:m.n50([2,1.5]),
            lambda:m.n50([1,float('nan')]),
            lambda:m.depth_stats([0,float('inf')]),
            lambda:m.depth_stats([1,.25]),
            lambda:m.circular_depth(10,True,2),
            lambda:m.circular_depth(10,2,1.5),
            lambda:m.trim(m.READS[0],min_len=2.5),
            lambda:m.trim(m.READS[0],min_tail_q=True),
            lambda:m.cigar_positions(4.5,'1M'),
            lambda:m.cigar_positions(True,'1M'),
            lambda:m.cigar_positions(1,'3I'),
            lambda:m.poisson_breadth(float('nan')),
            lambda:m.poisson_breadth(float('inf')),
            lambda:m.poisson_breadth(3,True),
            lambda:m.majority_error(float('nan')),
            lambda:m.selected_fraction(True,.5,.5),
        ]
        for check in checks:
            with self.subTest(check=check),self.assertRaises(ValueError):check()

    def test_poisson_tail_numerical_stability(self):
        from math import expm1
        self.assertAlmostEqual(m.poisson_breadth(1e-12),-expm1(-1e-12),places=25)
        self.assertAlmostEqual(m.poisson_breadth(1e-6,2),4.999996666667916e-13,places=24)
        self.assertAlmostEqual(m.poisson_breadth(1000,1001),.491590632831494,places=10)
        self.assertAlmostEqual(m.poisson_breadth(1000,1000),.504205244180216,places=10)
        self.assertEqual(m.poisson_breadth(0,3),0)
        self.assertGreater(m.poisson_breadth(20,19),m.poisson_breadth(20,20))
