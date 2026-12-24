import json
import re
import sys
import unittest
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import generate_site as site
from templates import product_ranges


class HDPESEOTests(unittest.TestCase):
    def test_focused_pages_match_catalogue_items_and_reciprocal_links(self):
        renderer = product_ranges.Renderer(vars(site))
        for path, product in product_ranges.HDPE_PAGES.items():
            html = renderer.hdpe_product(path)
            items = [e for e in product_ranges.entries() if e['material'] == 'HDPE' and e['group'] == product['group']]
            data = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)[1])
            item_list = next(x for x in data if x['@type'] == 'ItemList')
            self.assertEqual([e['name'] for e in items], [x['name'] for x in item_list['itemListElement']])
            self.assertEqual([x['@type'] for x in data], ['CollectionPage', 'BreadcrumbList', 'ItemList'])
            self.assertIn('href="' + site.BASE_URL + path + '"', html)
            self.assertEqual(len(re.findall(r'<h1\b', html)), 1)
            self.assertNotIn('noindex', html)
            for item in items:
                self.assertIn(item['id'] + '#catalogue', html)
                self.assertIn('#page=' + str(item['page']), html)
            for related in product_ranges.HDPE_PAGES:
                self.assertIn('href="' + related.lstrip('/') + '"', html)
            self.assertIn('Image credits', html)
            self.assertNotIn('HDPE photo credit', html)
            self.assertNotIn('aggregateRating', html)
            self.assertNotIn('"offers"', html)

    def test_monitoring_adds_new_ranges_without_changing_market_filter(self):
        sys.path.insert(0, str(ROOT / 'scripts/seo'))
        from config import load_config
        config, _ = load_config()
        targets = {x['path'] for x in config['keyword_targets']}
        supplement = json.loads((ROOT/'config/seo-targets.json').read_text())
        self.assertTrue(set(supplement['priority_pages']) <= targets)
        self.assertEqual(config['search_console_excluded_countries'], ['ind'])
        for path in targets:
            self.assertFalse(urlsplit(path).query)


if __name__ == '__main__':
    unittest.main()
