from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
PAGES = ('index','about','curriculum','study-guide','bibliography','glossary','template-preview')

class RootPagesTest(unittest.TestCase):
    def test_root_qmd_links(self):
        for page in PAGES:
            source=(ROOT/f'{page}.qmd').read_text()
            for link in re.findall(r'\]\(([^)#]+\.qmd)(?:#[^)]+)?\)', source):
                self.assertTrue((ROOT/link).is_file(), (page,link))

    def test_guide_routes_all_developed(self):
        guide=(ROOT/'study-guide.qmd').read_text()
        for n in range(1,13):
            for page in ('index','lab','review'):
                self.assertIn(f'(modules/M{n:02d}/{page}.qmd)',guide)

    def test_preview_math_delimiters(self):
        source=(ROOT/'template-preview.qmd').read_text()
        self.assertEqual(source.count('$$'),4)
        self.assertEqual(source.replace('$$','').count('$'),4)
        for raw in (r'\[',r'\]',r'\(',r'\)'):
            self.assertNotIn(raw,source)
