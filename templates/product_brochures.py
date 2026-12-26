"""Shared product brochure presentation; source evidence stays in internal reports.

Existing technical HTML is retained verbatim. New product reference values live in
supplier-product-references.json; no outside company identity is rendered.
"""
from pathlib import Path
from html import escape as e,unescape
import re,json
from templates import catalogue_cards
ROOT=Path(__file__).resolve().parents[1]
REFERENCES=json.loads((ROOT/'templates/supplier-product-references.json').read_text())

def plain(s):return re.sub(r'\s+',' ',unescape(re.sub('<[^>]+>',' ',s))).strip()
def section(id,title,body,cls=''):
 return '<section class="pb-section '+cls+'" id="'+id+'"><div class="ml-container">'+('<h2>'+e(title)+'</h2>' if title else '')+body+'</div></section>'
def action(label,request):return '<a class="button '+('button--dark' if request=='TDS' else 'pb-button-secondary')+'" href="#contact" data-set-request="'+request+'" data-product-request="'+request+'">'+label+' <span aria-hidden="true">↗</span></a>'
def hero(g,key,name,h1,copy,apps,category,image=None,extra=None):
 from templates import six_divisions
 record=six_divisions.records(g).get(key)
 if image is None and record:
  p=catalogue_cards.enrich(g,record);image=(p['image'],p['image_alt'])
 if image is None:return ''
 src,alt=image
 width,height=960,540
 manifest=json.loads((ROOT/'assets/catalogue-cards/manifest.json').read_text())
 if key in manifest:
  src=manifest[key]['variants'][-1]['path'];width=manifest[key]['variants'][-1]['width'];height=manifest[key]['variants'][-1]['height']
 extras=[]
 if key in REFERENCES and key not in {'resin-coated-sand','steel-shots'}:extras=[('/assets/product-brochures/'+key+'-detail.webp',name+' material detail photograph')]
 elif key in g.get('PRODUCT_VISUALS',{}):
  v=g['PRODUCT_VISUALS'][key]
  if v.get('thumb') and v['thumb']!=v['hero']:extras=[(v['thumb'],name+' alternate material form')]
 if extra:extras+=extra

 if key=='steel-shots':extras.append(('/assets/product-brochures/foundry-casting-cleaning.webp','Foundry casting blast-cleaning application reference'))
 pictures=[(src,alt),*extras];thumbs=''
 if len(pictures)>1:thumbs='<div class="pb-thumbnails" role="group" aria-label="Product photographs">'+''.join('<button type="button" data-pb-photo="'+e(s)+'" data-pb-alt="'+e(a)+'" aria-label="View '+e(a)+'" aria-pressed="'+str(i==0).lower()+'"><img src="'+e(s)+'" alt="" width="85" height="57" loading="lazy"></button>' for i,(s,a) in enumerate(pictures))+'</div>'
 classification=('Metallic abrasive media' if key in {'steel-shots','steel-grit','steel-cut-wire-shots'} else 'Foundry moulding & core materials' if key=='resin-coated-sand' else 'Fused alumina' if 'fused-alumina' in key else 'Non-metallic abrasive media' if key=='glass-beads' else 'Industrial minerals' if category=='industrial-minerals' else 'Surface & landscape materials' if category=='surface-landscape-aggregates' else {'abrasives-surface-preparation':'Non-metallic abrasive media','foundry-metallurgical':'Foundry & metallurgical materials','piping-systems':'Piping systems','steel':'Steel products'}.get(category,'Industrial materials'))
 category_name=next((c[1] for c in six_divisions.CATEGORIES if c[0]==category),category)
 crumb='<nav class="pb-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/products/">Products</a><span>/</span><a href="'+six_divisions.category_url(category)+'">'+e(category_name)+'</a><span>›</span><span aria-current="page">'+e(name)+'</span></nav>'
 return '<section class="pb-hero" id="overview" data-pb-category="'+e(category)+'"><div class="ml-container">'+crumb+'<div class="pb-hero-grid"><div class="pb-hero-copy"><p class="pb-classification">'+e(classification)+'</p><h1>'+e(h1)+'</h1><p class="pb-lead">'+e(copy)+'</p><ul class="pb-uses">'+''.join('<li>'+e(plain(x))+'</li>' for x in apps[:3])+'</ul><div class="pb-actions">'+action('Request Technical Data','TDS')+action('Request a Sample','Sample')+'</div></div><div class="pb-gallery"><button class="pb-main-photo" type="button" data-pb-enlarge aria-label="Enlarge '+e(name)+' photograph"><img data-pb-main src="'+e(src)+'" alt="'+e(alt)+'" width="'+str(width)+'" height="'+str(height)+'" fetchpriority="high" decoding="async"></button>'+thumbs+'<p class="pb-photo-caption">'+('Product and application reference photographs.' if key=='steel-shots' else 'Representative material photographs; appearance and grading vary.' if key in REFERENCES else 'Product appearance reference. Review the selected material with a sample.')+'</p></div></div></div></section>'

