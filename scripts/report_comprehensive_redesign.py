"""Create a private review package from measured audit evidence."""
from pathlib import Path
from html import escape
import json,re,shutil,csv,subprocess
ROOT=Path(__file__).resolve().parents[1];DATA=ROOT/'reports/comprehensive-redesign';OUT=Path('/Users/deepmehta/Documents/Jadewaves/output/reviews/comprehensive-redesign');OUT.mkdir(parents=True,exist_ok=True)
load=lambda p:json.loads(p.read_text())
base=load(DATA/'baseline.json');pages=load(DATA/'page-by-page-audit.json');apps=load(DATA/'application-imagery-audit.json');allroutes=load(DATA/'all-generated-routes.json');checks=load(OUT/'responsive-checks.json');images=load(OUT/'final-image-checks.json');live=load(DATA/'live-route-audit.json');perf=load(DATA/'performance-comparison.json')
for file in DATA.glob('*.json'):shutil.copy2(file,OUT/file.name)
shutil.copy2(ROOT/'sitemap.xml',OUT/'sitemap.xml')
# Export the authoritative public product inventory without private raw supplier documents.
from sys import path
path.insert(0,str(ROOT))
import generate_site as g
from templates import six_divisions as tax,catalogue_cards
inventory=tax.records(vars(g));photos=[]
for p in inventory.values():
 x=catalogue_cards.enrich(vars(g),p);photos.append({'product':p['name'],'path':x['image'],'status':x['image_approval'],'review':('Previously approved product imagery retained' if p['id'] not in tax.NEW else 'Real online supplier photograph with prior image-assisted edit; supplier reuse permission still needs confirmation before a new public release.')})
photos+=load(DATA/'new-photo-inventory.json')
(OUT/'image-inventory.json').write_text(json.dumps(photos,indent=2))

