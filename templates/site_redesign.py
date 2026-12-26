"""Cohesive industrial website preview. Product facts remain in existing records."""
from html import escape as e, unescape
from pathlib import Path
from urllib.parse import quote
import json,re
from templates import six_divisions as tax, catalogue_cards as cards
ROOT=Path(__file__).resolve().parents[1]

# Existing photographs; approval/rights are tracked separately in the review inventory.
DIVISION_PHOTOS={
 'industrial-minerals':('/assets/catalogue-cards/quartz-sand-grits-powder-960.webp','Mineral samples arranged by grain size'),
 'foundry-metallurgical-materials':('/assets/catalogue-cards/resin-coated-sand-960.webp','Resin-coated foundry sand grains'),
 'abrasives-surface-preparation':('/assets/catalogue-cards/steel-shots-960.webp','Spherical steel shot abrasive media'),
 'steel':('/assets/steel/steel-angles-beams-channels.png','Steel angles, beams and channels product illustration'),
 'piping-systems':('/assets/product-ranges/hdpe-pipes.webp','Black HDPE pipes with blue stripes'),
 'surface-landscape-aggregates':('/assets/catalogue-cards/marble-chips-960.webp','White marble aggregate chips')}
INDUSTRY_PHOTOS={
 'Foundry & Casting':('/assets/divisions/foundry-metal-pouring-reference.jpg','Metal pouring into foundry moulds, representative process'),
 'Ceramics & Sanitaryware':('/assets/refinement/ceramics-960.webp','Ceramic tile production equipment and kiln loading racks'),
 'Steel & Metal Processing':('/assets/product-brochures/steel-descaling.webp','Steel plate moving through a descaling line'),
 'Abrasive Blasting & Surface Preparation':('/assets/refinement/industry-abrasive-blasting-960.webp','Operator in protective blasting gear cleaning a steel component'),
 'Power Plants':('/assets/applications/power-plant-boiler-application-reference-1200.webp','Biomass power plant, representative application'),
 'Piping Applications':DIVISION_PHOTOS['piping-systems'],
 'Glass Manufacturing':('/assets/refinement/glass-960.webp','Robotic sheet-glass handling on a commercial float-glass production line'),
 'Shipbuilding & Ship Repair':('/assets/refinement/industry-ship-repair-960.webp','Commercial ship undergoing hull restoration in dry dock'),
 'Construction & Infrastructure':('/assets/refinement/industry-construction-infrastructure-960.webp','Steel bridge structure and concrete deck panels during construction'),
 'Water Treatment':('/assets/applications/uses/filtration-application.jpg','Filtration beds in a water treatment plant'),
 'Decorative Flooring & Landscaping':('/assets/applications/uses/terrazzo-application.jpg','Polished terrazzo flooring'),
 'Artificial Turf & Sports Surfaces':('/assets/applications/artificial-turf-reference.jpg','Artificial turf sports surface, representative application'),
 'Solar Project Infrastructure':('/assets/applications/uses/solar-application.jpg','Photovoltaic mounting and support structures')}

def photo(src,alt,cls='',eager=False):
 return '<img class="'+cls+'" src="'+src+'" alt="'+e(alt)+'" width="1200" height="800" '+('fetchpriority="high"' if eager else 'loading="lazy"')+' decoding="async">'
def section(id,title,body,cls=''):
 return '<section class="rw-section '+cls+'" id="'+id+'"><div class="ml-container">'+('<h2>'+title+'</h2>' if title else '')+body+'</div></section>'
def textlink(href,label):return '<a class="rw-text-link" href="'+href+'">'+e(label)+' <span aria-hidden="true">↗</span></a>'
def division_tiles(g):
 return '<div class="rw-division-grid">'+''.join('<a class="rw-division" href="'+tax.category_url(key)+'">'+photo(*DIVISION_PHOTOS[key])+'<h3>'+e(name)+' <span aria-hidden="true">↗</span></h3></a>' for key,name,*_ in tax.CATEGORIES)+'</div>'