def nav(links):return '<nav class="pb-section-nav" aria-label="Product sections"><div class="ml-container">'+''.join('<a href="#'+id+'">'+e(label)+'</a>' for id,label in links)+'</div></nav>'
def quality():return section('quality','Quality before commitment.','<p class="pb-quality-lead">Agree on the quality and inspection requirements before placing a commercial order.</p><div class="pb-quality-grid">'+''.join('<div><h3>'+h+'</h3><p>'+p+'</p></div>' for h,p in [('Technical documentation','Review applicable product specifications and test references.'),('Sample evaluation','Evaluate compatibility with the intended process.'),('Inspection arrangements','Discuss batch testing and pre-shipment inspection requirements.'),('Dispatch verification','Align packing, loading and inspection requirements before shipment.')])+'</div><a href="/operations/">Review our operations approach ↗</a>','pb-quality')
def enquiry_intro():return '<div class="pb-enquiry-intro"><h2>Know us before you need us.</h2><p>Evaluate our products, discuss your specifications and establish technical compatibility before your next purchasing requirement.</p><div class="pb-actions">'+action('Request Technical Specifications','TDS')+action('Enquire About Samples','Sample')+action('Request a Quotation','Quote')+'</div></div>'
def related(g,key,preferred=None):
 from templates import six_divisions
 rows=six_divisions.records(g);p=rows[key]
 keys=preferred or ([r['id'] for r in rows.values() if r['id']!=key and set(r['categories'])&set(p['categories'])])
 selected=[rows[k] for k in keys if k in rows][:3]
 remaining=[r for r in rows.values() if r['id']!=key and r['id'] not in [p['id'] for p in selected] and set(r['categories'])&set(p['categories'])]
 more='<details class="pb-more-related"><summary>More related product references</summary><nav aria-label="Additional related products">'+''.join('<a href="'+r['url']+'">'+e(r['name'])+' ↗</a>' for r in remaining)+'</nav></details>' if remaining else ''
 if not selected:return ''
 cat=p['categories'][0]
 legacy='<a class="pb-category-link" href="/products/#decorative-range">All surface &amp; landscape products ↗</a>' if cat=='surface-landscape-aggregates' else ''
 return section('related-products','Compare related products.',catalogue_cards.grid(g,selected,'related-products',3)+'<a class="pb-category-link" href="'+six_divisions.category_url(cat)+'">Explore the complete category ↗</a>'+legacy,'pb-related')
def table(group):
 rows=[]
 for row in group['rows']:
  cells=[]
  for i,value in enumerate(row):
   text=e(str(value)).replace('\n','<br>')
   if i==0 and 'gravity' in str(value).lower() and any('g/cm³' in str(v) for v in row[1:]):
    label='Density / specific-gravity reference' if any('unit not printed' in str(v) for v in row[1:]) else 'Density reference'
    text='<abbr title="Source label: '+e(str(value),quote=True)+'. Values and printed units are retained without conversion.">'+label+'</abbr>'
   tag='th' if i==0 else 'td';cells.append('<'+tag+(' scope="row"' if i==0 else '')+'>'+text+'</'+tag+'>')
  rows.append('<tr>'+''.join(cells)+'</tr>')
 return '<div class="pb-table-block"><h3>'+e(group['title'])+'</h3><div class="pb-table-scroll" role="region" tabindex="0" aria-label="'+e(group['title'])+'"><table><thead><tr>'+''.join('<th scope="col">'+e(x)+'</th>' for x in group['headers'])+'</tr></thead><tbody>'+''.join(rows)+'</tbody></table></div></div>'

