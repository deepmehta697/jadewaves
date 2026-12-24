"""Homepage dispatch replaces repeated plant photography, not product footage."""
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import generate_site as site
from test_bentonite_media import Tags, boxes


class HomeDispatchTests(unittest.TestCase):
    def test_supplier_evaluation_retains_four_steps_without_the_plant_image(self):
        html = site.render_homepage()
        process = html.split('id="process"', 1)[1].split('</section>', 1)[0]
        self.assertEqual(process.count('<li>'), 4)
        for step in ('Share Your Requirements', 'Identify the Right Product', 'Evaluate Samples and Technical References', 'Qualify Jade Waves as Your Supplier'):
            self.assertIn('<h3>'+step+'</h3>', process)
        self.assertNotIn('<img ', process)
        self.assertNotIn('packing-area', html)

    def test_dispatch_replaces_the_entire_field_evidence_gallery(self):
        html = site.render_homepage()
        self.assertNotIn('Field evidence', html)
        self.assertNotIn('class="ml-gallery"', html)
        self.assertNotIn('The material. The handling. The paperwork.', html)
        self.assertIn('See packing &amp; dispatch', html)
        self.assertIn('href="operations/"', html)
        self.assertLess(html.index('id="dispatch-footage"'), html.index('id="markets"'))
        self.assertLess(html.index('id="product-ranges"'), html.index('id="process"'))
        self.assertLess(html.index('id="process"'), html.index('id="dispatch-footage"'))

    def test_loading_footage_is_available_without_another_large_video_block(self):
        html = site.render_homepage()
        self.assertIn('href="assets/dispatch/dispatch-loading.mp4"', html)
        self.assertFalse([a for t,a in Tags(html).tags if t=='video'])
        self.assertIn('Actual bagged cargo prepared for container dispatch',html)

    def test_dispatch_asset_is_small_fast_start_and_has_no_audio_track(self):
        for path, budget in [('assets/jcb.mp4', 3_500_000),
                             ('assets/dispatch/dispatch-loading.mp4', 1_700_000)]:
            with self.subTest(path=path):
                self.check_dispatch_asset(path, budget)

    def check_dispatch_asset(self, path, budget):
        data = (ROOT/path).read_bytes()
        self.assertLess(len(data), budget)
        top = list(boxes(data)); kinds = [k for k, _, _ in top]
        self.assertLess(kinds.index(b'moov'), kinds.index(b'mdat'))
        _, start, end = next(b for b in top if b[0] == b'moov')
        handlers = []
        for kind, ts, te in boxes(data, start, end):
            if kind != b'trak': continue
            for kind, ms, me in boxes(data, ts, te):
                if kind != b'mdia': continue
                for kind, hs, _ in boxes(data, ms, me):
                    if kind == b'hdlr': handlers.append(data[hs+8:hs+12])
        self.assertEqual(handlers, [b'vide'])

    def test_new_dispatch_clip_is_not_added_to_any_product_page(self):
        for product in site.CATALOGUE_PRODUCTS:
            self.assertNotIn('assets/dispatch/', site.render_product_page(product))


if __name__ == '__main__': unittest.main()
