"""Reusable photographic category cards. Canonical identity stays in six_divisions."""
from html import escape as e
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]
GENERATED={'resin-coated-sand':'Amber-brown resin-coated sand grains, supplier photograph, edited crop','brown-fused-alumina':'Angular brown fused alumina grains, supplier photograph, edited crop','white-fused-alumina':'Angular white fused alumina grains, supplier photograph, edited crop','steel-shots':'Spherical steel shot particles, supplier photograph, edited crop','steel-grit':'Angular metallic steel grit, supplier photograph, edited crop','steel-cut-wire-shots':'Short cylindrical as-cut steel wire particles, supplier photograph, edited crop','glass-beads':'Spherical transparent glass blasting beads, supplier photograph, edited crop'}
COPY={
'silica-sand':('Graded silica sand for manufacturing and industrial processes.',['Glass Manufacturing','Filtration','Foundry']),
'silica-flour':('Fine silica powder for ceramic bodies, coatings and fillers.',['Ceramics','Coatings']),
'quartz-sand-for-ceramics':('Quartz sand, grits and powder for process-specific formulations.',['Ceramics','Glass','Engineered Stone']),
'feldspar':('Potash and soda feldspar for ceramic and glass formulations.',['Ceramics','Sanitaryware','Glass']),
'bentonite':('Clay-based materials selected for binding, drilling and sealing.',['Foundry','Drilling','Piling']),
'kaolin--china-clay':('Kaolin and china clay for ceramic bodies and industrial fillers.',['Ceramics','Coatings','Paper']),
'fly-ash':('Mineral material for cement blending and construction mixes.',['Cement','Concrete','Blocks']),
'salt':('Industrial salt grades selected for the intended process.',['Water Treatment','Chemical Processing']),
'talc':('Talc powder for application-specific filler systems.',['Plastics','Coatings','Ceramics']),
'copper-slag':('Granular abrasive for cleaning and preparing compatible surfaces.',['Abrasive Blasting','Surface Preparation']),
'resin-coated-sand':('Pre-coated sand for shell moulding and precision core production.',['Shell Moulding','Core Making']),
'brown-fused-alumina':('Fused aluminium oxide for abrasive and refractory applications.',['Abrasives','Refractories']),
'white-fused-alumina':('Fused aluminium oxide for specialised abrasive and refractory applications.',['Precision Abrasives','Refractories']),
'steel-shots':('Rounded metallic media for blast cleaning compatible components.',['Blast Cleaning','Foundry Cleaning']),
'steel-grit':('Angular metallic abrasive for cleaning and surface profiling.',['Surface Preparation','Descaling']),
'steel-cut-wire-shots':('Wire-derived media selected by dimensions and conditioning.',['Component Cleaning','Surface Treatment']),
'glass-beads':('Rounded glass media for controlled cleaning and finishing.',['Surface Finishing','Controlled Cleaning']),
'colour-coated-silica-sand':('Colour-coated grains for decorative and functional finishes.',['Epoxy Flooring','Terrazzo']),
'pebbles':('Natural pebble selections for architectural and landscape use.',['Landscaping','Architectural Finishes']),
'glass-chips':('Angular glass chips for decorative surface formulations.',['Terrazzo','Epoxy Flooring']),
'marble-chips':('Marble aggregates for cement and resin-bound surface finishes.',['Terrazzo','Flooring']),
'grout-sand':('Sand selections for grout formulations and binder evaluation.',['Grout Manufacturing','Surface Finishes']),
'rubber-granules':('Rubber granules for compatible sports and surface systems.',['Artificial Turf','Sports Surfaces']),
'hdpe-pipes':('HDPE pipes with catalogue dimensions and jointing references.',['Infrastructure','Industrial Piping']),
'hdpe-fittings':('HDPE fittings for butt-fusion, electrofusion and other listed connections.',['Pipe Connections','Infrastructure'])}
def enrich(g,p):
 p=dict(p);key=p['id']
 if key in COPY:p['catalogue_description'],p['primary_applications']=COPY[key]
 else:p['catalogue_description']=p['description'];p['primary_applications']=['Fabrication','Infrastructure']
 if key in GENERATED:p['image']='/assets/catalogue-cards/'+key+'-960.webp';p['image_alt']=GENERATED[key];p['image_approval']='online supplier photograph, image-assisted edit - permission and approval pending'
 elif key.startswith('steel-'):
  from templates.steel_products import PRODUCTS
  product=next(x for x in PRODUCTS if 'steel-'+x['slug']==key);p['image']='/assets/steel/'+product['image']+'.png';p['image_alt']=product['name']+' product reference illustration';p['image_approval']='existing steel illustration'
 elif key=='hdpe-pipes':p['image']='/assets/product-ranges/hdpe-pipes.webp';p['image_alt']='Black HDPE pipes with blue stripes';p['image_approval']='existing approved image'
 elif key=='hdpe-fittings':p['image']='/assets/product-ranges/p08-10.webp';p['image_alt']='HDPE moulded tee fitting from the existing catalogue';p['image_approval']='existing low-resolution supplier catalogue image'
 else:
  v=g['PRODUCT_VISUALS'][key];p['image']=v['hero'];p['image_alt']=v.get('alt',p['name']+' product reference');p['image_approval']='existing product image'
 return p