APPLICATION_PHOTOS={
 'foundry':('/assets/product-brochures/foundry-casting-cleaning.webp','Large casting at an industrial blast-cleaning cabinet'),
 'descaling':('/assets/product-brochures/steel-descaling.webp','Steel plate at an industrial descaling line'),
 'preparation':('/assets/product-brochures/metal-preparation.webp','Metal components at a hanging-part blast-cleaning cabinet'),
 'pouring':('/assets/divisions/foundry-metal-pouring-reference.jpg','Metal pouring in a foundry application reference'),
 'water-jacket':('/assets/product-brochures/water-jacket-core.webp','Water jacket core application reference'),
 'cylinder-head':('/assets/product-brochures/cylinder-head-core.webp','Cylinder head core application reference'),
 'manifold':('/assets/product-brochures/manifold-core.webp','Manifold core application reference')}
APPLICATION_CARDS={
 'steel-shots':[('foundry','Foundry Castings','Cleaning residual sand and surface contaminants from castings.'),('descaling','Steel Descaling','Removal of mill scale from suitable steel components.'),('preparation','Metal Preparation','Blast cleaning before subsequent finishing processes.')],
 'steel-grit':[('preparation','Surface Preparation','Prepare compatible steel surfaces before coating.'),('descaling','Rust & Scale Removal','Evaluate the grit grade against the substrate and required surface profile.')],
 'steel-cut-wire-shots':[('preparation','Component Cleaning','Match cut-wire form and hardness to the component and cleaning process.'),('foundry','Surface Treatment','Conditioning and process qualification determine suitability for the intended treatment.')],
 'glass-beads':[('preparation','Controlled Cleaning & Finishing','Evaluate spherical glass media on compatible components and equipment.')],
 'brown-fused-alumina':[('preparation','Abrasive Blasting','Evaluate angular alumina grains against the substrate and required surface finish.'),('pouring','Foundry & Refractory Formulations','Match chemistry, grading and thermal requirements to the selected formulation.')],
 'white-fused-alumina':[('preparation','Abrasive Blasting & Finishing','Review chemistry, grading and contamination limits for the intended process.'),('pouring','Foundry & Refractory Formulations','Qualification depends on the formulation and required chemical and physical limits.')],
 'resin-coated-sand':[('water-jacket','Water Jacket Cores','Review the aluminium-casting grade and core requirements.'),('cylinder-head','Cylinder Head Cores','Match the grade to the required core properties and casting process.'),('manifold','Manifold Cores','Review grade-specific strength, gas and AFS requirements.')]
}
def application_cards(key):
 cards=APPLICATION_CARDS.get(key,[])
 if not cards:return ''
 return '<div class="pb-application-grid pb-application-grid--'+str(len(cards))+'">'+''.join('<article>'+('' if 'Refractory Formulations' in title else '<img src="'+APPLICATION_PHOTOS[photo][0]+'" alt="'+e(APPLICATION_PHOTOS[photo][1])+'" width="960" height="720" loading="lazy" decoding="async">')+'<h3>'+e(title)+'</h3><p>'+e(copy)+'</p></article>' for photo,title,copy in cards)+'</div><p class="pb-application-reference">Industrial application references.</p>'

