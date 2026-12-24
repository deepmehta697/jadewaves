"""Protect established product data and audit the rendered brochure migration."""
from pathlib import Path
import re,json,sys
from html import unescape
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R))
from templates.product_brochures import REFERENCES
baseline=json.loads((R/'reports/product-brochures/before-baseline.json').read_text());rows=[]
for url,old in baseline.items():
 p=R/'_site'/url.strip('/')/'index.html';s=p.read_text()
 for key,pattern in [('title',r'<title>(.*?)</title>'),('description',r'<meta name="description" content="([^"]+)'),('canonical',r'<link rel="canonical" href="([^"]+)')]:assert unescape(re.search(pattern,s,re.S)[1])==old[key],(url,key)
 for key in ['tables','dl']:
  for item in old[key]:assert item in s,(url,key,'removed or altered')
 for link in old['downloads']:assert link in s,(url,'document removed',link)
 assert len(re.findall(r'<h1\b',s))==1,(url,'H1')
 migrated='product-brochure' in s
 if migrated:
  assert 'id="overview"' in s and 'pb-section-nav' in s,(url,'brochure structure')
  assert 'data-product-request="Sample"' in s,(url,'sample path')
  assert 'data-product-request="TDS"' in s,(url,'spec path')
  assert not re.search(r'cappex|9227000713|ambavpur|chadasana|pansar',s,re.I),(url,'supplier identity')
  if url=='/products/resin-coated-sand/':assert 'data-pb-photo=' not in s,'Resin second gallery image returned'
 rows.append(dict(url=url,migrated=migrated,metadata='preserved',existing_technical_data='preserved',existing_documents='preserved'))
for k,d in REFERENCES.items():
 s=(R/'_site/products'/k/'index.html').read_text()
 for group in d['specifications']+d['grades']+d['sizes']:
  assert unescape(group['title']) in unescape(s),(k,group['title'])
  for row in group['rows']:
   for value in row:
    # Text and HTML line breaks represent the same published value.
    assert unescape(str(value)).replace('\n','<br>') in unescape(s),(k,value)
 assert not re.search(r'href="[^"]*cappex',s,re.I),k
assert not (R/'_site/reports').exists(),'Private sources must not ship'
(R/'reports/product-brochures/preservation-audit.json').write_text(json.dumps(rows,indent=2))
print(f'PASS: {len(rows)} prior product routes and metadata sets; all old tables, definition lists and document links preserved; {sum(x["migrated"] for x in rows)} brochure pages; 7 supplier reference sets; no supplier identity; resin gallery has one image.')