def industry_url(name):
 return {'Foundry & Casting':'/industries/foundry-casting/','Abrasive Blasting & Surface Preparation':'/industries/abrasive-blasting-surface-preparation/','Ceramics & Sanitaryware':'/applications/quartz-sand-for-ceramics-and-tiles/','Glass Manufacturing':'/industries/glass-manufacturing/','Power Plants':'/applications/silica-sand-for-power-plants/','Solar Project Infrastructure':'/products/steel/'}.get(name,'/products/?application='+quote(name)+'#product-directory')
def industry_tiles(names):
 return '<div class="rw-industry-grid">'+''.join('<a class="rw-industry" href="'+industry_url(n)+'">'+photo(*INDUSTRY_PHOTOS[n])+'<h3>'+e(n)+' <span aria-hidden="true">↗</span></h3></a>' for n in names)+'</div>'
def credits():
 return ''
def home(renderer):
 from templates import homepage
 g=vars(renderer.site)
 hero='''<section class="rw-hero" aria-labelledby="page-heading">'''+photo('/assets/refinement/hero-1600.webp','Bulk bags prepared for industrial material handling',cls='rw-hero-image',eager=True)+'''<div class="rw-hero-shade"></div><div class="ml-container rw-hero-content"><p class="rw-kicker">Jade Waves Enterprise</p><h1 id="page-heading">Know us before<br>you need us.</h1><p><strong>Your industrial supply partner from India.</strong><br>From raw materials and manufacturing consumables to finished industrial products.</p><div class="rw-actions"><a class="button button--light" href="/products/">Explore Products ↗</a><a class="button rw-ghost" href="#supplier-qualification">Evaluate Our Products ↗</a></div></div><p class="rw-hero-caption">Representative foundry application</p></section>'''
 portfolio=section('product-ranges','Materials for the work ahead.','<div class="rw-section-intro"><p>An international industrial supply partner specializing in raw materials, manufacturing consumables and industrial products from India.</p>'+textlink('/products/','Explore the portfolio')+'</div>'+division_tiles(g),'rw-portfolio')
 industry=section('industries','Across industries. Into your process.',industry_tiles([tax.INDUSTRIES[i] for i in [2,1,0,3,4,6]])+'<div class="rw-section-end">'+textlink('/industries/','Explore All Industries')+'</div>'+credits())
 pillars=[('Evaluate Before Ordering','Review representative samples and technical compatibility before commercial purchasing.'),('Specification-Led Sourcing','Align the material grade and technical requirements with your application.'),('Quality Assurance','Discuss relevant testing, documentation and inspection arrangements.'),('Export Execution','Coordinate packing, documentation and shipment arrangements.')]
 advantage=section('advantage','More than material supply.','<div class="rw-pillars">'+''.join('<div><h3>'+h+'</h3><p>'+p+'</p></div>' for h,p in pillars)+'</div>','rw-advantage')
 steps=[('Share Your Requirements','Start with your application and the outcome you need.'),('Identify the Right Material','Review suitable products, grades and technical references.'),('Evaluate Our Samples','Discuss sample availability and assess material compatibility.'),('Qualify Jade Waves as a Potential Supplier','Establish an evaluated alternative before your next requirement.')]
 process=section('process','A relationship before a requirement.','<span id="building-supply-relationships"></span><span id="project-second-source"></span><p class="rw-lead">You do not need an immediate RFQ or purchase commitment to begin evaluating Jade Waves.</p><ol class="rw-process">'+''.join('<li><span class="rw-step-number" aria-hidden="true">'+str(i).zfill(2)+'</span><h3>'+h+'</h3><p>'+p+'</p></li>' for i,(h,p) in enumerate(steps,1))+'</ol><div class="rw-section-end">'+textlink('#supplier-qualification','Begin Your Product Evaluation')+'</div>')
 operations=section('dispatch-footage','','<div class="rw-editorial">'+photo('/assets/responsive/container-loading-wide-055087-960.webp','Actual bagged cargo prepared for container dispatch')+'<div><p class="rw-kicker">Operations</p><h2>The details behind<br>every dispatch.</h2><p>From packing to container loading, review the practical side of moving materials from India.</p>'+textlink('/operations/','See packing & dispatch')+'<a class="rw-secondary-link" href="/assets/dispatch/dispatch-loading.mp4">Watch loading footage ↗</a></div></div>')
 personal=section('personal-note','','<div class="rw-editorial rw-personal">'+photo('/assets/responsive/deep-mehta-ceo-ccde70-480.webp','Deep Mehta, Managing Partner, Jade Waves Enterprise')+'''<div><p class="rw-kicker">A personal note</p><blockquote>“I'd rather earn your confidence today than compete for your attention tomorrow.”</blockquote><p>A supply relationship should begin long before an immediate purchasing requirement. Get to know our products and establish technical compatibility before your next requirement arises.</p><p class="rw-signature">Deep Mehta <span>Managing Partner, Jade Waves Enterprise</span></p>'''+textlink('/meet-deep/','A Personal Note from Deep')+'</div></div>')
 content=hero+portfolio+industry+advantage+process+operations+personal+renderer.market_strip()+homepage.qualification_form(renderer.site)
 return renderer.document('Industrial Materials & Products Supplier India','/',content,seo_title='Industrial Materials & Products Supplier India | Jade Waves',description='Industrial materials, manufacturing consumables and industrial products from India. Explore six product divisions, technical evaluation and export supply with Jade Waves.')

