"""Production homepage contracts for the approved supplier qualification flow."""
from html.parser import HTMLParser
from pathlib import Path
import sys
import unittest
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import generate_site as site


class Markup(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.tags = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


class HomepageQualificationTests(unittest.TestCase):
    def test_photography_has_one_eager_frame_and_real_local_responsive_candidates(self):
        tags = Markup(site.render_homepage()).tags
        slides = [a for t, a in tags if t == 'picture' and 'data-hero-slide' in a]
        self.assertEqual(len(slides), 3)
        self.assertEqual([a['aria-hidden'] for a in slides], ['false', 'true', 'true'])
        images = [a for t, a in tags if t == 'img' and 'homepage-photography' in a.get('src', a.get('data-src', ''))]
        self.assertEqual(len(images), 3)
        self.assertEqual([a.get('fetchpriority') for a in images], ['high', None, None])
        self.assertIn('src', images[0])
        self.assertTrue(all('data-src' in a and 'src' not in a for a in images[1:]))
        for tag, attrs in tags:
            for key in ('src', 'data-src', 'srcset', 'data-srcset'):
                value = attrs.get(key, '')
                if 'homepage-photography' not in value:
                    continue
                for candidate in value.split(','):
                    path = ROOT / candidate.strip().split()[0].lstrip('/')
                    self.assertTrue(path.is_file(), path)
                    self.assertLess(path.stat().st_size, 450_000)
        play = next(a for t, a in tags if t == 'button' and 'data-hero-play' in a)
        self.assertEqual(play['type'], 'button')

    def test_jade_waves_is_the_supplier_being_evaluated(self):
        html = site.render_homepage()
        self.assertIn('Industrial materials and products from India. Raw materials, manufacturing consumables and industrial products for international buyers.', html)
        self.assertIn('Evaluate Our Products', html)
        self.assertIn('Qualify Us as Your Supplier', html)
        self.assertIn('Building Supply Relationships', html)
        self.assertIn("Let's start a conversation.", html)
        self.assertNotIn('data-qualification-timing', html)
        self.assertIn('How can we help you?', html)
        self.assertIn("Let's Connect", html)
        for outdated in ('Project Second Source', 'helps you identify', 'Exploring alternative suppliers', 'Connecting global businesses'):
            self.assertNotIn(outdated, html)

    def test_shared_identity_and_unverified_market_labels_are_consistent(self):
        for html in [site.render_homepage(), site.material_pages.render_meet_deep_page(vars(site)), site.render_export_markets_page(), *[site.render_product_page(p) for p in site.CATALOGUE_PRODUCTS]]:
            self.assertIn('Before you need us, know us.', html)
            for outdated in ('Quality Products.', 'Lasting Partnerships.', 'Specification to shipment.', 'Materials and piping from India.'):
                self.assertNotIn(outdated, html)
        home = site.render_homepage()
        self.assertIn('Markets open for enquiries', home)
        self.assertNotIn('aria-label="Export destinations"', home)
        self.assertIn('deep-mehta-ceo-ccde70-160.webp', home)
        self.assertIn('Industrial Materials &amp; Products Supplier from India', home)

    def test_company_copy_and_product_schema_do_not_invent_manufacturing_ownership(self):
        note = site.material_pages.render_meet_deep_page(vars(site))
        self.assertIn('Managing Partner', note)
        self.assertNotIn('We manufacture', note)
        self.assertNotIn('manufacturer-led', note)
        self.assertNotIn('"jobTitle": "CEO"', note)
        for product in site.CATALOGUE_PRODUCTS:
            self.assertNotIn('"manufacturer":', site.render_product_page(product))

    def test_production_seo_analytics_and_local_resources_are_preserved(self):
        html = site.render_homepage()
        self.assertNotIn('previews/', html)
        self.assertNotIn('noindex', html)
        self.assertIn('href="https://jadewavesenterprise.com/"', html)
        self.assertIn(site.GA4_MEASUREMENT_ID, html)
        self.assertEqual(html.count('<h1 '), 1)
        tags = Markup(html).tags
        ids = [a['id'] for _, a in tags if 'id' in a]
        self.assertEqual(len(ids), len(set(ids)))
        for tag, attrs in tags:
            target = urlsplit(attrs.get('href', ''))
            if tag == 'a' and target.fragment and target.path in ('', './'):
                self.assertIn(target.fragment, ids)
            path = attrs.get('src', '') if tag == 'script' else attrs.get('href', '') if tag == 'link' and attrs.get('rel') == 'stylesheet' else ''
            if path and not urlsplit(path).scheme:
                self.assertTrue((ROOT / urlsplit(path).path.lstrip('/')).is_file(), path)

    def test_form_has_only_required_contact_fields_and_existing_delivery_contract(self):
        tags = Markup(site.render_homepage()).tags
        required = [a.get('name') for t, a in tags if t in ('input', 'select', 'textarea') and 'required' in a]
        self.assertEqual(required, ['name', 'email'])
        forms = [a for t, a in tags if t == 'form' and 'data-inquiry-form' in a]
        self.assertEqual(len(forms), 1)
        self.assertEqual(forms[0]['data-inquiry-endpoint'], site.INQUIRY_ENDPOINT)
        self.assertTrue(any(a.get('name') == 'request_type' and a.get('value') == 'General Inquiry' for _, a in tags))
        self.assertFalse(any(a.get('type') == 'file' for _, a in tags))
