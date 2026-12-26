from pathlib import Path
import sys,json,unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import generate_site as g
from scripts.audit_application_keywords import DOM
class CompactForms(unittest.TestCase):
 def check(self,html):
  forms=[n for n in DOM(html).root.walk() if n.tag=='form' and 'data-inquiry-form' in n.attrs]
  self.assertTrue(forms)
  for form in forms:
   visible=[n for n in form.walk() if n.tag in {'input','textarea','select'} and n.attrs.get('type')!='hidden' and not any(a.tag=='details' for a in n.ancestors())]
   self.assertEqual({n.attrs.get('name') for n in visible},{'name','company','email','notes','request_type'})
   self.assertEqual({n.attrs.get('name') for n in visible if 'required' in n.attrs},{'name','email'})
   self.assertEqual(len([n for n in form.walk() if n.tag=='details' and 'data-quotation-details' in n.attrs]),1)
   self.assertIn('data-recaptcha-configured',form.attrs)
  return forms
 def test_general_conversation_is_exactly_four_fields(self):
  forms=self.check(g.render_homepage());self.assertEqual(json.loads(forms[0].attrs['data-conversation-context']),{'originating_page':'/'})
  html=g.render_homepage();self.assertIn("Let's start a conversation.",html);self.assertIn("I'd be happy to hear from you.",html)
  self.assertNotIn('data-qualification-timing',html);self.assertNotIn('assets/homepage-qualification.js',html)
 def test_product_and_application_contexts_are_preserved_without_asking_again(self):
  self.check(g.render_product_page(g.PRODUCTS_BY_SLUG['salt']))
  for path in g.application_pages.PAGES:
   form=self.check(g.application_pages.render(vars(g),path))[0];context=json.loads(form.attrs['data-conversation-context'])
   self.assertTrue(context['product']);self.assertIn(context['target_market'],['Vietnam','Philippines'])
 def test_personalized_video_pages_remain_direct_contact_first(self):
  source=(Path(g.ROOT)/'templates/introductions.py').read_text().split('def render_unlisted',1)[1].split('def ',1)[0]
  self.assertNotIn('<form',source);self.assertIn('Reply to Deep',source)
