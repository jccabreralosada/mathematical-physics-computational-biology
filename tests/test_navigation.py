import unittest
from scripts.navigation import catalog, expected, footer, ROOT

class NavigationTests(unittest.TestCase):
    def test_generated(self):
        self.assertTrue(all(p.read_text()==s for p,s in expected().items()))
    def test_route(self):
        groups,seq=catalog()
        paths=[x[0] for x in seq]
        self.assertEqual(len(paths),261)
        self.assertEqual(len(paths),len(set(paths)))
        self.assertEqual(paths[0],'modules/M01/index.qmd')
        self.assertEqual(paths[-3:],['modules/M12/lab.qmd','modules/M12/review.qmd','modules/M12/resources.qmd'])
        self.assertIn('../U02/index.qmd',footer(seq,3))
        self.assertIn('../lab.qmd',footer(seq,12))
        self.assertIn('../M02/index.qmd',footer(seq,15))
        self.assertIn('../M03/index.qmd',footer(seq,34))
        self.assertIn('../M04/index.qmd',footer(seq,56))
        self.assertIn('../M05/index.qmd',footer(seq,75))
        self.assertIn('../M06/index.qmd',footer(seq,103))
        self.assertIn('../M07/index.qmd',footer(seq,125))
        self.assertIn('../M08/index.qmd',footer(seq,150))
        self.assertIn('../M09/index.qmd',footer(seq,169))
        self.assertIn('../M10/index.qmd',footer(seq,194))
        self.assertIn('../M11/index.qmd',footer(seq,216))
        self.assertIn('../M12/index.qmd',footer(seq,241))
        self.assertIn('curriculum.qmd',footer(seq,260))
        self.assertTrue(all((ROOT/p).exists() for p in paths))
        self.assertFalse(groups['A'] or groups['B'])
    def test_module_heading(self):
        self.assertIn('8.5 h\n\n## Material de estudio',(ROOT/'modules/M01/index.qmd').read_text())
    def test_refs_precede_navigation(self):
        for p in (ROOT/'modules').glob('M*/U*/L*.qmd'):
            s=p.read_text()
            self.assertEqual(s.count('{#refs}'),1)
            self.assertLess(s.index('{#refs}'),s.index('<!-- study-navigation:start -->'))

    def test_compact_toolbar_keeps_study_location(self):
        self.assertIn('bread-crumbs: false',(ROOT/'_quarto.yml').read_text())
        _, seq=catalog()
        for path, _, _ in seq:
            self.assertIn('{.study-location}',(ROOT/path).read_text())