def picture(p):
 key=p['id'];manifest=json.loads((ROOT/'assets/catalogue-cards/manifest.json').read_text());variants=manifest[key]['variants'];seen={v['width']:v for v in variants};best=variants[-1]
 srcset=' srcset="'+', '.join(v['path']+' '+str(w)+'w' for w,v in sorted(seen.items()))+'" sizes="(max-width:600px) 92vw,(max-width:1000px) 44vw,40vw"' if len(seen)>1 else ''
 return '<div class="catalogue-card-image"><img src="'+best['path']+'"'+srcset+' alt="'+e(p['image_alt'])+'" width="'+str(best['width'])+'" height="'+str(best['height'])+'" loading="lazy" decoding="async"></div>'

def card(g,p,category=None):
 p=enrich(g,p);name=p['name'];desc=p['catalogue_description'];apps=p['primary_applications']
 if category=='foundry-metallurgical-materials' and p['id']=='silica-sand':name='Foundry-Grade Silica Sand';desc='Silica sand for mould and core preparation in metal casting.';apps=['Sand Casting','Moulding','Core Making']
 return '<a class="catalogue-card'+(' catalogue-card--contain' if p['image_approval'] in {'existing steel illustration','existing low-resolution supplier catalogue image'} else '')+'" href="'+e(p['url'])+'" data-product-id="'+e(p['id'])+'">'+picture(p)+'<div class="catalogue-card-body"><h3>'+e(name)+'</h3><p class="catalogue-card-description">'+e(desc)+'</p><p class="catalogue-card-applications"><span>Applications</span>'+e(' · '.join(apps))+'</p><span class="catalogue-card-link">Explore product <span aria-hidden="true">↗</span></span></div></a>'
def grid(g,products,category,columns=3):return '<div class="catalogue-grid catalogue-grid--'+str(columns)+'" data-category-grid="'+category+'">'+''.join(card(g,p,category) for p in products)+'</div>'
def heading(name,copy,download=''):
 return '<section class="catalogue-intro"><div class="ml-container"><nav class="catalogue-breadcrumb" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><a href="/products/">Products</a><span>/</span><span>'+e(name)+'</span></nav><h1 id="page-heading">'+e(name)+'</h1><div class="catalogue-intro-line"><p>'+e(copy)+'</p>'+download+'</div></div></section>'
def evaluation(href='#contact'):
 return '<section class="catalogue-evaluation"><div class="ml-container"><div><h2>Evaluate before you purchase.</h2><p>Discuss your specifications, technical requirements and sample availability with Jade Waves.</p></div><a class="button button--light" href="'+href+'">Discuss your requirements <span aria-hidden="true">↗</span></a></div></section>'
