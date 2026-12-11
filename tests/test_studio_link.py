"""The public site links into Studio at site.json's absolute studio_url.

robotics.beitlab.com is GitHub Pages and does not serve /studio/; studio.beitlab.com does.
"""
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location(
    'build_site', Path(__file__).resolve().parents[1] / 'tools/site/build_site.py')
site = importlib.util.module_from_spec(spec)
spec.loader.exec_module(site)

STUDIO = 'https://studio.beitlab.com/studio/'


class StudioLink(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.addCleanup(setattr, site, 'OUT', site.OUT)
        site.OUT = Path(self.temp.name)
        self.config = json.loads((site.SITE / 'site.json').read_text(encoding='utf-8'))

    def build(self, rel, config=None):
        site.Builder(config or self.config).build_page(site.SITE / 'pages' / rel)
        return (site.OUT / rel).read_text(encoding='utf-8')

    def test_configured(self):
        self.assertEqual(self.config['studio_url'], STUDIO)

    def test_header_on_every_depth(self):
        for rel in ('index.html', 'docs/index.html', 'docs/studio/index.html'):
            self.assertIn(f'<a href="{STUDIO}">Studio</a>', self.build(rel), rel)

    def test_homepage_button(self):
        self.assertIn(f'<a class="btn" href="{STUDIO}">Open Studio</a>', self.build('index.html'))

    def test_empty_falls_back_to_relative(self):
        config = dict(self.config, studio_url='')
        self.assertIn('<a href="../studio/index.html">Studio</a>', self.build('docs/index.html', config))


if __name__ == '__main__':
    unittest.main()