def add_existing_application_photos(html,key):
 # Existing application descriptions and technical qualifications remain verbatim.
 def section_photo(match):
  def article_photo(article):
   text=plain(article[0]);photo=None;credit=''
   if 'ceramic' in text.lower():
    photo=('/assets/refinement/ceramics-960.webp','Ceramic tile production equipment and kiln loading racks')
    credit='<p class="pb-photo-credit">Photo: <a href="https://commons.wikimedia.org/wiki/File:S%C3%A8vres_-_Grand_atelier_-_calibrage_022.jpg">Coyau</a> · <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a> · resized and cropped.</p>'
   elif 'foundr' in text.lower():photo=APPLICATION_PHOTOS['pouring']
   elif key=='copper-slag':photo=APPLICATION_PHOTOS['preparation']
   if not photo:return article[0]
   tag=article[0].find('>')+1
   return article[0][:tag]+'<img class="pb-application-photo" src="'+photo[0]+'" alt="'+e(photo[1])+'" width="960" height="720" loading="lazy" decoding="async">'+article[0][tag:]+credit
  return re.sub(r'<article\b[^>]*>.*?</article>',article_photo,match[0],flags=re.S)
 return re.sub(r'<section class="ml-section ml-section--applications"[^>]*>.*?</section>',section_photo,html,flags=re.S)

def new_content(g,key):
 from templates import six_divisions
 p=six_divisions.NEW[key];record=six_divisions.records(g)[key];d=record['brochure_reference'];apps=p['applications'];name=p['name'];copy=p['overview']
 if key=='steel-shots':copy='Spherical metallic abrasive media for industrial blast cleaning, casting cleaning and descaling applications.';apps=['Metal Surface Preparation','Foundry Casting Cleaning','Industrial Blast Cleaning']
 spec_groups=d['specifications'] or d['grades'][:1]
 spec='<div class="pb-spec-groups pb-spec-groups--'+str(len(spec_groups))+'">'+''.join(table(x) for x in spec_groups)+'</div>' if spec_groups else ''
 if not spec:spec='<p>Grade-specific properties are listed in the selection tables below.</p>'
 spec+='<div class="pb-document-request"><div><h3>Technical documentation</h3><p>'+('Request current technical specifications and safety information for your review.' if key=='steel-shots' else 'Request the applicable parameter sheet, safety information and test references for the proposed material.')+'</p></div>'+action('Request Specifications','TDS')+'</div>'
 preferred=['steel-grit','steel-cut-wire-shots','glass-beads','copper-slag'] if key=='steel-shots' else None
 application=application_cards(key)
 application+='<a href="/industries/'+('foundry-casting' if key=='resin-coated-sand' else 'abrasive-blasting-surface-preparation')+'/">Review application and evaluation guidance ↗</a>'
 grades=''.join('<details class="rw-technical-reference"><summary>'+e(x['title'])+'</summary>'+table(x)+'</details>' for x in (d['grades'] if d['specifications'] else d['grades'][1:])+d['sizes'])
 packing=('<ul class="pb-packing-list">'+''.join('<li>'+e(x)+'</li>' for x in d['packing'])+'</ul><p>Confirm the packing format, pallet arrangement, destination and shipment requirements for the selected grade.</p>') if d['packing'] else '<p>Share quantity, required packing format, destination and handling requirements. Packing details are agreed for the selected grade.</p>'
 faq=''.join('<details class="ml-faq"><summary>'+e(q)+'</summary><p>'+e(a)+'</p></details>' for q,a in p['faq'])
 body=hero(g,key,name,name+' Supplier from India',copy,apps,record['categories'][0])+nav([('overview','Overview'),('specification','Specifications'),('grade-selection','Grades & Sizes'),('applications','Applications'),('quality','Quality'),('packaging','Packaging')])
 body+=section('specification','Technical specifications & grades.',spec+'<div id="grade-selection">'+grades+'</div>')+section('applications','Industrial applications.',application)+quality()+section('packaging','Packaging & export.',packing)+section('buyer-faq','Procurement questions.',faq)+related(g,key,preferred)
 # Existing form renderer and simplifier remain authoritative.
 body+=section('product-enquiry','',enquiry_intro()+'<details class="pb-contact-details"><summary>Start a conversation</summary>'+six_divisions.enquiry(g,name)+'</details>','pb-enquiry')
 return body

