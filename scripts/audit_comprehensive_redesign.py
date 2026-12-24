"""Compare final generated HTML with the captured production baseline."""
from pathlib import Path
from html import unescape
import json,re,xml.etree.ElementTree as E,collections,subprocess
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'reports/comprehensive-redesign';baseline=json.loads((OUT/'baseline.json').read_text())
def plain(s):return re.sub(r'\s+',' ',unescape(re.sub('<[^>]*>',' ',s))).strip()
def extract(s,p):
 m=re.search(p,s,re.S);return m[1] if m else ''
rows=[];images=[];failures=[]
for old in baseline:
 path=old['path'];f=ROOT/path.strip('/')/'index.html'
 if not f.is_file():failures.append(path+' missing');continue
 s=f.read_text();main=extract(s,r'<main\b[^>]*>(.*?)</main>');findings=[]
 if path.startswith('/products/') and path not in ['/products/','/products/steel/','/products/hdpe-pipes-fittings/']:
  for label,pattern in [('title',r'<title>(.*?)</title>'),('description',r'<meta name="description" content="([^"]*)'),('canonical',r'<link rel="canonical" href="([^"]*)')]:
   if old[label]!=extract(s,pattern):failures.append(path+' changed '+label)
 if len(re.findall('<h1\\b',s))!=1:failures.append(path+' H1 count')
 # All original pre-existing product tables and definition lists survive unchanged.
 for group,pattern in [('tables',r'<table\b.*?</table>'),('definitions',r'<dl\b.*?</dl>')]:
  if path.startswith('/products/') and path!='/products/steel-shots/':
   new=collections.Counter(re.findall(pattern,s,re.S));previous=collections.Counter(old[group])
   if not all(new[k]>=n for k,n in previous.items()):failures.append(path+' lost technical '+group)
 # The only approved source change is Steel Shots: web values only and sorted sizes.
 if path=='/products/steel-shots/':
  if 'Parameter-sheet reference' in s or '>4.5 g/cm' in s:failures.append('Steel Shots parameter-sheet data remains')
 if path in ['/privacy-policy/','/terms-disclaimer/']:
  original=subprocess.check_output(['git','show','0f6a147:'+str(f.relative_to(ROOT))],cwd=ROOT,text=True)
  if plain(extract(original,r'<main\b[^>]*>(.*?)</main>'))!=plain(main):failures.append(path+' changed legal meaning/text')
 if 'From specification to vessel.' in main and path.startswith('/products/'):findings.append('legacy process still present')
 if path=='/products/':findings.append('category-first; one dynamic result region; no-script index retained')
 appsections=re.findall(r'<section\b[^>]*class="[^"]*(?:ml-section--applications|coated-sand-applications)[^"]*"[^>]*>.*?</section>',main,re.S)
 appsections+=re.findall(r'<section class="pb-section [^"]*" id="applications">.*?</section>',main,re.S)
 for block in appsections:
  for article in re.findall(r'<article\b[^>]*>.*?</article>',block,re.S):
   title=plain(extract(article,r'<h3\b[^>]*>(.*?)</h3>'));pics=re.findall(r'<img\b[^>]*src="([^"]+)"',article)
   if title:images.append(dict(path=path,application=title,images=pics,resolution='Relevant application photograph' if pics else 'Text retained: no sufficiently accurate approved process photograph available; do not use an unrelated substitute.'))
 rows.append(dict(path=path,title=extract(s,r'<title>(.*?)</title>'),canonical=extract(s,r'<link rel="canonical" href="([^"]*)'),h1=plain(extract(s,r'<h1\b[^>]*>(.*?)</h1>')),main_sections=len(re.findall('<section\\b',main)),main_words=len(plain(main).split()),bytes=len(s.encode()),before_bytes=old['bytes'],forms=len(re.findall('data-inquiry-form',main)),findings=findings))
(OUT/'page-by-page-audit.json').write_text(json.dumps(rows,indent=2));(OUT/'application-imagery-audit.json').write_text(json.dumps(images,indent=2));(OUT/'preservation.json').write_text(json.dumps({'failures':failures,'preserved_routes':len(rows),'new_routes':['/industries/'],'exception':'Steel Shots parameter-sheet columns removed at user direction; web data retained; size order corrected.'},indent=2))
print('Routes preserved:',len(rows),'Application subsections:',len(images),'with images:',sum(bool(x['images']) for x in images),'documented text-only:',sum(not x['images'] for x in images));print('FAILURES:',failures)
if failures:raise SystemExit(1)
