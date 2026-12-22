"""Cross-module source checks, including captions and navigation-visible text."""
from pathlib import Path
import json
import unittest
from scripts.math_notation import unwrapped_math

ROOT=Path(__file__).resolve().parents[1]

class TestPublishedNotation(unittest.TestCase):
    def test_all_developed_source(self):
        modules=json.loads((ROOT/'modules/manifest.json').read_text())['modules']
        for module in modules:
            if module['status']=='planned':
                continue
            paths=sorted((ROOT/'modules'/module['id']).rglob('*.qmd'))
            self.assertTrue(paths)
            for p in paths:
                with self.subTest(path=p.relative_to(ROOT)):
                    self.assertEqual(unwrapped_math(p.read_text()), [])
    def test_heading_link_caption_visible(self):
        self.assertEqual(unwrapped_math("## Media x_i\n[Valor x_i](some_file.qmd)\n![Integral ∫](fig.png)"), [(1,"x_i"),(2,"x_i"),(3,"∫")])
        self.assertTrue(unwrapped_math(r"Texto \frac{a}{b}"))
    def test_protected_metadata_code_math(self):
        s="---\nfile_id: abc_def\n---\n\n~~~python\nx_i=2\n~~~\n$\\frac{x_i}{2}$\n[`ABC_12`](ref_file.qmd)\n"
        self.assertEqual(unwrapped_math(s), [])
        self.assertEqual(unwrapped_math(s+"x_i\n"),[(10,"x_i")])
