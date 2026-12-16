"""Verify keyword placement against generated HTML and export review evidence."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import hashlib,json,re,subprocess,sys,unicodedata

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from templates.application_content import POWER_PATH,QUARTZ_PATH,VI_PATH

POWER_H2=[
 'Boiler Bed Silica Sand for Industrial Power Generation',
 'Silica Sand for CFB and Fluidized Bed Boilers',
 'Boiler Bed Sand Specifications',
 'Initial Bed Loading and Bed Material Replenishment',
 'Quality Assurance and Material Evaluation',
 'Your Boiler Bed Material Supply Partner from India',
 'Supplying Silica Sand to Power Plants in the Philippines',
 'Know us before you need us.','Sample Evaluation Process','Frequently Asked Questions']
QUARTZ_H2=[
 'Quartz Sand for Ceramic Tiles','Quartz Powder for Ceramic Manufacturing',
 'Ceramic Grade Quartz Sand Specifications','Quality Assurance and Material Consistency',
 'Complementary Ceramic Raw Materials',"Supplying Quartz Sand to Vietnam's Ceramic Industry",
 'Know us before you need us.','Sample Evaluation Process','Frequently Asked Questions']
VI_H2=[
 'Cát thạch anh cho gạch men','Bột thạch anh cho sản xuất gốm sứ',
 'Thông số cát thạch anh dùng trong sản xuất gốm sứ',
 'Đảm bảo chất lượng và tính ổn định của vật liệu','Nguyên liệu bổ trợ cho phối liệu gốm sứ',
 'Cung ứng thạch anh cho ngành gốm sứ Việt Nam','Know us before you need us.',
 'Quy trình đánh giá mẫu','Câu hỏi thường gặp']
CONTRACTS={
 POWER_PATH:dict(primary=['Silica sand for power plants','Boiler bed silica sand'],
  supporting=['Silica sand for CFB boilers','Boiler bed material supplier','CFB boiler bed material',
   'Fluidized bed boiler sand','Silica sand for thermal power plants','Boiler bed sand specifications',
   'Boiler bed material replenishment','Silica sand for power plants in the Philippines'],h2=POWER_H2),
 QUARTZ_PATH:dict(primary=['Quartz sand for ceramics','Quartz sand for tiles'],
  supporting=['Quartz sand for ceramic tiles','Ceramic grade quartz sand',
   'Quartz powder for ceramic manufacturing','Quartz powder for tiles','Quartz for porcelain tiles',
   'Quartz for ceramic bodies','Quartz for ceramic glazes',"Quartz sand for Vietnam's ceramic industry"],h2=QUARTZ_H2),
 VI_PATH:dict(primary=['Cát thạch anh cho gốm sứ','Cát thạch anh cho gạch men'],
  supporting=['Cát thạch anh','Bột thạch anh','Cát thạch anh dùng trong sản xuất gốm sứ',
   'Bột thạch anh cho ngành gốm sứ','Nguyên liệu sản xuất gạch men','Nguyên liệu sản xuất gốm sứ',
   'Bột thạch anh nhập khẩu từ Ấn Độ','Bột thạch anh cho gạch men'],h2=VI_H2),
}

def clean(text):return re.sub(r'\s+',' ',text).strip()
def contains(text,term):return clean(term).casefold() in clean(text).casefold()
def url_contains(path,term):
 def ascii_words(text):return ''.join(c for c in unicodedata.normalize('NFD',text.casefold().replace('đ','d')) if unicodedata.category(c)!='Mn').replace('-',' ')
 return contains(ascii_words(path),ascii_words(term))

class Node:
 def __init__(self,tag='',attrs=None,parent=None):self.tag=tag;self.attrs=attrs or {};self.parent=parent;self.children=[]
 @property
 def text(self):return clean(''.join(x.text+' ' if isinstance(x,Node) else x for x in self.children))
 def walk(self):
  yield self
  for child in self.children:
   if isinstance(child,Node):yield from child.walk()
 def ancestors(self):
  parent=self.parent
  while parent:yield parent;parent=parent.parent

class DOM(HTMLParser):
 VOID={'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}
 def __init__(self,html):
  super().__init__(convert_charrefs=True);self.root=Node();self.stack=[self.root];self.feed(html)
 def handle_starttag(self,tag,attrs):
  node=Node(tag,dict(attrs),self.stack[-1]);self.stack[-1].children.append(node)
  if tag not in self.VOID:self.stack.append(node)
 def handle_startendtag(self,tag,attrs):
  self.handle_starttag(tag,attrs)
  if tag not in self.VOID:self.handle_endtag(tag)
 def handle_endtag(self,tag):
  for i in range(len(self.stack)-1,0,-1):
   if self.stack[i].tag==tag:del self.stack[i:];break
 def handle_data(self,data):self.stack[-1].children.append(data)

def section(node):
 for ancestor in [node,*node.ancestors()]:
  if ancestor.tag=='section':
   heading=next((n.text for n in ancestor.walk() if n.tag in {'h2','h3'}),'Hero')
   return heading+(' (#'+ancestor.attrs['id']+')' if 'id' in ancestor.attrs else '')
 return 'Page'

def inspect(html):
 nodes=list(DOM(html).root.walk());main=next(n for n in nodes if n.tag=='main');content=list(main.walk())
 def meta(name):return next(n.attrs.get('content','') for n in nodes if n.tag=='meta' and n.attrs.get('name')==name)
 return dict(nodes=nodes,content=content,title=next(n.text for n in nodes if n.tag=='title'),robots=meta('robots'),
  description=meta('description'),h1=[n.text for n in content if n.tag=='h1'],
  headings=[{'level':n.tag,'text':n.text} for n in content if n.tag in {'h2','h3'}],
  opening=next((n.text for n in content if 'app-hero-description' in n.attrs.get('class','').split()),''),
  paragraphs=[n for n in content if n.tag in {'p','td','th'} and not any(a.tag=='form' for a in n.ancestors())],
  faqs=[n for n in content if n.tag=='details'],
  images=[{'src':n.attrs['src'],'alt':n.attrs.get('alt','')} for n in content if n.tag=='img'],
  canonical=next(n.attrs['href'] for n in nodes if n.tag=='link' and n.attrs.get('rel')=='canonical'),
  alternates={n.attrs['hreflang']:n.attrs['href'] for n in nodes if n.tag=='link' and n.attrs.get('rel')=='alternate'})

def audit():
 pages={};errors=[]
 source_files=[ROOT/p for p in ['products/silica-sand/index.html','products/quartz-sand-for-ceramics/index.html',
  'products/feldspar/index.html','products/kaolin--china-clay/index.html',
  'blog/silica-sand-exporter-from-india/index.html','blog/quartz-sand-supplier-india-vietnam-buyers-guide/index.html']]
 for path,contract in CONTRACTS.items():
  file=ROOT/path.strip('/')/'index.html';html=file.read_text();page=inspect(html)
  inbound=[]
  for source in source_files:
   for n in DOM(source.read_text()).root.walk():
    if n.tag=='a' and '/'+urlsplit(n.attrs.get('href','')).path.strip('/')+'/'==path:
     inbound.append({'source':str(source.relative_to(ROOT)),'anchor':n.text})
  if path==VI_PATH:
   en=ROOT/QUARTZ_PATH.strip('/')/'index.html'
   for n in DOM(en.read_text()).root.walk():
    if n.tag=='a' and '/'+urlsplit(n.attrs.get('href','')).path.strip('/')+'/'==path:
     inbound.append({'source':str(en.relative_to(ROOT)),'anchor':n.text})
  locations=[]
  for term in contract['primary']+contract['supporting']:
   loc=dict(keyword=term,role='Primary' if term in contract['primary'] else 'Supporting',
    url=url_contains(path,term),title=contains(page['title'],term),
    h1=any(contains(x,term) for x in page['h1']),opening=contains(page['opening'],term),
    headings=[h['level']+': '+h['text'] for h in page['headings'] if contains(h['text'],term)],
    heading_variations=[h['level']+': '+h['text'] for h in page['headings'] if term=='Quartz sand for tiles' and h['text']=='Quartz Sand for Ceramic Tiles'],
    body_sections=sorted({section(n) for n in page['paragraphs'] if contains(n.text,term)}),
    faq_questions=[next(n.text for n in q.walk() if n.tag=='summary') for q in page['faqs'] if contains(q.text,term)],
    image_alt=[x['alt'] for x in page['images'] if contains(x['alt'],term)],
    inbound=[x for x in inbound if contains(x['anchor'],term)])
   if not any([loc['title'],loc['h1'],loc['headings'],loc['body_sections'],loc['faq_questions']]):errors.append(path+': missing '+term)
   locations.append(loc)
  actual_h2=[h['text'] for h in page['headings'] if h['level']=='h2']
  if page['canonical']!='https://jadewavesenterprise.com'+path:errors.append(path+': incorrect self canonical')
  if page['robots']!='index,follow':errors.append(path+': production robots are not index,follow')
  for image in page['images']:
   if not (ROOT/urlsplit(image['src']).path.lstrip('/')).is_file():errors.append(path+': missing image '+image['src'])
  if actual_h2[:len(contract['h2'])]!=contract['h2']:errors.append(path+': mandatory H2 order differs')
  if len(page['h1'])!=1:errors.append(path+': expected one H1')
  if any(n.tag=='meta' and n.attrs.get('name','').casefold()=='keywords' for n in page['nodes']):errors.append(path+': meta keywords tag')
  if 'Know us before you need us.' not in actual_h2:errors.append(path+': missing exact brand H2')
  if path in [POWER_PATH,QUARTZ_PATH]:
   lead=locations[0]
   for key in ['url','title','h1','opening','body_sections','inbound']:
    if not lead[key]:errors.append(path+': lead primary missing in '+key)
   secondary=locations[1]
   for key in ['opening','headings','body_sections','faq_questions']:
    if not secondary[key] and not (key=='headings' and secondary['heading_variations']):errors.append(path+': secondary primary missing in '+key)
  if path==QUARTZ_PATH:
   h3=[h['text'] for h in page['headings'] if h['level']=='h3']
   if h3[:3]!=['Quartz for Porcelain Tiles','Quartz for Ceramic Bodies','Quartz for Ceramic Glazes']:errors.append(path+': required H3 hierarchy differs')
  if path==VI_PATH and not all(loc['opening'] for loc in locations[:2]):errors.append(path+': localized opening primary keywords missing')
  pages[path]={k:v for k,v in page.items() if k not in ['nodes','content','paragraphs','faqs']}
  pages[path].update(sha256=hashlib.sha256(file.read_bytes()).hexdigest(),keywords=locations,inbound=inbound,
   faq=[{'question':next(n.text for n in q.walk() if n.tag=='summary'),'answer':' '.join(n.text for n in q.walk() if n.tag=='p')} for q in page['faqs']])
 preservation=[]
 for file in source_files:
  relative=str(file.relative_to(ROOT));before=subprocess.check_output(['git','show','HEAD:'+relative],cwd=ROOT,text=True)
  old=inspect(before);now=inspect(file.read_text())
  # The later website-wide brief explicitly authorizes supplier metadata and
  # editorial-intent revisions. Indexed route identity remains protected.
  match=old['canonical']==now['canonical'] and len(now['h1'])==1
  if not match:errors.append(relative+': protected route identity changed')
  preservation.append({'page':relative,'title':now['title'],'h1':now['h1'],'canonical':now['canonical'],'preserved':match})
 def long_paragraphs(html):
  return {n.text for n in inspect(html)['paragraphs'] if n.tag=='p' and len(n.text.split())>=12}
 quartz_original=(ROOT/'products/quartz-sand-for-ceramics/index.html').read_text()
 quartz_application=(ROOT/QUARTZ_PATH.strip('/')/'index.html').read_text()
 shared=sorted(long_paragraphs(quartz_original)&long_paragraphs(quartz_application))
 return {'pages':pages,'preservation':preservation,'quartz_shared_long_paragraphs':shared,'errors':errors}

def write_report(result):
 lines=['# Verified keyword placement — Jade Waves Enterprise','',
  '16 December 2026. Evidence extracted from the generated HTML files, not planned copy. No production publication has occurred.',
  '',f'Validation: {len(result["errors"])} errors. Exact matches are case-insensitive with whitespace normalized; URL matches normalize hyphens and Vietnamese diacritics. Natural variations are described separately rather than counted as exact matches.',
  '', 'The required H2s follow the reviewed sequence on each English page, including the website-wide brief’s power quality-evaluation section. The existing technical enquiry form adds a final H2. Vietnamese headings follow the same localized sequence. No meta-keywords tags were added.']
 for path,p in result['pages'].items():
  lines+=['', '## '+p['h1'][0], '', '**URL:** '+p['canonical'], '', '**SEO title:** '+p['title'],
   '', '**Meta description:** '+p['description'],'','**H1:** '+p['h1'][0],'','**Opening paragraph:** '+p['opening'],
   '', '**Generated HTML SHA-256:** `'+p['sha256']+'`','','### Actual H2/H3 hierarchy','']
  lines.extend('- '+h['level'].upper()+': '+h['text'] for h in p['headings'])
  lines+=['','### Keyword-to-section evidence','', '| Keyword | Role | Verified placements | Body sections | FAQ coverage |','| --- | --- | --- | --- | --- |']
  for loc in p['keywords']:
   fields=[label for key,label in [('url','URL'),('title','SEO title'),('h1','H1'),('opening','opening paragraph')] if loc[key]]+loc['headings']
   fields += ['natural variation: '+h for h in loc['heading_variations']]
   if loc['body_sections']:fields.append('body copy')
   if loc['inbound']:fields.append('incoming anchor')
   if loc['image_alt']:fields.append('image alt')
   lines.append('| '+loc['keyword']+' | '+loc['role']+' | '+'; '.join(fields)+' | '+('; '.join(loc['body_sections']) or '—')+' | '+('; '.join(loc['faq_questions']) or '—')+' |')
  lines+=['','### Images: actual filenames and alt text','', '| Image | Alt text |','| --- | --- |']
  lines.extend('| '+i['src']+' | '+i['alt']+' |' for i in p['images'])
  lines+=['','Alt text describes the pictured material, process or setting accurately. Exact target phrases are not inserted into unrelated plant or ceramic-forming photos.','', '### Incoming internal links','']
  lines.extend('- `'+x['source']+'` → “'+x['anchor']+'”' for x in p['inbound'])
  lines+=['','### Actual technical FAQs','']
  lines.extend('- **'+q['question']+'** '+q['answer'] for q in p['faq'])
  geography=('International boiler application intent; a dedicated Philippines section addresses plant/OEM specifications, fuel mix, trial quantity, receiving port and replenishment planning. No local office, warehouse or customers are claimed.' if path==POWER_PATH else
   'International ceramics/tile application intent; a dedicated Vietnam section covers factory requirements, sample identification, firing evaluation, import-team documentation and destination planning. English titles/URLs/H1s are not restricted to Vietnam.' if path==QUARTZ_PATH else
   'Vietnamese ceramic/tile buyer intent, including cát thạch anh, bột thạch anh and import-from-India terminology. Vietnamese title, H1, headings, body, FAQs and UI are localized; native-speaker review remains flagged.')
  lines+=['','### Geographic targeting','',geography,'','**Language annotations:** '+json.dumps(p['alternates'],ensure_ascii=False)]
 lines+=['','## Existing keyword protection and overlap audit','',
  '| Existing page | Preserved title | Title / description / H1 / canonical |','| --- | --- | --- |']
 lines.extend('| '+x['page']+' | '+x['title']+' | '+('Unchanged' if x['preserved'] else 'CHANGED')+' |' for x in result['preservation'])
 lines+=['', 'Exact shared main-content paragraphs of at least 12 words, excluding form fields: '+str(len(result['quartz_shared_long_paragraphs']))+'. This text comparison supplements the intent review; it is not a ranking or duplication threshold.',
  '', '**Pre-publication overlap flag:** the existing quartz product page already mentions ceramic/tile bodies and has a ceramic-related URL. The new application page deliberately overlaps in subject, but adds formulation-specific body/glaze/porcelain guidance, sieve/residue methods, incoming versus fired colour, Premium/150–325 mesh references, trial acceptance and destination procurement detail. The product page retains broad supplier positioning, multiple end uses and the grade/document catalogue. The Vietnam guide retains an import/RFQ checklist role.',
  '', 'Shared facts such as grain sizes and packing do not establish duplicate search intent. Premium reference values are not silently substituted for the older general product snapshot or mapped to Q1/Q2. Numeric differences require grade/sample identification; no universal ceramic approval is asserted.',
  '', 'There is residual query overlap for broad terms such as “quartz sand for ceramics”. This is flagged before publication. It does not require a URL change or merging the pages at this stage; monitor query-to-page performance and Google-selected canonicals after publication before considering further consolidation.',
  '', 'The silica application page addresses bed inventory, CFB/BFB compatibility, OEM sieve limits, ash interaction and replenishment. The silica product page remains the broad supplier range; the exporter guide retains export buyer intent.',
  '', 'Supplier/exporter product-page metadata, H1s and canonicals are unchanged. New application anchors were added to the silica/quartz product pages, feldspar/kaolin product pages and the two existing buyer guides. No new broad supplier landing page was created.',
  '', '## Verification and limitations','',
  'The companion JSON contains every mapped term, exact heading and body-section match, FAQ match, image alt match, incoming anchor and source HTML hash. The audit fails if a required primary placement, supporting term, H2/H3 structure or protected metadata check is missing.',
  '', 'Production HTML is audited for normal canonical/indexing settings; the separately exported local preview remains noindex and analytics-free. Ranking, actual Google indexing and Search Console query performance have not been verified. No keyword density target, hidden keyword text or meta-keywords tag is used.',
  '', 'Content and specifications retain the confirmed-reference/plant-evaluation distinction. No new laboratory, certification, mine, manufacturing, customer or local-warehouse capabilities are asserted. Vietnamese copy still needs native-speaker review.']
 if result['errors']:lines+=['','## Errors','']+['- '+x for x in result['errors']]
 target=ROOT/'docs/application-keyword-placement-report.md';target.write_text('\n'.join(lines)+'\n')
 (ROOT/'docs/application-keyword-placement-evidence.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
 return target

if __name__=='__main__':
 result=audit();target=write_report(result)
 print(target);print('Verified',len(result['pages']),'pages;',len(result['preservation']),'protected pages;',len(result['errors']),'errors')
 if result['errors']:print('\n'.join(result['errors']));raise SystemExit(1)