CSS='''
.catalogue-intro{padding:2.2rem 0 1.8rem}.catalogue-breadcrumb{display:flex;flex-wrap:wrap;gap:.6rem;font-size:.7rem;color:var(--ml-slate);margin-bottom:1.5rem}.catalogue-intro h1{font-family:var(--ml-serif);font-size:clamp(2.7rem,4.8vw,4.7rem);font-weight:400;line-height:1.06;max-width:21ch;margin:0 0 1.1rem}.catalogue-intro-line{display:flex;justify-content:space-between;align-items:center;gap:2rem}.catalogue-intro-line p{max-width:72ch;color:var(--ml-slate);font-size:.95rem;margin:0}.catalogue-grid-section{padding:0 0 3.5rem}.catalogue-grid{display:grid;gap:1.7rem;align-items:stretch}.catalogue-grid--3{grid-template-columns:repeat(3,minmax(0,1fr))}.catalogue-grid--2{grid-template-columns:repeat(2,minmax(0,1fr))}.catalogue-card{display:flex;flex-direction:column;min-width:0;background:#fcfbf8;border:1px solid #d9ddd4;border-radius:3px;overflow:hidden;text-decoration:none;color:var(--ml-ink)}.catalogue-card-image{aspect-ratio:16/9;overflow:hidden;background:#ecece6}.catalogue-card-image img{width:100%;height:100%;object-fit:cover;transition:transform .35s ease}.catalogue-card--contain .catalogue-card-image img{object-fit:contain;padding:1rem}.catalogue-card[data-product-id="hdpe-fittings"] .catalogue-card-image img{padding:1.8rem}.catalogue-card-body{display:flex;flex-direction:column;flex:1;padding:1.5rem}.catalogue-card h3{font-family:var(--ml-serif);font-weight:400;font-size:clamp(1.6rem,2.1vw,2rem);line-height:1.13;margin:0 0 .85rem;min-height:2.26em}.catalogue-card-description{font-size:.85rem;line-height:1.55;color:var(--ml-slate);margin:0 0 1.1rem;min-height:3.1em;max-width:55ch}.catalogue-card-applications{font-size:.75rem;color:#435e52;line-height:1.7;margin:0 0 1.5rem}.catalogue-card-applications>span{display:block;color:var(--ml-slate);font-size:.63rem;letter-spacing:.08em;text-transform:uppercase;margin-bottom:.3rem}.catalogue-card-link{display:flex;justify-content:space-between;align-items:center;border-top:1px solid #dce0d7;padding-top:1rem;margin-top:auto;color:var(--ml-jade);font-size:.8rem}.catalogue-card-link>span{transition:transform .25s}.catalogue-card:hover .catalogue-card-image img{transform:scale(1.025)}.catalogue-card:hover .catalogue-card-link>span{transform:translate(3px,-3px)}.catalogue-card:focus-visible{outline:3px solid var(--ml-jade);outline-offset:4px}.catalogue-evaluation{background:#153f36;color:#f4f1e8;padding:2.6rem 0}.catalogue-evaluation>.ml-container{display:flex;justify-content:space-between;align-items:center;gap:2rem}.catalogue-evaluation h2{font-family:var(--ml-serif);font-size:clamp(2rem,3vw,2.8rem);font-weight:400;line-height:1.15;color:inherit;margin:0 0 .7rem}.catalogue-evaluation p{color:#d3dfd7;font-size:.9rem;margin:0;max-width:58ch}.catalogue-evaluation .button{white-space:normal;flex-shrink:0;color:#153f36;background:#f4f1e8}.catalogue-contact{padding:2rem 0}.catalogue-contact summary{color:var(--ml-jade);cursor:pointer}.steel-reference-grid{display:grid;grid-template-columns:1fr 1fr;gap:2rem}.steel-reference-grid .steel-item{padding-top:1.5rem;border-top:1px solid var(--ml-rule)}.steel-reference-grid h3{font-size:1.6rem}.steel-reference-grid .steel-note{font-size:.8rem}.catalogue-grid-section .catalogue-card .catalogue-card-image img{border-radius:0}.catalogue-card h3,.catalogue-card p{overflow-wrap:break-word}
@media(min-width:1600px){.catalogue-card-body{padding:1.7rem}.catalogue-grid{gap:2rem}}
@media(max-width:1000px){.catalogue-grid--3{grid-template-columns:repeat(2,minmax(0,1fr))}.catalogue-intro-line{align-items:start}.catalogue-evaluation>.ml-container{align-items:start;flex-direction:column}.catalogue-card h3{font-size:1.7rem}}
@media(max-width:600px){.catalogue-grid--2,.catalogue-grid--3,.steel-reference-grid{grid-template-columns:1fr}.catalogue-intro{padding:1.5rem 0}.catalogue-intro h1{font-size:2.65rem}.catalogue-intro-line{display:block}.catalogue-intro-line>a{display:inline-block;margin-top:1rem}.catalogue-card-body{padding:1.25rem}.catalogue-card h3{min-height:0;font-size:1.85rem}.catalogue-card-description{min-height:0}.catalogue-grid-section{padding-bottom:2.5rem}.catalogue-evaluation{padding:2rem 0}.catalogue-breadcrumb{font-size:.65rem;gap:.4rem}}
@media(prefers-reduced-motion:reduce){.catalogue-card-image img,.catalogue-card-link>span{transition:none}}
'''