def retrofit(g,product,html):
 """Restyle established pages without substituting supplier values or selectors."""
 from templates import six_divisions
 key=product['slug'];row=six_divisions.records(g).get(key)
 if not row:return html
 h=re.search(r'<h1\b[^>]*>(.*?)</h1>',html,re.S);h1=plain(h[1]) if h else product['name'];copy=product.get('short_copy',product.get('hero_copy',product.get('lead',product.get('description',''))))
 if not copy:copy=product.get('meta_description','')
 apps=product.get('applications',row['industries'])[:3]
 copy=re.sub(r'\s+',' ',copy)
 replacement=hero(g,key,row['name'],h1,copy,apps,row['categories'][0])
 if h:
  oldid=re.search(r'\bid="([^"]+)"',h[0].split('>')[0])
  if oldid:replacement=replacement.replace('<h1>','<h1 id="'+oldid[1]+'">',1)
 html=re.sub(r'(<section class="ml-section" id="specification">.*?<h2>).*?(</h2>)',lambda m:m[1]+'Technical specifications.'+m[2],html,count=1,flags=re.S)
 # Existing custom collection selectors remain intact below the shared hero.
 pattern=r'<section\b[^>]*class="(?:ml-hero[^"\n]*|pebble-intro)"[^>]*>.*?</section>'
 found=re.search(pattern,html,re.S)
 if found:html=html[:found.start()]+replacement+html[found.end():]
 else:
  html=re.sub(r'<div class="coated-sand-heading">.*?</div>','',html,count=1,flags=re.S)
  # Colour-coated sand uses a different heading wrapper.
  html=re.sub(r'<h1\b[^>]*>.*?</h1>','',html,count=1,flags=re.S)
  m=re.search(r'<main\b[^>]*>',html);html=html[:m.end()]+replacement+html[m.end():]
 # Existing tables, definition lists, form controls, videos, collection IDs and documents are not rewritten.
 html=re.sub(r'<section class="ml-section ml-section--related">.*?</section>',lambda _:related(g,key,product.get('related')),html,flags=re.S)
 html=re.sub(r'<nav class="ml-container coated-sand-related".*?</nav>',lambda _:related(g,key,product.get('related')),html,flags=re.S)
 if 'id="related-products"' not in html:html=html.replace('</main>',related(g,key,product.get('related'))+'</main>')
 # Move the existing application section ahead of grade selection without changing its content.
 app=re.search(r'<section class="ml-section ml-section--applications"[^>]*>.*?</section>',html,re.S)
 grade=re.search(r'<section class="ml-section" id="grade-selection">',html)
 if app and grade and app.start()>grade.start():
  block=app[0];html=html[:app.start()]+html[app.end():];html=html[:grade.start()]+block+html[grade.start():]
 # Provide IDs only where needed; retain all established anchor names.
 labels=[('overview','Overview')]
 targets=[('specification','Specifications','specification'),('grade-selection','Grade Selection','grade-selection'),('applications','Applications','ml-section--applications'),('packaging','Packaging','export-supply')]
 for target,label,marker in targets:
  if 'id="'+target+'"' in html:labels.append((target,label));continue
  if target=='packaging' and 'id="export-supply"' in html:labels.append(('export-supply',label));continue
  if marker in html:
   match=re.search(r'<section\b[^>]*class="[^"]*'+re.escape(marker)+r'[^\"]*"[^>]*>',html)
   if match and ' id=' not in match[0]:html=html.replace(match[0],match[0][:-1]+' id="'+target+'">',1);labels.append((target,label))
 # Preserve original material quality/process content; integrate the concise discussion panel once.
 match=re.search(r'<section\b[^>]*id="export-supply"[^>]*>',html)
 if match:html=html[:match.start()]+quality()+html[match.start():]
 else:html=html.replace('</main>',quality()+'</main>')
 labels.append(('quality','Quality'))
 end=html.find('</section>',html.find('class="pb-hero"'))+len('</section>');html=html[:end]+nav(sorted(labels,key=lambda x:{'overview':0,'specification':1,'grade-selection':2,'applications':3,'quality':4,'export-supply':5,'packaging':5}.get(x[0],6)))+html[end:]
 html=add_existing_application_photos(html,key)
 # Existing contact section stays functional but is made compact and aligned.
 html=html.replace('class="ml-section ml-section--brief"','class="ml-section ml-section--brief pb-existing-contact"')
 html=html.replace('class="decorative-enquiry ml-section"','class="decorative-enquiry ml-section pb-existing-contact"')
 contact=re.search(r'<(?:section|div)\b[^>]*(?:id="contact"|class="ml-section ml-section--brief pb-existing-contact")[^>]*>',html)
 if contact:
  # Place conversion heading immediately before the established enquiry, without another form.
  html=html[:contact.start()]+'<div class="ml-container pb-existing-enquiry">'+enquiry_intro()+'</div>'+html[contact.start():]
 from templates.site_redesign import consolidate_product,add_application_images
 html=add_application_images(consolidate_product(html))
 return finish(html.replace('class="page-product','class="page-product product-brochure',1).replace('<body class="','<body class="product-brochure ',1),'/products/'+key+'/')