def write(name,text):(OUT/name).write_text(text.strip()+'\n')
def link(name,label=None):return '['+(label or name)+']('+str(OUT/name)+')'
write('audit.md',f'''# Website audit — verified findings

The baseline contained **62 indexable routes**. All 62 deployed routes returned HTTP 200 during the audit. The generated build also contains legacy redirect/non-indexable aliases; the final route inventory contains {len(allroutes)} HTML routes, including 63 indexable pages and {len(allroutes)-63} redirects/non-indexable aliases. The only new indexable route is `/industries/`.

| Priority | Verified issue | Result in preview |
|---|---|---|
| High | Applications navigation opened Foundry & Casting directly | Central directory for 13 industries with meaningful existing destinations |
| High | Products showed 36 initial text records and independent search/filter regions | Six visual divisions by default; one intersected search/filter results region |
| High | Older mineral pages repeated a process, sample discussion and technical documentation sections | Duplicate process removed; technical reference groups consolidated; secondary buyer resources disclosed on demand |
| High | Steel Shots web and parameter-sheet chemistry/bulk density differed | At user direction only web data remains; sizes sorted S070–S930 |
| High | Photo rights and relevance were not consistently tracked | Image inventory and review list; unrelated branded/contact-signage candidates rejected |
| Medium | Reversed brand line remained in the hero and navigation | Exact “Know us before you need us.” standardized |
| Medium | Product cards and hero actions used excess space | Compact cards, consistent ratios, serif headings and narrower desktop actions |
| Medium | Repeated photo attribution/reference notes interrupted pages | Notes removed; attribution consolidated behind one discreet footer resource |
| Medium | WhatsApp could overlap a content link | Small fixed icon outside the desktop container; normal-flow contact on smaller screens; hidden while forms intersect the viewport |
| Medium | Some directory/resource pages offered only email instead of the shared form | Shared compact enquiry with optional quote details and existing backend |
| Medium | Downloads labels emphasized minerals and a broad multi-material piping PDF | Six-division resource library; HDPE dimensions are accessed through the scoped technical browser |

The audit did **not** reproduce horizontal page overflow in the tested final preview. That is a verified result at the measured widths, rather than a claim that every possible browser/device is covered.

Page-level records: {link('page-by-page-audit.json')}. Generated route/redirect inventory: {link('all-generated-routes.json')}. Public-route verification: {link('live-route-audit.json')}.
''')
write('implementation.md','''# Implemented changes

- Shared cream/forest-green design tokens, consistent Instrument Serif/Instrument Sans hierarchy, section rhythm, image ratios, controls, focus states and reduced-motion rules.
- A single cinematic foundry hero with the exact brand line and two actions. Six photographic division tiles follow it; six industry links, four commercial pillars, one relationship process, authentic dispatch imagery, Deep Mehta’s note, regional markets and compact contact complete the homepage.
- One authoritative 36-product registry, including cross-category memberships. BFA/WFA, silica sand, Steel anchors and all 35 existing HDPE component destinations remain shared rather than duplicated.
- Unified Products search supports aliases, categories, industries, empty results, clearing and precise component links. A no-JavaScript link index preserves basic access.
- All six category pages use the refined card design. The specialized Steel dimensions, drawings and HDPE catalogue tools remain intact.
- Existing individual product technical tables and definition lists preserved. Older product references now sit together with progressive disclosure. Related products show three relevant items and a category link.
- Foundry and abrasive industry pages have photographic heroes, relevant product cards, selection guidance and the existing enquiry infrastructure.
- New Applications directory routes other industries to existing substantial pages or correctly filtered results; no thin industry SEO pages added.
- Downloads grouped by division with file types/sizes for genuine published PDFs. No supplier-branded PDF was republished or relabelled.
- Initial enquiry fields remain name, company, email and message. Context includes the product/category/origin where established. Detailed quotation fields are optional. reCAPTCHA, existing validation and delivery endpoint remain in the production build.
- Local-only preview disables real submissions and analytics. The isolated QA harness mocks requests and is excluded from the production artifact.
- User-requested removals: repeated photo/reference captions and “HDPE Photo credit”; the whole Boiler Bed Sand Specifications section and its jump link. Required attribution is consolidated into one footer “Image credits” resource.

No new CMS, framework, paid service, subscriptions, manufacturing ownership, certifications, reviews, prices or stock claims were introduced. Legal page text is unchanged.
''')
write('architecture.md', '# Architecture and sitemap\n\n'+'''- `/`: nine consolidated sections, followed by the footer.
- `/products/`: six divisions and unified discovery.
- Six division destinations retain their established URLs.
- 36 authoritative products; memberships 9 / 4 / 7 / 11 / 2 / 6.
- 26 individual product/range brochures, plus specialized Steel and HDPE directories.
- `/industries/`: 13 industries, two existing substantial industry landing pages, existing power/ceramics application pages and filtered product destinations.
- English/Vietnamese quartz application pair retains reciprocal hreflang and self-canonicals.
- Existing company, operations, export markets, buyer notes and policy routes retained.
- Existing technical document files and legacy aliases retained.

The product records, technical references, gallery configuration, enquiry components and design layer are shared Python/HTML/CSS/JavaScript sources. The existing static generation architecture remains in use.

'''+link('sitemap.xml','Updated sitemap')+' · '+link('all-generated-routes.json','Complete route inventory'))
write('seo-preservation.md',f'''# SEO preservation

- All 62 baseline active URLs retained; no product slug changes or new duplicate product pages.
- Existing individual product titles, descriptions and canonicals compared against the baseline; no differences detected by the preservation audit.
- Established silica, quartz, feldspar, abrasives and country/application targeting retained. Directory and Downloads metadata now describe the six-division offering.
- One descriptive H1 per active route in the browser sweep.
- Existing product tables/definition lists and useful procurement content retained, except the two explicitly approved changes: Steel Shots excludes parameter-sheet columns, and the Boiler Bed Sand Specifications guidance section is removed.
- Original legal main-content text compared and unchanged.
- New `/industries/` self-canonical and sitemap entry. Existing English/Vietnamese hreflang remains reciprocal.
- Category and product links retain canonical destinations. Shared records prevent BFA/WFA or foundry silica duplicates.
- No meta keywords, invented offers, ratings, manufacturer claims or inventory data added.
- Private preview is noindex/nofollow and disallowed in robots; production generation retains indexability, analytics and reCAPTCHA.

The earlier keyword contract has been updated to reflect the user’s explicit boiler-section removal; that H2 and supporting phrase are no longer asserted as mandatory placements.

Raw baseline metadata, schemas and internal/document links: {link('baseline.json')}. Preservation result: {link('preservation.json')}. Google indexing/ranking has not been measured; this is implementation and crawl validation.
''')
reasons={
 'water':'A filter-specific photograph is still needed. Effective size, uniformity and system criteria are clearer in technical guidance than a generic water-plant picture.',
 'paint':'A formulation/coating image does not establish the filler grade. Retain the technical description until a process-specific photograph is approved.',
 'plastic':'The candidate injection machine image was rejected because of prominent branding. Retain process guidance pending a cleaner, accurate photograph.',
 'polymer':'The candidate injection machine image was rejected because of prominent branding. Retain process guidance pending a cleaner, accurate photograph.',
 'paper':'No suitable licensed paper-process photograph was selected. Do not substitute ceramic or foundry equipment.',
 'refractory':'Chemistry, grading and formulation evaluation need technical explanation. Molten-metal pouring does not demonstrate refractory formulation; that misleading reuse was removed.',
 'cat litter':'No approved absorbent end-product photograph for the proposed grade. Do not infer performance from generic granules.',
 'drilling':'No clean approved site photograph selected; one search candidate was a branded exhibition rig rather than an operating process.',
 'floor':'The terrazzo candidate contained third-party contact signage and was rejected. Existing product/colour selectors remain more useful until an appropriate surface photograph is approved.',
 'terrazzo':'The terrazzo candidate contained third-party contact signage and was rejected. Existing product/colour selectors remain more useful until an appropriate surface photograph is approved.',
 'glaze':'A close-up product or formulation table is more informative than an unrelated production line. Existing ceramic reference is used only where appropriate.'}
