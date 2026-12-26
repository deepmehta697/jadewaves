"""Application imagery, matched to explicit application headings."""
import json,re
from html import escape,unescape
from pathlib import Path
ASSETS=json.loads((Path(__file__).parent/'application-image-assets.json').read_text())
MAPPING={
'Bentonite for Drilling and Piling':'drilling',
'Bentonite for Cat Litter and Absorbent Applications':'absorbent',
'Foundry & Refractory Formulations':'refractory',
'Coloured Silica Sand for Epoxy Flooring':'epoxy',
'Decorative Sand for Terrazzo and Surface Finishes':'terrazzo',
'Fly Ash for Cement Manufacturing':'cement','Fly Ash for Concrete':'concrete',
'Glass Chips for Terrazzo':'terrazzo','Glass Aggregate for Epoxy Flooring':'epoxy',
'Glass Chips for Decorative Concrete':'exposed-concrete',
'Sand for Grout Manufacturing':'grout','Binder Compatibility and Sample Evaluation':'laboratory',
'Kaolin for Paints and Coatings':'paint','Kaolin for Paper Manufacturing':'paper',
'Marble Chips for Terrazzo':'terrazzo','Marble Chips for Cement and Epoxy Flooring':'epoxy',
'Marble Aggregate for Precast Terrazzo':'concrete','Pebbles for Architectural Landscaping':'landscape',
'Quartz Powder for Engineered Stone':'engineered-stone','Salt for Water Treatment':'softening',
'Salt for Chemical Industries':'chemical','De-Icing and Industrial Brine Applications':'deicing',
'Silica Flour for Paints and Coatings':'paint','Silica Sand for Water Filtration':'filtration',
'Talc Powder for Plastics and Polymer Compounds':'plastics','Talc Powder for Paints and Coatings':'paint',
'Talc Powder for Rubber and Cable Compounds':'rubber',
'Abrasive Grade Selection and Trial Evaluation':'grading',
'Rubber Granules for Sports Fields and Playground Flooring':'playground',
'Flooring & jointing':'epoxy','Walls & finished surfaces':'wall','Decoration & landscaping':'landscape',
'Manufacturing & construction':'concrete','Specialist outdoor uses':'golf','Aquarium decoration':'aquarium',
'Module mounting structures':'solar',
'HDPE Pipes for Water Supply and Irrigation':'filtration','HDPE Piping for Industrial Applications':'chemical',
}
def image_markup(title):
 key=MAPPING.get(title)
 if not key:
  references={'Foundation materials':('ms-structural-pipes','Steel structural pipes'),'Bracing and support':('steel-angles-beams-channels','Steel angles, beams and channels'),'Earthing and perimeter materials':('gi-hdgi-earthing-strips','Galvanized earthing strips')}
  if title not in references:return ''
  slug,alt=references[title]
  dimensions={'ms-structural-pipes':(1307,1024),'steel-angles-beams-channels':(595,397),'gi-hdgi-earthing-strips':(701,468)}
  w,h=dimensions[slug]
  return '<img class="pb-application-photo" src="/assets/steel/'+slug+'.png" alt="'+alt+' product illustration" width="'+str(w)+'" height="'+str(h)+'" loading="lazy" decoding="async">'
 a=ASSETS[key]
 img='<img class="pb-application-photo" src="'+a['src']+'" alt="'+escape(a['alt'],quote=True)+'" width="'+str(a['width'])+'" height="'+str(a['height'])+'" loading="lazy" decoding="async">'
 return '<div class="rw-engineered-crop">'+img+'</div>' if key=='engineered-stone' else img
def apply(html):
 html=re.sub(r'<img\b[^>]*src="/?assets/silica-sand-user-sample.jpg"[^>]*>',lambda m:m[0] if 'width=' in m[0] else m[0][:-1]+' width="3999" height="3890">',html)
 def article(m):
  block=m[0]; h=re.search(r'<h3\b[^>]*>(.*?)</h3>',block,re.S)
  if not h:return block
  title=unescape(re.sub('<[^>]*>','',h[1])).strip(); img=image_markup(title)
  if not img:return block
  block=re.sub(r'<div class="rw-engineered-crop">.*?</div>','',block,flags=re.S)
  block=re.sub(r'<img\b[^>]*>','',block)
  return re.sub(r'(<h3\b)',lambda m:img+m[0],block,count=1)
 html=re.sub(r'<article\b[^>]*>.*?</article>',article,html,flags=re.S)
 # HDPE's two application summaries use headings rather than article cards.
 for title in ['HDPE Pipes for Water Supply and Irrigation','HDPE Piping for Industrial Applications']:
  if title not in html:continue
  html=html.replace(image_markup(title),'')
  pattern=r'(<h3\b[^>]*>'+re.escape(title)+r'</h3>)'
  html=re.sub(pattern,lambda m:image_markup(title)+m[0],html)
 return html