def render_new(renderer,key):
 from templates import six_divisions
 g=vars(renderer.site);p=six_divisions.NEW[key];name=p['name'];path='/products/'+key+'/'
 html=renderer.document(name,path,new_content(g,key),seo_title=name+' Supplier India | Jade Waves',description='Discuss '+name.lower()+' supply from India. Review applications, grade selection, technical parameters and sample evaluation before ordering.')
 schema={'@context':'https://schema.org','@type':'Product','name':name,'url':g['BASE_URL']+path,'description':p['overview'],'image':g['BASE_URL']+'/assets/catalogue-cards/'+key+'-960.webp'}
 faq={'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in p['faq']]}
 return html.replace('<body class="','<body class="product-brochure ',1).replace('</head>','<script type="application/ld+json">'+json.dumps([schema,faq])+'</script></head>')

def adapt_hdpe(g,html,key,image,name,copy):
 h=re.search(r'<h1\b[^>]*>(.*?)</h1>',html,re.S);h1=plain(h[1])
 replacement=hero(g,key,name,h1,copy,['Infrastructure','Industrial Piping'], 'piping-systems',image=image)
 html=re.sub(r'<section\b[^>]*class="ml-hero[^\"]*"[^>]*>.*?</section>',lambda _:replacement+nav([('overview','Overview'),('hdpe-technical','Specifications'),('contact','Enquire')]),html,count=1,flags=re.S)
 html=html.replace('class="ml-section hdpe-product-content"','class="ml-section hdpe-product-content" id="hdpe-technical"')
 from templates import six_divisions,conversation_forms
 contact=section('product-enquiry','',enquiry_intro()+'<details class="pb-contact-details"><summary>Start a conversation</summary>'+conversation_forms.simplify(six_divisions.enquiry(g,name),'/products/'+key+'/')+'</details>','pb-enquiry')
 html=re.sub(r'<section class="ml-section" id="contact">.*?</section>',lambda _:contact,html,count=1,flags=re.S)
 return finish(html.replace('<body class="','<body class="product-brochure ',1),re.search(r'<link rel="canonical" href="https?://[^/]+([^"]+)',html)[1])


def finish(html,path):
 from templates.application_images import apply
 html=apply(html)
 from templates.portfolio_refinement import refine
 html=refine(html,path)
 from templates.site_redesign import clean_reference_notes
 html=clean_reference_notes(html)
 html=re.sub(r'(<header\b.*?</header>)',lambda m:m[0].replace('Request a sample','Request Specifications').replace('data-set-request="Sample"','data-set-request="TDS"'),html,flags=re.S)
 html=re.sub(r'(?m)^[ \t]+$','',html)
 html=html.replace('href="#','href="'+path+'#')
 for source,target in [('href="/"','href="./"'),('href="/','href="'),('src="/','src="'),('poster="/','poster="'),('srcset="/','srcset="')]:html=html.replace(source,target)
 html=re.sub(r'(srcset="[^"]*)',lambda m: m[0].replace(', /',', '),html)
 return html
