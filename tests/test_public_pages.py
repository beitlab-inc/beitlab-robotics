"""The public site hosts Studio's legal documents, but never its application."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from tools.site import build_site as site


class PublicPages(unittest.TestCase):
    def test_legal_documents_are_bilingual_and_indexed(self):
        config = json.loads((site.SITE / 'site.json').read_text())
        builder = site.Builder(config)
        with tempfile.TemporaryDirectory() as temp, patch.object(site, 'OUT', Path(temp)):
            for rel in ('docs/index.html', 'docs/legal/terms.html', 'docs/legal/privacy.html'):
                builder.build_page(site.SITE / 'pages' / rel)
            builder.write_agent_files()
            urls = builder.sitemap_urls()
            self.assertIn('docs/', urls)
            docs = (site.OUT / 'docs/index.html').read_text()
            self.assertIn('href="https://studio.beitlab.com/studio/', docs)
            for name, title in (('terms', 'Terms of Use'), ('privacy', 'Privacy Policy')):
                with self.subTest(page=name):
                    rel = f'docs/legal/{name}.html'
                    self.assertIn(f'href="../{rel}">{title}</a>', docs)
                    page = (site.OUT / rel).read_text()
                    self.assertIn(f'<h1>{title}</h1>', page)
                    self.assertIn('<time datetime="2026-12-18">', page)
                    self.assertEqual(page.count('<code>2026-12-17</code>'), 2)
                    self.assertIn('<section id="es" lang="es"', page)
                    self.assertNotIn('<meta name="robots" content="noindex">', page)
                    self.assertIn(rel, urls)
                    self.assertTrue((site.OUT / rel).with_suffix('.md').is_file())
            terms = (site.OUT / 'docs/legal/terms.html').read_text()
            privacy = (site.OUT / 'docs/legal/privacy.html').read_text()
            self.assertIn('You retain ownership of the work you bring to or create in Studio.', terms)
            self.assertIn('href="privacy.html#es"', terms)
            self.assertIn('href="mailto:studio@beitlab.com"', privacy)

    def test_pricing_preview_includes_examples_and_an_external_studio_link(self):
        home = (site.SITE / 'pages/index.html').read_text()
        pricing = home.split('id="pricing"', 1)[1].split('</section>', 1)[0]
        self.assertIn('Pricing preview', pricing)
        self.assertIn('https://studio.beitlab.com/studio/', pricing)
        self.assertIn('GPU minute uses 5 credits', pricing)
        for name, price, credits, minutes in (('On-demand', 0, 0, 0), ('Maker', 20, 1800, 6 * 30),
                                              ('Pro', 50, 4650, 20 * 30), ('Lab', 100, 9900, 30 * 60)):
            with self.subTest(plan=name):
                card = pricing.split(f'<h3>{name}</h3>', 1)[1].split('</article>', 1)[0]
                self.assertIn(f'${price} <small>/ month</small>', card)
                self.assertIn(f'{minutes * 5:,} credits used', card)
                if credits:
                    self.assertIn(f'{credits:,} credits / month', card)
                    self.assertIn(f'{credits - minutes * 5:,} left', card)
                else:
                    self.assertIn('No included credits', card)

    def test_gpu_cost_with_keyboard_and_mobile_layout(self):
        try:
            from playwright.sync_api import Error, sync_playwright
        except ImportError:
            self.skipTest('Playwright is needed for the calculator test')
        with sync_playwright() as pw:
            try:
                browser = pw.chromium.launch()
            except Error as error:
                if "Executable doesn't exist" in str(error):
                    self.skipTest('Install Chromium for the calculator test')
                raise
            page = browser.new_page(viewport={'width': 360, 'height': 800})
            home = (site.SITE / 'pages/index.html').read_text()
            pricing = home.split('id="pricing"', 1)[1].split('</section>', 1)[0]
            page.set_content('<section class="section alt pricing" id="pricing"' + pricing + '</section>')
            page.add_style_tag(path=site.SITE / 'assets/css/site.css')
            page.add_script_tag(path=site.SITE / 'assets/js/site.js')
            slider = page.get_by_label('GPU time per run')
            for key, minutes in (('Home', 5), ('End', 120), ('ArrowLeft', 115)):
                slider.press(key)
                credits = minutes * 5
                output = page.locator('#gpu-cost').inner_text()
                self.assertIn(f'{minutes} min = {credits} credits', output)
                self.assertIn(f'${credits / 100:.2f} pay as you go', output)
            self.assertTrue(page.evaluate('document.documentElement.scrollWidth <= innerWidth'))
            browser.close()

    def test_app_sources_cannot_enter_the_public_build(self):
        for rel in ('pages/studio', 'pages/ops', 'assets/studio'):
            with self.subTest(path=rel), tempfile.TemporaryDirectory() as temp:
                self.assertFalse((site.SITE / rel).exists())
                root = Path(temp)
                (root / rel).mkdir(parents=True)
                with patch.object(site, 'SITE', root), patch.object(site, 'OUT', root / 'out'):
                    with self.assertRaisesRegex(SystemExit, 'Studio application files'):
                        site.Builder({'docs_nav': []}).run()
                    self.assertFalse(site.OUT.exists())


if __name__ == '__main__':
    unittest.main()