def directory(renderer):
 from templates.product_ranges import entries
 g=vars(renderer.site);rows=tax.records(g);index=[]
 for p in rows.values():
  ep=cards.enrich(g,p);index.append(dict(id=p['id'],name=p['name'],href=p['url'],image=ep['image'],alt=ep['image_alt'],detail=' / '.join(next(c[1] for c in tax.CATEGORIES if c[0]==k) for k in p['categories']),categories=p['categories'],industries=p['industries'],keywords=' '.join([*p['aliases'],*p['industries'],p['id']]),description=ep['catalogue_description'].split('. ')[0]+('.' if not ep['catalogue_description'].split('. ')[0].endswith('.') else '')))
 for item in entries():
  index.append(dict(id=item['id'],name=item['name'],href='/products/hdpe-pipes-fittings/?item='+item['id']+'#catalogue',image='/'+item['src'],alt=item['name']+' catalogue reference',detail='Piping Systems · '+item['group']+' · '+item['size'],categories=['piping-systems'],industries=['Piping Applications','Construction & Infrastructure'],keywords='HDPE pipe fitting '+item['group']+' '+item['size'],description=item['size'],component=True))
 filters='<form class="rw-product-controls" data-unified-search role="search"><label class="rw-search-label">Search products<input type="search" name="q" data-unified-query placeholder="Try BFA, silica sand or HDPE elbow" maxlength="120"></label><label>Product category<select data-unified-category><option value="">All categories</option>'+''.join('<option value="'+k+'">'+e(n)+'</option>' for k,n,*_ in tax.CATEGORIES)+'</select></label><label>Industry or application<select data-unified-industry><option value="">All applications</option>'+''.join('<option>'+e(n)+'</option>' for n in tax.INDUSTRIES)+'</select></label><button class="rw-text-link" type="button" data-unified-reset>Clear search</button></form>'
 anchors=''.join('<span id="'+e(x)+'"></span>' for x in ['product-directory','search-products','industrial-minerals','decorative-range','decorative-stone','rubber-surface-media',*[f['id'] for f in g['PRODUCT_FAMILIES'] if f['id'] not in {'industrial-minerals','decorative-range','decorative-stone','rubber-surface-media'}]])
 content='<section class="rw-section rw-directory-intro"><div class="ml-container">'+anchors+'<h1 id="page-heading">Find your product.</h1><p class="rw-lead">Industrial Materials &amp; Products Supplier from India</p>'+filters+'<div data-unified-divisions><h2 class="rw-directory-subheading">Explore the six divisions.</h2>'+division_tiles(g)+'<button class="rw-text-link rw-browse-all" type="button" data-unified-all>Browse all 36 products ↗</button></div><section data-unified-panel hidden aria-label="Product search results"><div class="rw-result-bar"><h2 data-unified-status role="status" aria-live="polite"></h2><div class="rw-view-switch" role="group" aria-label="Search result view"><button type="button" data-result-view="grid" aria-pressed="true">Grid</button><button type="button" data-result-view="list" aria-pressed="false">List</button></div></div><div class="rw-results" data-unified-results></div><p data-unified-empty hidden>No matching products. Try a different term or clear one of the filters.</p></section><noscript><p>Browse the six divisions above. Search and filters require JavaScript.</p><nav aria-label="Product index without JavaScript">'+''.join('<a href="'+p['url']+'">'+e(p['name'])+'</a> ' for p in rows.values())+'</nav></noscript><script type="application/json" id="product-search-data">'+json.dumps(index,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')+'</script></div></section>'+renderer.contact()
 return content

def applications(renderer):
 content=section('applications-directory','', '<h1 id="page-heading">Start with your application.</h1><p class="rw-lead">Explore materials by the process they need to serve.</p>'+industry_tiles(tax.INDUSTRIES)+credits())
 return renderer.document('Industrial Applications','/industries/',content,seo_title='Industrial Applications & Material Selection | Jade Waves',description='Explore material supply for foundry, ceramics, glass, steel, blasting, power plants, piping, infrastructure and landscape applications.')

def industry(renderer,key):
 g=vars(renderer.site);name,cat,intro,body=tax.INDUSTRY_PAGES[key];src,alt=INDUSTRY_PHOTOS[name]
 content='<section class="rw-industry-hero"><div class="ml-container"><div><nav class="catalogue-breadcrumb" aria-label="Breadcrumb"><a href="/industries/">Applications</a><span>/</span><span>'+e(name)+'</span></nav><h1 id="page-heading">Materials for '+e(name)+'</h1><p>'+e(intro)+'</p></div>'+photo(src,alt,eager=True)+'</div></section>'
 content+=section('materials','Materials to evaluate.',cards.grid(g,[p for p in tax.records(g).values() if (p['id'] in ['silica-sand','quartz-sand-for-ceramics','feldspar'] if key=='glass-manufacturing' else cat in p['categories'])],cat,3))
 content+=section('selection','Selection starts with the process.','<div class="rw-industry-guidance"><p>'+e(body)+'</p><div><h3>Define a useful trial.</h3><ul><li>Record the process, equipment and current material.</li><li>Agree the sample and acceptance criteria.</li><li>Compare performance under recorded operating conditions.</li></ul></div></div>'+credits())
 content+=section('industry-enquiry','',tax.enquiry(g,name))
 return renderer.document(name,'/industries/'+key+'/',content,seo_title=name+' Materials Supplier India | Jade Waves',description=intro+' Discuss materials and sample evaluation with Jade Waves.')

def downloads(renderer,catalogue):
 g=vars(renderer.site)
 def doc(href,label,kind="Reference document"):
  path=ROOT/href.lstrip('/');size=path.stat().st_size
  formatted=f'{size/1048576:.1f} MB' if size>1048576 else f'{size/1024:.0f} KB'
  return '<a class="rw-document" href="'+href+'" type="application/pdf" target="_blank" rel="noopener"><span>'+e(label)+'</span><span>'+e(kind)+' · PDF · '+formatted+' ↗</span></a>'
 groups=[]
 for key,name,*_ in tax.CATEGORIES:
  docs=[]
  if key=='steel':docs.append(doc('/assets/steel/jade-waves-steel-catalogue.pdf','Steel products catalogue','Product catalogue'))
  if key=='industrial-minerals':
   for p in g['CATALOGUE_PRODUCTS']:
    if key not in tax.records(g)[p['slug']]['categories']:continue
    for label,href in p.get('parameter_docs',[]):
     product_name=cards.enrich(g,tax.records(g)[p['slug']])['name']
     docs.append(doc(href,label if label.lower().startswith(product_name.lower()) else product_name+' — '+label,'Parameter sheet'))
   docs.append(doc('/assets/tds/bentonite-technical-data-sheet.pdf','Bentonite — drilling & piling','Technical data sheet'))
  if key=='piping-systems':docs.append('<div class="rw-document"><span>HDPE product dimensions and fitting references</span>'+textlink('/products/hdpe-pipes-fittings/#catalogue','Browse HDPE technical catalogue')+'</div>')
  if not docs:docs.append('<p>Request the technical specifications for the product and grade you are evaluating.</p>'+textlink(tax.category_url(key),'Select your product'))
  groups.append('<section class="rw-resource-group"><h2>'+e(name)+'</h2>'+''.join(docs)+'</section>')
 content=section('technical-documents','','<h1 id="page-heading">Technical resources.</h1><p class="rw-lead">Product catalogues, parameter sheets and specification requests, organized by division.</p><div class="rw-resource-library">'+''.join(groups)+'</div>')+renderer.contact()
 return renderer.document('Catalogues & Technical Downloads','/downloads/',content,seo_title='Product Catalogues, Parameter Sheets & Specifications | Jade Waves',description='Explore Jade Waves technical resources by product division: mineral parameter sheets, steel catalogue, HDPE fitting dimensions and specification requests.')

def enhance(html,path):
 from templates.application_images import apply
 html=apply(html)
 from templates.portfolio_refinement import refine
 html=refine(html,path)
 """Shared shell only. Legal text and established product metadata stay intact."""
 html=html.replace('Before you need us, know us.','Know us before you need us.')
 html=html.replace('href="/industries/foundry-casting/">Applications','href="/industries/">Applications')
 # Native disclosure supports keyboard and touch without a menu dependency.
 product_menu='<details class="rw-nav-dropdown"><summary>Products</summary><div><a href="/products/">View All Products</a><a href="/products/#search-products">Search Products</a>'+''.join('<a href="'+tax.category_url(k)+'">'+e(n)+'</a>' for k,n,*_ in tax.CATEGORIES)+'</div></details>'
 app_menu='<details class="rw-nav-dropdown"><summary>Applications</summary><div><a href="/industries/">All industries &amp; applications ↗</a>'+''.join('<a href="'+industry_url(n)+'">'+e(n)+'</a>' for n in [tax.INDUSTRIES[i] for i in [2,1,0,4,6]])+'</div></details>'
 html=re.sub(r'(<nav class="desktop-nav"[^>]*>)(.*?)(</nav>)',lambda m:m[1]+m[2].replace('<a href="/products/">Products</a>',product_menu).replace('<a href="/industries/">Applications</a>',app_menu)+m[3],html,flags=re.S)
 if path.startswith('/products/') and path not in ['/products/']:
  html=html.replace('href="/#contact" data-set-request="TDS"','href="'+path+'#contact" data-set-request="TDS"') if 'id="contact"' in html else html
 html=clean_reference_notes(html)
 html=html.replace('<body class="','<body class="rw-site ',1)
 if path.startswith('/vi/'):
  for old,new in [('>Applications</summary>','>Ứng dụng</summary>'),('>Applications</a>','>Ứng dụng</a>'),('Request Specifications','Yêu cầu thông số kỹ thuật'),('All industries &amp; applications','Tất cả ngành công nghiệp &amp; ứng dụng')]:html=html.replace(old,new)
 return html

def consolidate_product(html):
 """Group existing reference HTML without changing technical values or controls."""
 blocks=list(re.finditer(r'<section\b[^>]*>.*?</section>',html,re.S))
 technical=[];spec=None;replacements=[]
 for m in blocks:
  block=m[0];h=re.search(r'<h2\b[^>]*>(.*?)</h2>',block,re.S);title=re.sub('<[^>]*>','',unescape(h[1])).strip() if h else ''
  if 'id="specification"' in block[:160]:spec=m;continue
  if ('id="grade-selection"' in block[:160] or 'id="technical-documents"' in block[:200] or 'Published Sample Reference' in title):
   technical.append((m,title));continue
  if 'ml-section--process' in block[:150]:replacements.append((m.start(),m.end(),'<span id="process" class="rw-anchor"></span>'))
  elif 'ml-section--guides' in block[:150]:
   content=re.sub(r'<h2\b[^>]*>.*?</h2>','',block,count=1,flags=re.S)
   content=re.sub(r'^<section\b[^>]*>','',content);content=content.removesuffix('</section>')
   replacements.append((m.start(),m.end(),section('buyer-resources','', '<details class="rw-secondary-detail"><summary>Buyer guides &amp; further reading</summary>'+content+'</details>')))
 if spec and technical:
  additions=[]
  for m,title in technical:
   block=m[0];idmatch=re.search(r'\bid="([^"]+)"',block.split('>')[0]);idattr=' id="'+idmatch[1]+'"' if idmatch else ''
   inner=re.sub(r'^<section\b[^>]*>','',block).removesuffix('</section>')
   inner=re.sub(r'<h2\b[^>]*>.*?</h2>','',inner,count=1,flags=re.S)
   additions.append('<details class="rw-technical-reference"'+idattr+(' open' if idmatch and idmatch[1]=='grade-selection' else '')+'><summary>'+e(title)+'</summary>'+inner+'</details>')
   replacements.append((m.start(),m.end(),''))
  original=spec[0];replacement=original.removesuffix('</section>')+'<div class="ml-container rw-reference-stack">'+''.join(additions)+'</div></section>'
  replacements.append((spec.start(),spec.end(),replacement))
 for start,end,value in sorted(replacements,reverse=True):html=html[:start]+value+html[end:]
 # The original contact already supplies the heading and full context.
 html=re.sub(r'<div class="ml-container pb-existing-enquiry">.*?</div></div>', '',html,flags=re.S)
 return html

# Accurate reuse is tied to the same process; never substitute unrelated equipment.
APPLICATION_RULES=[
 (('glass manufact','glass production'),'/assets/refinement/glass-960.webp','Robotic handling on a commercial float-glass production line'),
 (('artificial turf','sports field','playground'),'/assets/applications/artificial-turf-reference.jpg','Artificial turf sports surface, representative application'),
 (('brick','blocks'),'/assets/applications/concrete-products-reference.jpg','Concrete paving blocks leaving a production chamber'),
]
def application_photo(title):
 lower=title.lower()
 for words,src,alt in APPLICATION_RULES:
  if any(word in lower for word in words):return src,alt
 return None

def add_application_images(html):
 def improve(match):
  article=match[0]
  if '<img ' in article:return article
  heading=re.search(r'<h3\b[^>]*>(.*?)</h3>',article,re.S)
  if not heading:return article
  choice=application_photo(re.sub('<[^>]+>','',unescape(heading[1])))
  if not choice:return article
  tag=article.index('>')+1
  return article[:tag]+photo(*choice,cls='pb-application-photo')+article[tag:]
 # Apply only to semantic application sections, not procurement checklists or tables.
 def application_section(m):
  block=re.sub(r'<article\b[^>]*>.*?</article>',improve,m[0],flags=re.S)
  if any(src in block for _,src,_ in APPLICATION_RULES):block=block.replace('</section>','<div class="ml-container">'+credits()+'</div></section>')
  return block
 return re.sub(r'<section\b[^>]*class="[^"]*(?:ml-section--applications|coated-sand-applications)[^"]*"[^>]*>.*?</section>',application_section,html,flags=re.S)


def clean_reference_notes(html):
 for cls in ['rw-photo-credit','pb-photo-credit','pb-photo-caption','pb-application-reference','app-photo-credit','range-image-credit','rw-hero-caption']:
  html=re.sub(r'<(p|div|a)\b[^>]*class="[^\"]*'+cls+r'[^\"]*"[^>]*>.*?</\1>','',html,flags=re.S)
 return html


def compact_css(css):
 # Preserve quoted content and calc operator spacing while removing formatting.
 pieces=re.split(r'("(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\')',css)
 for i in range(0,len(pieces),2):
  part=re.sub(r'/\*.*?\*/','',pieces[i],flags=re.S)
  part=re.sub(r'\s+',' ',part)
  pieces[i]=re.sub(r'\s*([{}:;,>])\s*',r'\1',part)
 return ''.join(pieces).strip()
