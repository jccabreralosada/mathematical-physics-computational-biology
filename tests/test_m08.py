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
    def test_exact_hits_cigar(self):
        self.assertEqual(m.hits('AAGC','GCTT'),[(0,'-')])
        self.assertEqual(len(m.hits(m.REF,'AGGCT')),2)
        self.assertEqual(m.hits('AT','AT'),[(0,'+'),(0,'-')])
        self.assertEqual(m.hits('NN','NN'),[])
        self.assertEqual(m.cigar_positions(3,'2M1D2M'),dict(bed=(2,7),query=4,observed=[2,3,5,6]))
        self.assertEqual(m.cigar_positions(5,'2S3M1I2M1D')['query'],8)
        with self.assertRaises(ValueError):m.cigar_positions(1,'3Mfoo')
    def test_project(self):
        p=m.project();a,b=p['before'],p['after']
        self.assertEqual((a['qc']['bases'],b['qc']['bases']),(32,27))
        self.assertEqual((a['mapped_bases'],b['mapped_bases']),(5,16))
        self.assertEqual(b['counts'],dict(unique=3,multiple=1,unmapped=1))
        self.assertEqual(sum(b['coverage']['depth']),16)
        self.assertAlmostEqual(b['coverage']['breadth1'],15/31)
        self.assertAlmostEqual(b['coverage']['breadth2'],1/31)
        self.assertEqual(p,m.project())
