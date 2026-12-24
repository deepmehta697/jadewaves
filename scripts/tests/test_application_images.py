"""Explicit application imagery contracts and repeat-pass stability."""
import sys,unittest,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from templates.application_images import apply,image_markup,MAPPING
class ApplicationImageTests(unittest.TestCase):
 def test_every_mapping_has_real_asset_and_alt(self):
  for title in MAPPING:
   img=image_markup(title)
   self.assertIn('alt="',img,title)
   src=re.search(r'src="([^"]+)',img)[1]
   self.assertTrue((ROOT/src.lstrip('/')).is_file(),src)
 def test_repeat_render_removes_prior_duplicates(self):
  s='<article><img src="old.jpg"><img src="duplicate.jpg"><h3>Abrasive Grade Selection and Trial Evaluation</h3><p>Original application copy.</p></article>'
  a=apply(s);self.assertEqual(a,apply(a));self.assertEqual(a.count('<img '),1);self.assertIn('Original application copy.',a)
 def test_hdpe_pass_preserves_other_uses_of_same_photo(self):
  s='<article><h3>Salt for Chemical Industries</h3></article>'
  self.assertIn('<img ',apply(s));self.assertEqual(apply(s),apply(apply(s)))
