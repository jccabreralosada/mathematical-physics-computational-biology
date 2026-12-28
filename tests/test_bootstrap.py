import unittest
from scripts.validate import DENY, DOWNLOADS, Links, source
class TestBootstrap(unittest.TestCase):
    def test_manifest(self): source()
    def test_paths(self):
        for path in ('docs/notes.pdf','events/record.json','.env','x/private.key','evidence/a'):
            self.assertTrue(DENY.search(path),path)
        self.assertFalse(DENY.search('modules/manifest.json'))
    def test_discovery_download_is_exact(self):
        self.assertIn('labs/M07/discovery.py', DOWNLOADS)
        self.assertNotIn('labs/M07/discovery.csv', DOWNLOADS)
        self.assertNotIn('labs/M07/unreviewed.py', DOWNLOADS)
    def test_html_parser(self):
        parser=Links(); parser.feed('<a href="about.html">x</a><img src="asset.png">')
        self.assertEqual(parser.links,['about.html','asset.png'])
