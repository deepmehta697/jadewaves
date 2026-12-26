"""The requested refinement preserves scope, deep links and source values."""
from pathlib import Path
import sys,json,re,unittest
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
import generate_site as g
from templates import product_ranges,six_divisions
class RefinementTests(unittest.TestCase):
 def test_public_piping_scope_preserves_the_underlying_catalogue(self):
  raw=json.loads((ROOT/'assets/product-ranges/catalogue.json').read_text())
  self.assertEqual(len(raw),220)
  self.assertTrue(any(x['id']=='p05-15' for x in raw))
  self.assertEqual(len(product_ranges.entries()),34)
  self.assertTrue(all(p['group']=='Pipes' or p['group'].endswith('fittings') for p in product_ranges.entries()))
 def test_home_divisions_are_distinct_material_images(self):
  from templates.site_redesign import DIVISION_PHOTOS
  self.assertEqual(len(DIVISION_PHOTOS),6)
  self.assertEqual(len({v[0] for v in DIVISION_PHOTOS.values()}),6)
  self.assertNotIn('pouring',str(DIVISION_PHOTOS))
 def test_silica_full_resolution_remains_available_for_zoom(self):
  html=g.render_product_page(g.PRODUCTS_BY_SLUG['silica-sand'])
  self.assertIn('srcset=',html)
  self.assertIn('data-pb-full="/assets/silica-sand-user-sample.jpg"',html)
 def test_steel_group_links_land_on_their_technical_disclosure(self):
  from templates.steel_products import PRODUCTS,render
  html=render(vars(g))
  for p in PRODUCTS:self.assertIn('<details class="steel-item steel-specification" id="'+p['slug']+'">',html)
  self.assertIn('data-prefill-product="MS Flat Bars"',html)
 def test_priority_industries_reuse_established_application_routes(self):
  from templates.site_redesign import industry_url
  self.assertEqual(industry_url('Ceramics & Sanitaryware'),'/applications/quartz-sand-for-ceramics-and-tiles/')
  self.assertEqual(industry_url('Power Plants'),'/applications/silica-sand-for-power-plants/')
  self.assertEqual(industry_url('Glass Manufacturing'),'/industries/glass-manufacturing/')
 def test_only_approved_product_registry_is_present(self):
  rows=six_divisions.records(vars(g));self.assertEqual(len(rows),36)
  self.assertFalse(any('ferro manganese' in p['name'].lower() for p in rows.values()))
