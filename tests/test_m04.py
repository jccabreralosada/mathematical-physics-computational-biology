import unittest,json,hashlib
from pathlib import Path
from labs.M04.model import *

class M04Tests(unittest.TestCase):
    def test_genetics(self):
        self.assertAlmostEqual(allele_frequency(36,48,16),.6)
        self.assertAlmostEqual(sum(hardy(.6)),1)
        self.assertAlmostEqual(selection(.4,1.2,1.1,1),.4222222222222222)
        self.assertAlmostEqual(selection(.75,.9,1,.7),.75)
        self.assertEqual(selection(0,1,2,1),0)
        self.assertAlmostEqual(mutation(.8,.02,.01),.786)
        self.assertAlmostEqual(migration(.2,.8,.1),.26)
        self.assertAlmostEqual(fst([.2,.8]),.36)
        self.assertEqual(drift(1,20,10,2),[1]*11)
        self.assertEqual(drift(.5,20,10,8),drift(.5,20,10,8))
        self.assertAlmostEqual(expected_heterozygosity(.5,20,20),.5*.975**20)
    def test_phylogeny(self):
        self.assertEqual(hamming("ACGT","AGGT"),1)
        self.assertAlmostEqual(jc(.25),-.75*log(2/3))
        with self.assertRaises(ValueError): jc(.75)
        self.assertEqual(align("AC","AG"),(0,"AC","AG"))
        self.assertEqual(align("","A"),(-2,"-","A"))
        self.assertEqual(upgma(list("ABCD"),[[0,2,8,8],[2,0,8,8],[8,8,0,4],[8,8,4,0]])[0],"((A:1,B:1):3,(C:2,D:2):2);")
    def test_models(self):
        self.assertEqual(logistic(100,.2,500,0),100)
        self.assertEqual(logistic(500,.2,500,3),500)
        self.assertAlmostEqual(marker_fraction(.42,.9,.1),.4)
        with self.assertRaises(ValueError): marker_fraction(.5,.5,.5)
        self.assertEqual(composition([100,300]),composition([1,3]))
        self.assertAlmostEqual(shannon([1,1]),log(2))
        self.assertEqual(simpson([1,3]),.625)
        self.assertAlmostEqual(bray([100,100],[100,300]),1/3)
        self.assertAlmostEqual(relaxation(1,.5,4),exp(-2))
        self.assertEqual(euler(1,.5,5,4)[-1],5.0625)
    def test_proteins(self):
        self.assertEqual(hashlib.md5(HUMAN.encode()).hexdigest(),"b6ea07ccd5812b42ea024c079a4ddb8f")
        self.assertEqual(hashlib.md5(MOUSE.encode()).hexdigest(),"c01264b2754d744125c7593c9dc7e2d4")
        s,x,y=align(HUMAN,MOUSE)
        self.assertEqual((s,len(x),sum(a==b for a,b in zip(x,y))),(291,335,314))
        self.assertEqual(x.replace("-",""),HUMAN)
        self.assertEqual(y.replace("-",""),MOUSE)
    def test_notebook(self):
        nb=json.loads((Path(__file__).parents[1]/"labs/M04/M04.ipynb").read_text())
        self.assertEqual(sum(c["cell_type"]=="code" for c in nb["cells"]),7)
        self.assertTrue(all(c["execution_count"] for c in nb["cells"] if c["cell_type"]=="code"))
