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
