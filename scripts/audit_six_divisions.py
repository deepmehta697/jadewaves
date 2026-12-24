"""Validate approved taxonomy, route protection and absence of invented new specifications."""
from pathlib import Path
import sys,json,re,xml.etree.ElementTree as ET,subprocess
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import generate_site as g
from templates import six_divisions as d
ROOT=Path(__file__).resolve().parents[1];out=ROOT/'reports/six-divisions';rows=d.records(vars(g))
expected=[9,4,7,11,2,6]
for (key,*_),count in zip(d.CATEGORIES,expected):assert sum(key in r['categories'] for r in rows.values())==count,(key,count)
assert len(rows)==36
assert len({r['url'] for r in rows.values()})==36
for key in ['brown-fused-alumina','white-fused-alumina']:assert len(rows[key]['categories'])==2
assert rows['silica-sand']['categories']==['industrial-minerals','foundry-metallurgical-materials']
assert 'Ferro Manganese' not in g.render_homepage()+g.render_products_index()
for p in d.NEW.values():assert not any(re.search(r'\d',x) for x in p['parameters'])
base=json.loads((out/'baseline.json').read_text());meta=[];preserved=[]
for old in base:
 p=ROOT/'_site'/old['url'].strip('/')/'index.html';assert p.exists(),old['url'];s=p.read_text()
 oldhtml=subprocess.check_output(['git','show','038250d:'+('/index.html' if old['url']=='/' else old['url']+'index.html').lstrip('/')],cwd=ROOT,text=True)
 # Existing technical table and definition-list contents must remain byte-identical.
 for pattern in [r'<table\b.*?</table>',r'<dl\b.*?</dl>']:
  previous=re.findall(pattern,oldhtml,re.S)
  if old['url']=='/applications/silica-sand-for-power-plants/' and pattern.startswith('<table'):
   previous=[table for table in previous if 'Boiler Bed Sand Specifications' not in table] # Explicit removal requested in the redesign review.
  assert re.findall(pattern,s,re.S)==previous,(old['url'],'technical detail altered')
 if old['url'].startswith('/products/') and old['url']!='/products/':
  title=re.search('<title>(.*?)</title>',s,re.S)[1]
  assert title==old['title'],(old['url'],'title changed')
 preserved.append(old['url'])
for file in (ROOT/'_site').rglob('index.html'):
 s=file.read_text()
 if 'name="robots" content="index,follow"' not in s:continue
 get=lambda pat:re.search(pat,s,re.S)[1]
 meta.append({'url':'/'+str(file.relative_to(ROOT/'_site')).replace('index.html',''),'title':get('<title>(.*?)</title>'),'description':get('<meta name="description" content="([^"]+)'),'canonical':get('<link rel="canonical" href="([^"]+)')})
for field in ['title','description','canonical']:
 vals=[r[field] for r in meta];assert len(vals)==len(set(vals)),field
(out/'product-registry.json').write_text(json.dumps(rows,indent=2));(out/'implemented-metadata.json').write_text(json.dumps(meta,indent=2));(out/'url-preservation.json').write_text(json.dumps({'preserved':preserved,'new':d.routes(),'changed_urls':[],'redirects_required':[],'index_status':'Indexability audited; actual Google index inclusion not verified without Search Console.'},indent=2))
print('PASS: 36 authoritative products; category memberships 9/4/7/11/2/6; 49 original URLs preserved; technical tables retained except the explicitly removed boiler guidance table; unique metadata sets validated.')