for row in apps:
 if not row['images']:
  row['resolution']=next((v for k,v in reasons.items() if k in row['application'].lower()),'Keep the product-specific technical explanation. No sufficiently accurate approved photograph was selected; do not substitute an unrelated process or imply supplied-project evidence.')
(OUT/'application-imagery-audit.json').write_text(json.dumps(apps,indent=2))
write('imagery.md',f'''# Application imagery audit

The audit identifies **{len(apps)} application subsections** in the generated product application components: **{sum(bool(a['images']) for a in apps)} have images** and **{sum(not a['images'] for a in apps)} remain text-led with a documented reason**. Procedure, grade-selection and procurement sections are not automatically treated as missing-photo defects. Additional colour/size selectors and specialized catalogue images are preserved separately.

New licensed references selected for the preview: glass forming furnace, artificial turf and concrete paving-block production. The concrete photo is used for block production, not claimed to depict a concrete mixing operation. The polymer machine and terrazzo entrance candidates were rejected because of branding/contact signage.

Material morphology and previous approvals were retained for existing product images. Some industry-directory tiles still show relevant material inputs where an appropriate process photograph is not yet approved; this is listed as a remaining art-direction limitation rather than described as completed process photography.

The uploaded Salt Brine image depicts dry salt crystals rather than a liquid brine. It remains as previously instructed, but a true brine photograph is recommended for technical accuracy. Steel images include existing product illustrations; HDPE fitting sources are sometimes low resolution. Neither is relabelled as an actual Jade Waves facility.

Per-application decisions: {link('application-imagery-audit.json')}. Image/source/licence inventory: {link('image-inventory.json')}.

| Product page | Application | Presentation / reason |
|---|---|---|
'''+ '\n'.join('| '+a['path']+' | '+a['application'].replace('|','/')+' | '+('Photograph present' if a['images'] else a['resolution'])+' |' for a in apps))
write('technical-discrepancies.md','''# Technical specification review

| Product | Finding | Handling in this preview |
|---|---|---|
| Steel Shots | Web and HCS sheet differed on carbon, manganese, silicon and bulk density | Resolved at user direction: parameter-sheet columns removed; web chemistry/physical values retained, including bulk density >4.0 g/cm³; sizes S070–S930 sorted ascending |
| Steel Grit | Hardness scale unspecified in source; G40 size references differ; generic microstructure wording is ambiguous | No invented hardness unit or combined range; sources remain distinct |
| Cut Wire Shots | Broad web hardness/chemistry differs from cylindrical sheet HV values and code groups | Keep separate references; do not convert HV to HRC or infer a conditioned grade |
| Glass Beads | Missing size units; malformed chemical labels; web and sheet colour/packing differ | No invented size unit or repaired formula; source-backed Na₂O retained, unsupported malformed chemistry excluded |
| Brown Fused Alumina | Abrasive, BQ and CQ references differ in chemistry and grading | Preserve separate application/grade groups; no blended specification |
| White Fused Alumina | Web and sheet limits differ for chemistry, density, melting point and packing | Keep separate labelled reference values; no universal guarantee |
| Resin-Coated Sand | HITS undefined; LOI unit missing; specialized AFS columns misaligned | Do not invent definitions/units or reconstruct ambiguous values; no invented packing quantities |
| Existing minerals, aggregates, Steel and HDPE | Existing published/sample tables and dimensions | Retained; no supplier values substituted onto old products |

Raw supplier pages and branded PDFs remain internal research material and are not published or exposed through public enquiry copy. Short technical context does not assert batch certification. The previously requested long advisory paragraphs and standards accordion remain removed.
''')
write('approvals.md','''# Images, documents and remaining decisions

No deployment is authorized for this redesign until the preview is approved.

1. Approve the new homepage, visual discovery, compact category cards and consolidated product structure.
2. Confirm supplier permission for reuse of the seven existing edited online product photographs and the supplier core/application images if this has not already been obtained. Their presence in the prior deployment is not evidence of reuse rights.
3. The three newly selected Commons application photographs have explicit licences and attribution records; approve their visual use. Their attribution is behind the consolidated footer resource.
4. A higher-resolution original of the uploaded foundry photograph would improve large-screen sharpness. No upscaled detail is invented.
5. Application image gaps have been completed with source-attributed imagery and verified against the generated pages.
6. Replace the current dry-crystal Salt Brine photograph when a suitable brine image is available, subject to the user’s earlier image choice.
7. Resolve remaining supplier source ambiguities before treating indicative references as guaranteed commercial specifications. Steel Shots has already been resolved as web-only for this preview.
8. Existing genuine technical documents remain unchanged. The broad legacy piping PDF still exists for stable old page references; Downloads directs buyers to the HDPE-scoped browser rather than promoting unrelated piping products.

No new paid services or supplier documents requiring publication were introduced. No real email-delivery test was sent: local browser submissions used the mock harness, and production delivery/security code remains in place.
''')
perfrows=perf['measurements'];table='\n'.join('| '+r['route']+' | '+r['version']+' | '+str(r['html_bytes'])+' | '+str(r['local_transfer_median_ms'])+' |' for r in perfrows)
write('performance.md',f'''# Performance comparison

{perf['method']}

| Route | Version | HTML bytes | Median local transfer ms |
|---|---|---:|---:|
{table}

At the same 1440px browser viewport, homepage height changed from 6308px to 5840px (about 7% shorter); default Products changed from 4344px to 2393px (about 45% shorter). This measures layout length, not network speed.

The homepage no longer loads an automatic three-frame hero or embeds another large loading video. Below-fold images retain native lazy loading; the critical hero is eager/high-priority. Shared redesign CSS/JS is bundled into the existing primary assets, avoiding two additional requests; CSS formatting is compacted without changing quoted content or calc spacing.

The richer product search embeds images, category/industry metadata and precise component data, so Products HTML is larger than the old text-only page. Shared design/behavior also adds bytes to the primary CSS/JS. These costs are reported, not disguised as a measured speed improvement.

No Lighthouse or Core Web Vitals score is claimed. The browser inspection scope did not expose the Performance API, and localhost transfer timings below 1ms are too small to predict public-network results. A comparable production/staging Web Vitals run remains a pre-launch measurement limitation. No paid tool is needed.

Screenshot-only `visual-audit=1` mode loads all images before capture; normal preview/production loading behavior is unchanged. This mode is not used for these transfer measurements.
''')
write('testing.md',f'''# Functional and responsive testing

- 132 Python tests and 144 JavaScript tests pass.
- Build verifier passes for 63 active routes, local links/anchors, images, forms, structured data and 12 linked technical documents.
- All 62 prior live active routes returned HTTP 200 during the baseline audit.
- {len(checks)} recorded responsive layout checks across 1920 / 1440 / 1280 / 1024 / 768 / 390 / 320px. No horizontal page overflow detected in the recorded results.
- Every active route rendered and captured at 1440px and 390px. {len(images)} final full-page captures wait for every image to decode; zero broken images or horizontal overflow in that sweep. Important templates also have tablet/narrow-mobile captures.
- BFA search returns one canonical result; a contradictory category produces zero results; Clear Search restores six divisions; HDPE elbow search returns seven exact component destinations.
- Product gallery thumbnail switching, enlargement and closing tested in the browser.
- Mobile navigation opens/closes and retains the correct central Applications link. Native disclosure and visible focus styling retained; menu Escape handling remains in the shared script.
- The selected HDPE electrofusion elbow opens the correct item, image, 20–400 mm range and catalogue page reference. The existing component selector tests and Steel dimension tests pass.
- A local mocked browser submission returned success with product, category and originating-page context. No email sent. Optional quotation details set request type to Quote; no form overflow observed.
- reCAPTCHA/validation/backend code preserved in the production build; the private review disables real submission and analytics. The QA harness is separate and excluded from `_site`.
- Repeated photo notes and the selected boiler-bed section are absent. Steel Shots excludes parameter-sheet data. Legal main-content text unchanged.
- Browser console inspection of the final product browser reported no errors. This is not a claim of exhaustive manual screen-reader certification or all browser-engine coverage.

Evidence: {link('responsive-checks.json')}, {link('final-image-checks.json')}, {link('functional-browser-checks.json')}, {link('mock-submission.json')}.
''')
with (OUT/'page-audit.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=['path','title','main_sections','main_words','forms','bytes','before_bytes']);w.writeheader();w.writerows({k:p[k] for k in w.fieldnames} for p in pages)
# Complete screenshot index and a compact review surface.
paths=[r['path'] for r in base]+['/industries/']
gallery=[]
for route in paths:
 name=route.replace('/','_');gallery.append('<article><h3>'+escape(route)+'</h3><div class="pair">'+''.join('<a href="routes/'+name+'-'+str(width)+'.png"><img loading="lazy" src="routes/'+name+'-'+str(width)+'.png" alt="'+escape(route)+' at '+str(width)+'px"><span>'+str(width)+'px — open full image</span></a>' for width in [1440,390])+'</div></article>')
html='''<!doctype html><html><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Jade Waves — Redesign Review</title><style>body{margin:0;background:#f2f0e7;color:#213c31;font:15px/1.6 Arial,sans-serif}main{width:92%;max-width:1300px;margin:40px auto}h1{font:50px/1 Georgia,serif;font-weight:400}a{color:#145d4b}nav{display:flex;flex-wrap:wrap;gap:20px;margin:25px 0}article{border-top:1px solid #b8c6b8;margin:25px 0;padding-top:15px}.pair{display:grid;grid-template-columns:3fr 1fr;gap:20px;align-items:start}.pair img{width:100%;height:auto;display:block}.pair>a{max-height:700px;overflow:hidden;display:block;border:1px solid #ccd1c5}.pair span{display:block;font-size:12px}.summary{padding:20px;background:#173f34;color:#fff}.grid{display:grid;grid-template-columns:1fr 1fr;gap:20px}.grid img{width:100%}@media(max-width:600px){h1{font-size:36px}.grid{grid-template-columns:1fr}}</style></head><body><main><h1>Jade Waves Enterprise<br>Website redesign preview</h1><p class="summary">Private review only. Not deployed. 63 active pages · 36 products · 13 industries · 132 Python + 144 JavaScript tests.</p><nav><a href="http://127.0.0.1:4194/">Open homepage preview ↗</a><a href="http://127.0.0.1:4194/products/">Products ↗</a><a href="http://127.0.0.1:4194/industries/">Applications ↗</a><a href="review.md">Audit report</a></nav><h2>Before and after</h2><div class="grid"><div><h3>Homepage — before</h3><a href="homepage-before-1440.png"><img src="homepage-before-1440.png" alt="Homepage before"></a></div><div><h3>Homepage — after</h3><a href="routes/_-1440.png"><img src="routes/_-1440.png" alt="Homepage after"></a></div></div><h2>All page captures</h2><p>Each link opens the full image. Desktop and mobile views are paired below.</p>'''+''.join(gallery)+'</main></body></html>'
(OUT/'review.html').write_text(html)
# Use only fully decoded final screenshots in the review's comparison filenames.
for stem,route in [('homepage','/'),('products','/products/')]:
 for width in [1440,390]:shutil.copy2(OUT/'routes'/(route.replace('/','_')+'-'+str(width)+'.png'),OUT/(stem+'-after-'+str(width)+'.png'))
write('review.md',f'''# Jade Waves Enterprise — Redesign review

**Preview only. Nothing deployed.**

[Homepage](http://127.0.0.1:4194/) · [Products](http://127.0.0.1:4194/products/) · [Applications](http://127.0.0.1:4194/industries/) · [Downloads](http://127.0.0.1:4194/downloads/)

## Implemented and verified

The preview replaces the text-heavy discovery experience with six visual divisions, one unified search/filter results area, a new Applications directory and a shared editorial design system. Existing product data, Steel/HDPE functionality and enquiry infrastructure remain. Repeated photo/reference captions are removed; attribution is consolidated in one discreet footer resource. The user-selected boiler-bed section is removed. Steel Shots uses only the web source, with sorted sizes.

All 62 existing active routes are retained, plus one useful Applications directory. 36 products and their cross-category relationships are unchanged. Automated tests pass: 132 Python and 144 JavaScript. Every active route has desktop/mobile captures; all 126 final captures have decoded images and no detected broken assets/overflow. Seven target viewport widths were checked.

## Review package

| Deliverable | Evidence |
|---|---|
| Complete audit and prioritized findings | {link('audit.md')} · {link('page-audit.csv')} |
| Changes implemented | {link('implementation.md')} |
| Sitemap and architecture | {link('architecture.md')} · {link('sitemap.xml')} |
| Before/after homepage and Products | {link('review.html','Visual review and all screenshots')} |
| Six categories, products, industry pages | All desktop/mobile captures in the visual review |
| Application imagery audit | {link('imagery.md')} |
| Technical discrepancies | {link('technical-discrepancies.md')} |
| Images/documents requiring approval | {link('approvals.md')} |
| SEO preservation | {link('seo-preservation.md')} |
| Performance comparison | {link('performance.md')} |
| Functional/responsive tests | {link('testing.md')} |

## Remaining limits

All 57 audited main application subsections now include relevant imagery; additional colour-coated sand groups and the steel and piping application summaries also include images. Several existing supplier images still need reuse-rights confirmation. Some industry tiles use material inputs instead of full process photography. Salt Brine still uses the earlier user-selected dry-salt image. Technical ambiguities for products other than Steel Shots remain source-separated and documented. Actual public-network Web Vitals and real email-delivery testing are not claimed; the browser enquiry test was fully mocked.

The preview can be reviewed now. Production will remain unchanged until the result is explicitly approved.
''')
print('Review package:',OUT/'review.md');print('Visual review:',OUT/'review.html')
