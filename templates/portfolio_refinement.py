"""Second-pass presentation refinements. Never substitutes technical source data."""
from pathlib import Path
from html import escape,unescape
import json,re
ROOT=Path(__file__).resolve().parents[1]
MEDIA=json.loads((ROOT/'templates/refinement-media.json').read_text())

def responsive_images(html):
 lookup={'/assets/applications/ceramic-forming-sevres-application-reference-1200.webp':'ceramics','/assets/silica-sand-user-sample.jpg':'silica-sand','/assets/refinement/hero-1600.webp':'hero','/assets/refinement/glass-960.webp':'glass','/assets/refinement/ceramics-960.webp':'ceramics'}
 for key,a in MEDIA.items():
  lookup['/'+a['source'].lstrip('/')]=key
  for v in a['variants']:lookup[v['src']]=key
 def image(m):
  tag=m[0];src=re.search(r'\bsrc="([^"]*)',tag)
  if not src:return tag
  key=lookup.get('/'+src[1].lstrip('/'))
  if not key:return tag
  if key=='ceramics':
   alt='Các mẫu gạch ốp lát trưng bày với nhiều bề mặt hoàn thiện' if 'lang="vi"' in html else 'Large-format ceramic tile displays with varied surface finishes'
   tag=re.sub(r'alt="[^"]*"','alt="'+alt+'"',tag)
  a=MEDIA[key];vs=a['variants'];main='data-pb-main' in tag;hero='rw-hero-image' in tag
  for attr in ['src','srcset','sizes','width','height']:tag=re.sub(r'\s'+attr+r'="[^"]*"','',tag)
  best=vs[-1] if hero else vs[1]
  attrs=' src="'+best['src']+'" srcset="'+', '.join(v['src']+' '+str(v['width'])+'w' for v in vs)+'" sizes="'+('100vw' if hero else '(max-width:600px) 90vw,45vw')+'" width="'+str(a['width'])+'" height="'+str(a['height'])+'"'
  if main:attrs+=' data-pb-full="/assets/silica-sand-user-sample.jpg"'
  return tag[:-1]+attrs+'>'
 return re.sub(r'<img\b[^>]*>',image,html)

def compact_product(html):
 if 'class="pb-hero"' not in html or 'data-refined-product' in html:return html
 html=html.replace('class="pb-hero"','class="pb-hero" data-refined-product',1)
 # Advanced reference content remains in the DOM, including every original table.
 html=re.sub(r'(<details class="rw-technical-reference"[^>]*?) open',r'\1',html)
 html=html.replace('>Grade Selection</a>','>Grades &amp; Sizes</a>')
 # Long secondary sample tables are supplementary to the visible specification snapshot.
 def advanced(m):
  block=m[0];h=re.search(r'<h2>(.*?)</h2>',block,re.S)
  if not h or '<table' not in block or not any(word in unescape(h[1]).lower() for word in ['reference','technical specification']):return block
  title=h[1];block=block[:h.start()]+'<details class="rw-technical-reference"><summary>'+title+'</summary>'+block[h.end():]
  pos=block.rfind('</div>');return block[:pos]+'</details>'+block[pos:]
 html=re.sub(r'<section class="ml-section"><div class="ml-container"><h2>.*?</section>',advanced,html,flags=re.S)
 # Keep the 16 approved colour-coated uses without a second open application wall.
 def coated(m):
  block=m[0].replace('id="applications"','id="application-reference"',1)
  block=block.replace('<section','<details',1).replace('</section>','</details>')
  return block[:block.index('>')+1]+'<summary>Full application reference</summary>'+block[block.index('>')+1:]
 html=re.sub(r'<section class="coated-full-applications"[^>]*>.*?</section>',coated,html,flags=re.S)
 if 'id="application-reference"' in html:
  html=html.replace('<section class="ml-section ml-section--applications">','<section class="ml-section ml-section--applications" id="applications">',1)
 # Existing article grids have a side-heading layout suitable for text, not photos.
 def applications(m):
  block=m[0]
  return block.replace('class="ml-container ml-reading"','class="ml-container refined-application-grid"')
 html=re.sub(r'<section\b[^>]*class="[^"]*ml-section--applications[^\"]*"[^>]*>.*?</section>',applications,html,flags=re.S)
 return html

def refine(html,path):
 html=re.sub(r'<p class="contact-footnote">.*?</p>','',html,flags=re.S)
 html=responsive_images(html)
 html=compact_product(html)
 # The complete name is part of the brand; a header tagline repeats the hero.
 html=re.sub(r'(<span class="brand-lockup"><strong>Jade Waves Enterprise</strong>)<em>.*?</em>',r'\1',html)
 # Mobile navigation keeps the six divisions and applications reachable directly.
 from templates import six_divisions as tax
 mobile='<details class="mobile-nav-group"><summary>Products</summary><a href="/products/">View All Products</a><a href="/products/#search-products">Search Products</a>'+''.join('<a href="'+tax.category_url(k)+'">'+escape(n)+'</a>' for k,n,*_ in tax.CATEGORIES)+'</details>'
 html=re.sub(r'(<nav class="mobile-menu__links"[^>]*>)\s*<a href="/products/">Products</a>',lambda m:m[1]+mobile,html)
 html=html.replace('<a href="/blog/">Buyer notes</a>','<a href="/blog/">Industrial Resources &amp; Buyer Guides</a>')
 if path.startswith('/blog/'):
  html=html.replace('Industrial mineral buyer guides.','Industrial Resources &amp; Buyer Guides.').replace('Practical guides for import teams reviewing mineral grades, technical references, and export requirements.','Practical resources for reviewing industrial materials, technical references and procurement requirements.')
 # Avoid consecutive duplicated enquiry headings on existing industry templates.
 if path.startswith('/industries/'):
  html=html.replace('<h2>Let&#x27;s start a conversation.</h2><div class="ml-container"','<div class="ml-container"')
 return re.sub(r'(?m)^[ \t]+$','',html)
