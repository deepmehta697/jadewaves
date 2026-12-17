"""Application/locale crawl, preserved SEO, form and production build contracts."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import json,re,sys,unittest,subprocess
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
import generate_site as site
from templates import application_pages as app
from templates.application_content import PAGES,POWER_PATH,QUARTZ_PATH,VI_PATH

class Tags(HTMLParser):
    def __init__(self,html):super().__init__();self.tags=[];self.feed(html)
    def handle_starttag(self,tag,attrs):self.tags.append((tag,dict(attrs)))

class ApplicationTests(unittest.TestCase):
    def test_mandatory_keyword_placements_on_generated_pages(self):
        from scripts.audit_application_keywords import audit
        result=audit()
        self.assertEqual(result['errors'],[])
        self.assertEqual(len(result['pages']),3)
        self.assertTrue(all(p['preserved'] for p in result['preservation']))

    def test_supplied_quartz_specifications_and_photos_match_in_both_languages(self):
        class Rows(HTMLParser):
            def __init__(self,html):
                super().__init__();self.rows=[];self.in_body=False;self.cell=None;self.feed(html)
            def handle_starttag(self,tag,attrs):
                if tag=='tbody':self.in_body=True
                if self.in_body and tag=='tr':self.row=[]
                if self.in_body and tag in {'th','td'}:self.cell=''
            def handle_data(self,data):
                if self.cell is not None:self.cell+=data
            def handle_endtag(self,tag):
                if tag in {'td','th'} and self.cell is not None:
                    self.row.append(self.cell);self.cell=None
                if tag=='tr' and self.in_body:self.rows.append(self.row)
                if tag=='tbody':self.in_body=False
        expected=[
            ['0.1–0.4 mm','Premium','>99.5%','0.02%','0.01%','≥92','0.30','≤1','≥82'],
            ['0.3–0.7 mm','Premium','>99.5%','0.02%','0.01%','≥90','0.30','≤1','≥75'],
            ['0.6–1.2 mm','Premium','>99.5%','0.02%','0.01%','≥86','0.20','≤1','≥70'],
            ['1.2–2.5 mm','Premium','>99.5%','0.02%','0.01%','≥75','0.40','≤1.5','≥55'],
            ['150 Mesh','>99.5%','0.02%','0.01%','≥83'],
            ['325 Mesh','>99.5%','0.02%','0.01%','≥80'],
        ]
        from templates.application_quartz_grades import render
        for lang in ['en','vi']:
            fragment=render(lang)
            rows=Rows(fragment).rows
            rows=[[('Premium' if cell=='Cao cấp' else cell) for cell in row] for row in rows]
            self.assertEqual(rows,expected)
            tags=Tags(fragment).tags
            photos=[a for t,a in tags if t=='img']
            self.assertEqual(len(photos),5)
            self.assertEqual(len({a['src'] for a in photos}),5)
            self.assertTrue(all(a['alt'] and a['loading']=='lazy' and (ROOT/a['src']).is_file() for a in photos))
            self.assertIn('id="material-grades"',app.render(vars(site),VI_PATH if lang=='vi' else QUARTZ_PATH))
        self.assertNotIn('id="material-grades"',app.render(vars(site),POWER_PATH))

    def test_unique_metadata_canonicals_and_application_schemas(self):
        for path,p in PAGES.items():
            html=app.render(vars(site),path);tags=Tags(html).tags
            self.assertIn('<html lang="'+p['lang']+'">',html)
            self.assertIn('<h1 id="page-heading">',html);self.assertEqual(html.count('<h1 '),1)
            self.assertIn(('link',{'rel':'canonical','href':site.BASE_URL+path}),tags)
            self.assertIn(p['description'],next(a['content'] for t,a in tags if t=='meta' and a.get('name')=='description'))
            self.assertIn('Know us before you need us.',html)
            self.assertIn('G-9BRL4JKNN6',html);self.assertNotIn('noindex',html)
            schemas=json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',html,re.S)[1])
            self.assertEqual([s['@type'] for s in schemas],['WebPage','BreadcrumbList'])
            self.assertEqual(schemas[0]['inLanguage'],p['lang'])
            self.assertEqual(schemas[0]['url'],site.BASE_URL+path)
            self.assertNotIn('"manufacturer"',html);self.assertNotIn('"aggregateRating"',html)
            image=next(a['content'] for t,a in tags if t=='meta' and a.get('property')=='og:image')
            self.assertIn('/assets/applications/'+p['image'],image)

    def test_quartz_languages_are_reciprocal_and_self_canonical(self):
        for path in [QUARTZ_PATH,VI_PATH]:
            tags=Tags(app.render(vars(site),path)).tags
            alternate={a['hreflang']:a['href'] for t,a in tags if t=='link' and a.get('rel')=='alternate'}
            self.assertEqual(alternate,{'en':site.BASE_URL+QUARTZ_PATH,'vi':site.BASE_URL+VI_PATH,'x-default':site.BASE_URL+QUARTZ_PATH})
        self.assertNotIn('hreflang=',app.render(vars(site),POWER_PATH))

    def test_internal_assets_fragments_and_no_duplicate_ids(self):
        for path in PAGES:
            tags=Tags(app.render(vars(site),path)).tags
            ids=[a['id'] for _,a in tags if 'id' in a];self.assertEqual(len(ids),len(set(ids)))
            for tag,a in tags:
                for key in ['src','href']:
                    target=urlsplit(a.get(key,''))
                    if target.scheme or target.netloc or not target.path:continue
                    p=target.path.lstrip('/')
                    if target.fragment and '/'+p==path:self.assertIn(target.fragment,ids)
                    if p.startswith('assets/') or p.endswith('.js') or p.endswith('.css'):
                        self.assertTrue((ROOT/p).is_file(),p)
                    elif p.endswith('/') and '/'+p not in PAGES:
                        self.assertTrue((ROOT/p/'index.html').is_file(),p)

    def test_forms_reuse_delivery_contract_and_catalogue_identity(self):
        for path,p in PAGES.items():
            tags=Tags(app.render(vars(site),path)).tags
            forms=[a for t,a in tags if t=='form' and 'data-inquiry-form' in a]
            self.assertEqual(len(forms),1);form=forms[0]
            self.assertEqual(form['data-inquiry-endpoint'],site.INQUIRY_ENDPOINT)
            self.assertEqual(form['data-application-inquiry'],p['key'])
            self.assertEqual(form['data-inquiry-language'],p['lang'])
            self.assertEqual([a['name'] for t,a in tags if t=='input' and 'required' in a],['name','email'])
            self.assertTrue(any(a.get('name')=='product' and a.get('value')==p['product'] for t,a in tags))
            requests=[a['data-set-request'] for t,a in tags if 'data-application-cta' in a]
            self.assertEqual(set(requests),{'TDS','Sample'})
            self.assertTrue(any(a.get('data-sitekey')==site.RECAPTCHA_SITE_KEY for t,a in tags))
            self.assertFalse(any(a.get('type')=='file' for t,a in tags))

    def test_vietnamese_content_includes_local_terms_labels_and_delivery_messages(self):
        html=app.render(vars(site),VI_PATH)
        for term in ['Cát Thạch Anh cho Gốm Sứ','cát thạch anh dùng trong sản xuất gốm sứ','bột thạch anh cho ngành gốm sứ','nguyên liệu sản xuất gạch men','nguyên liệu sản xuất gốm sứ','bột thạch anh nhập khẩu từ Ấn Độ']:
            self.assertIn(term.casefold(),html.casefold())
        for label in ['Chia sẻ yêu cầu kỹ thuật','Đề nghị mẫu đánh giá','Quốc gia / cảng đến','Kết nối với chúng tôi','Đối tác điều hành']:
            self.assertIn(label,html)
        for label in ['>Your name','>Request<','>Downloads<','>Managing Partner']:
            self.assertNotIn(label,html)
        self.assertIn('recaptcha/api.js?hl=vi',html)

    def test_new_pages_are_in_sitemap_and_publication_whitelist(self):
        import importlib.util
        spec=importlib.util.spec_from_file_location('application_build',ROOT/'scripts/build_site.py')
        build=importlib.util.module_from_spec(spec);spec.loader.exec_module(build)
        self.assertIn('applications',build.SITE_DIRS);self.assertIn('vi',build.SITE_DIRS)
        urls={n.text for n in ET.fromstring(site.render_sitemap()).findall('{*}url/{*}loc')}
        for path in PAGES:self.assertIn(site.BASE_URL+path,urls)

    def test_existing_product_and_guide_seo_is_preserved(self):
        routes=[('products/silica-sand/index.html',site.render_product_page(site.PRODUCTS_BY_SLUG['silica-sand'])),
                ('products/quartz-sand-for-ceramics/index.html',site.render_product_page(site.PRODUCTS_BY_SLUG['quartz-sand-for-ceramics']))]
        for slug in ['quartz-sand-supplier-india-vietnam-buyers-guide','silica-sand-exporter-from-india']:
            post=next(p for p in site.BLOGS if p['slug']==slug)
            routes.append(('blog/'+slug+'/index.html',site.render_blog_post_page(post)))
        for file,html in routes:
            before=subprocess.check_output(['git','show','HEAD:'+file],cwd=ROOT,text=True)
            # Website-wide SEO revisions supersede the earlier title/copy freeze.
            for pattern in [r'<link rel="canonical" href="(.*?)"']:
                self.assertEqual(re.search(pattern,before,re.S)[1],re.search(pattern,html,re.S)[1],file)
            self.assertIn('application-crosslink',html)

if __name__=='__main__':unittest.main()
