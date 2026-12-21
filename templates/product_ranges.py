"""Approved product-range layouts and buyer tools. Production rendering is stdlib-only.

Images and the reviewed catalogue are precomputed assets; builds never read a
supplier PDF or temporary photo paths. Existing product URLs remain canonical.
"""
from html import escape
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import urlencode
import json
import re
from templates.piping_catalogue import GROUPS, APPLICATIONS
from templates import sitewide_seo, steel_products
ROOT = Path(__file__).resolve().parents[1]

def catalogue_index():
    return json.loads((ROOT/'assets/catalogues/fusion-piping-catalogue-index.json').read_text())

def entries():
    return json.loads((ROOT/'assets/product-ranges/catalogue.json').read_text())

def page_schema(site, title, path):
    page = {'@context':'https://schema.org','@type':'CollectionPage' if path in {'/products/','/downloads/',HDPE_PATH} else 'WebPage','name':title,'url':site.BASE_URL+path}
    schema = [page]
    if path == '/':
        schema.append({'@context':'https://schema.org','@type':'Organization','name':site.CONTACT['company'],'url':site.BASE_URL+'/','logo':site.BASE_URL+'/assets/jade-waves-logo-transparent.png','telephone':site.CONTACT['phone']})
    else:
        schema.append({'@context':'https://schema.org','@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Home','item':site.BASE_URL+'/'},{'@type':'ListItem','position':2,'name':title,'item':site.BASE_URL+path}]})
    if path == HDPE_PATH:
        schema.append({'@context':'https://schema.org','@type':'ItemList','name':'HDPE pipes, fittings and valves','itemListElement':[{'@type':'ListItem','position':i,'name':entry['name'],'url':site.BASE_URL+HDPE_PATH+'?item='+entry['id']+'#catalogue'} for i,entry in enumerate([e for e in entries() if e['material']=='HDPE'],1)]})
    return schema

HDPE_PATH = '/products/hdpe-pipes-fittings/'
HDPE_PAGES = {
    '/products/hdpe-pipes/': {
        'name': 'HDPE Pipes', 'group': 'Pipes', 'image': 'p04-00',
        'description': 'Source HDPE pipes from India in catalogue sizes 16–630 mm. Confirm the material grade, SDR, pressure rating and jointing requirements for your project.',
        'intro': 'HDPE pipe sizes from 16–630 mm, selected to match your grade, SDR and service requirements.',
        'selection': 'Start with the outside diameter, required length, material grade and SDR / pressure rating. Share the conveyed fluid, operating temperature, installation conditions and joining method so the pipe specification can be reviewed.',
        'detail': 'The catalogue lists water supply, sewage, irrigation, gas distribution, mining and industrial fluid transport as HDPE application areas. Suitability and any required approvals must be confirmed for the selected pipe and service.',
    },
    '/products/hdpe-butt-fusion-fittings/': {
        'name': 'HDPE Butt-Fusion Fittings', 'group': 'Butt fusion fittings', 'image': 'p08-10',
        'description': 'Source HDPE butt-fusion fittings from India: elbows, tees, reducers, end caps, stub ends and flanges. Review item sizes and catalogue references before enquiry.',
        'intro': 'Elbows, tees, reducers, end caps and flange connections for HDPE piping requirements.',
        'selection': 'Specify the fitting type, pipe outside diameter, wall thickness or SDR, required pressure rating and mating connection. Butt fusion uses controlled heating and pressure to join compatible pipe and fitting ends; the jointing procedure must match the selected system.',
        'detail': 'The range includes long- and short-neck stub ends, tail pieces, flanges, end caps, moulded elbows, tees and reducers. Sizes below retain the catalogue’s inch notation; confirm the corresponding pipe dimensions and connection before ordering.',
    },
    '/products/hdpe-electrofusion-fittings/': {
        'name': 'HDPE Electrofusion Fittings', 'group': 'Electrofusion fittings', 'image': 'p12-08',
        'description': 'Source HDPE electrofusion couplers, elbows, tees, reducers, saddles and tapping tees from India. Compare catalogue sizes and confirm pipe and equipment compatibility.',
        'intro': 'Couplers, elbows, tees, reducers and saddle connections with item-specific catalogue sizes.',
        'selection': 'Share the fitting type, pipe outside diameter, pipe grade and SDR / pressure rating. Electrofusion fittings use electrical resistance elements to form the joint. Confirm compatibility with the selected pipe, fusion equipment and installation procedure.',
        'detail': 'Catalogue sizes vary by fitting: couplers are listed at 20–630 mm, elbows and equal tees at 20–400 mm, and saddles and tapping tees at 63–315 mm. Use the item list for the exact catalogue reference.',
    },
}
SEO_NAMES = {'silica-sand': 'Silica Sand', 'silica-flour': 'Silica Flour', 'quartz-sand-for-ceramics': 'Quartz Sand, Grits & Powder', 'bentonite': 'Bentonite', 'kaolin--china-clay': 'Kaolin & China Clay', 'talc': 'Talc Powder', 'feldspar': 'Potash & Soda Feldspar', 'salt': 'Industrial Salt', 'fly-ash': 'Fly Ash', 'copper-slag': 'Copper Slag Abrasive', 'rubber-granules': 'Rubber Granules', 'pebbles': 'Decorative Pebbles', 'colour-coated-silica-sand': 'Colour-Coated Silica Sand', 'glass-chips': 'Glass Chips', 'grout-sand': 'Grouting Sand', 'marble-chips': 'Marble Chips'}
INDUSTRIES = {'Ceramics & sanitaryware': ['quartz-sand-for-ceramics', 'feldspar', 'kaolin--china-clay', 'talc', 'silica-flour'], 'Glass manufacturing': ['silica-sand', 'quartz-sand-for-ceramics', 'feldspar'], 'Construction & infrastructure': ['silica-sand', 'fly-ash', 'bentonite', 'silica-flour', 'copper-slag', 'quartz-sand-for-ceramics', 'rubber-granules'], 'Foundry & surface preparation': ['silica-sand', 'bentonite', 'copper-slag'], 'Paints, coatings & fillers': ['kaolin--china-clay', 'talc', 'silica-flour', 'silica-sand', 'grout-sand'], 'Water treatment': ['silica-sand', 'salt', 'bentonite'], 'Drilling & sealing': ['bentonite', 'silica-flour'], 'Decorative finishes': ['pebbles', 'marble-chips', 'glass-chips', 'colour-coated-silica-sand', 'grout-sand'], 'Sports & surface systems': ['rubber-granules', 'silica-sand'], 'Chemical processing & industrial salt': ['salt']}



class Renderer:
    def __init__(self,g):
        self.site = SimpleNamespace(**g)
        self.root = ROOT
        decorative = {'pebbles','marble-chips','glass-chips','colour-coated-silica-sand','grout-sand','rubber-granules'}
        self.minerals = [p for p in self.site.CATALOGUE_PRODUCTS if p['slug'] not in decorative]
        self.surfaces = [p for p in self.site.CATALOGUE_PRODUCTS if p['slug'] in decorative]

    def document(self, title, path, content, seo_title=None, description=None):
        nav = self.site.nav_html()
        body = nav + '<main class="ml-main" id="main-content">' + content + '</main>' + self.site.footer_html()
        if 'assets/product-ranges/hdpe-pipes.webp' in content:
            credit = '<a class="range-image-credit" href="/assets/product-ranges/hdpe-pipes-license.txt" target="_blank" rel="noopener" title="Photograph by Deeptarpara, CC BY-SA 4.0; resized and displayed as a crop">HDPE photo credit ↗</a>'
            body = body.replace('<nav class="footer-legal"', credit + '<nav class="footer-legal"', 1)
        html = self.site.page_shell(seo_title or title + ' | Jade Waves Enterprise', description or title, path, body, page_schema(self.site, title, path), 'page-ledger page-product-ranges')
        return html.replace('</head>', '<script defer src="assets/product-ranges/catalogue.js"></script></head>')

    def hero(self, title, copy, image, alt, action='Explore products', href='/products/#product-ranges', modifier='', source_set=''):
        description = f'<p class="ml-hero-description">{escape(copy)}</p>' if copy else ''
        width, height = (1280,720) if image.endswith('packing-yard.webp') else (1200,1600) if image.endswith('hdpe-pipes.webp') else (647,288)
        responsive = f' width="{width}" height="{height}"' + (f' srcset="{source_set}" sizes="100vw"' if source_set else '')
        return f'<section class="ml-hero {modifier}" aria-labelledby="page-heading">\n      <img class="ml-hero-media" src="{image}"{responsive} alt="{escape(alt)}" fetchpriority="high" loading="eager">\n      <div class="ml-hero-overlay" aria-hidden="true"></div><div class="ml-container ml-hero-content"><div class="ml-hero-copy" data-reveal>\n      <p class="ml-eyebrow ml-brand-line">Jade Waves Enterprise</p>\n      <h1 id="page-heading">{title}</h1>{description}\n      <div class="ml-actions"><a class="button button--dark" href="{href}">{escape(action)} ↗</a></div></div></div></section>'

    def ranges(self, introduction=False):
        definitions = [('01', 'Industrial minerals', 'Industrial Minerals & Raw Materials', '/assets/quartz-lumps-texture.jpg', 'Close-up of natural white quartz lumps', '/products/#industrial-minerals'), ('02', 'Surface and Landscape Materials', 'Surface and Landscape Materials', self.site.PRODUCT_VISUALS['marble-chips']['hero'], 'Marble chip colour reference', '/products/#decorative-range'), ('03', 'HDPE pipes & fittings', 'HDPE Pipes & Fittings', '/assets/product-ranges/hdpe-pipes.webp', 'Close-up of black HDPE pipes with blue stripes', HDPE_PATH), ('04', 'Steel products', 'Steel Products', '/assets/steel/hr-cr-steel-plates.png', 'Stacked steel plates from the steel product range', '/products/steel/')]
        intro = '<div class="range-company-intro" data-reveal>\n      <div><p class="ml-eyebrow">Based in Ahmedabad, India</p><h2>Find your<br>product range.</h2></div>\n      <p>As an industrial minerals supplier and raw materials exporter from India, we align products, technical references, packing and shipment details with your requirements.</p>\n      </div>' if introduction else ''
        dimensions = {'/assets/quartz-lumps-texture.jpg':(829,540), self.site.PRODUCT_VISUALS['marble-chips']['hero']:(717,714), '/assets/product-ranges/hdpe-pipes.webp':(1200,1600), '/assets/steel/hr-cr-steel-plates.png':(627,418)}
        catalogue_link = '<div class="range-download-row"><a href="/assets/catalogues/jade-waves-fusion-piping-catalogue.pdf" type="application/pdf" target="_blank" rel="noopener">Download piping catalogue <span aria-hidden="true">↗</span></a></div>'
        return '<section class="ml-section range-section" id="product-ranges" aria-label="Product ranges"><div class="ml-container">' + intro + (self.search_form('home') if introduction else '') + '<div class="range-grid">' + ''.join((f'<a class="range-block" href="{href}" aria-label="Explore {escape(full_name)}" data-reveal><div class="range-image"><img src="{image}" alt="{escape(alt)}" width="{dimensions[image][0]}" height="{dimensions[image][1]}" loading="lazy"></div><div class="range-caption"><span class="range-number" aria-hidden="true">{number}</span><h2>{escape(name)}</h2><span class="range-arrow" aria-hidden="true">↗</span></div></a>' for number, name, full_name, image, alt, href in definitions)) + '</div>' + catalogue_link + '</div></section>'

    def search_form(self, location):
        return f'<form class="product-search-form" data-product-search method="get" action="/products/#search-products" role="search" aria-label="Product search">\n      <label for="{location}-product-query">Search products</label><div class="product-search-field"><input id="{location}-product-query" type="search" name="q" maxlength="120" placeholder="Try silica sand, HDPE or an elbow fitting" enterkeyhint="search" data-search-query>\n      <button class="button button--dark" type="submit">Search <span aria-hidden="true">↗</span></button></div></form>'

    def search_index(self, entries):
        index = []
        for product in self.site.CATALOGUE_PRODUCTS:
            slug = product['slug']
            aliases = {'kaolin--china-clay': 'china clay', 'grout-sand': 'grouting sand', 'salt': 'industrial salt iodized iodised', 'rubber-granules': 'rubber crumb'}.get(slug, '')
            index.append({'name': SEO_NAMES[slug], 'detail': product['family'], 'keywords': ' '.join([product['name'], slug, aliases, *product['applications']]), 'href': f'/products/{slug}/'})
        for item in entries:
            index.append({'name': item['name'], 'detail': item['material'] + ' · ' + item['group'] + ' · ' + item['size'], 'keywords': item['material'].replace('-', '') + ' ' + item['group'], 'href': HDPE_PATH + '?' + urlencode({'item': item['id']}) + '#catalogue'})
        for p in steel_products.PRODUCTS:
            index.append({"name":p["name"],"detail":"Steel products", "keywords":"steel mild steel MS TMT GI HDGI reinforcement "+p["intro"]+" "+" ".join(v for k,v in p["specs"]),"href":"/products/steel/#"+p["slug"]})
        return index

    def product_search(self, entries):
        data = json.dumps(self.search_index(entries), ensure_ascii=False).replace('<', '\\u003c')
        return '<section class="ml-section product-search-section" id="search-products" aria-labelledby="product-search-heading"><div class="ml-container" data-search-browser>\n      <h1 id="product-search-heading">Industrial Minerals &amp; Materials Supplier from India</h1><p>Jade Waves is an industrial minerals and materials supplier from India, with surface and landscape materials and industrial piping products for international buyers. Select a product and review its application and technical references.</p>' + self.search_form('directory') + '\n      <div class="product-search-results" data-search-panel hidden><div class="product-search-status"><p role="status" aria-live="polite" data-search-status></p><button type="button" data-search-clear>Clear search</button></div>\n      <ul data-search-results aria-label="Matching products"></ul><button class="ml-text-link search-more" type="button" data-search-more hidden>Show more results ↓</button></div>\n      <noscript><p>Use the product directory below, or browse the full piping catalogue. Search requires JavaScript.</p></noscript>\n      <script type="application/json" id="product-search-data">' + data + '</script></div></section>'

    def buyer_resources(self):
        questions = [('Can I request a sample?', 'Share the product, grade and application. Sample availability, quantity and delivery arrangements are confirmed for the selected product.', '#contact', 'Ask about a sample'), ('What packing details should I confirm?', 'Confirm the packing format, order quantity, unloading requirements and delivery destination. Mineral product pages list available bag options; packing is agreed for the selected product.', '/products/', 'Check your product'), ('What do you need for a quotation?', 'Send the product, application, specification or size, quantity and destination. For surface and landscape materials, include the colour; for piping, include the material, connection type and required rating where known.', '#contact', 'Prepare your enquiry')]
        faq = ''.join((f'<details class="buyer-faq"><summary>{escape(question)}</summary><p>{escape(answer)} <a href="{escape(href)}">{escape(label)} <span aria-hidden="true">↗</span></a></p></details>' for question, answer, href, label in questions))
        return '<section class="ml-section home-buyer-resources" id="buyer-resources"><div class="ml-container buyer-resources-layout">\n      <div data-reveal><p class="ml-eyebrow">Buyer resources</p><h2>Buying details.</h2><a class="buyer-download-link" href="/downloads/">Catalogues &amp; technical downloads <span aria-hidden="true">↗</span></a><p class="buyer-download-caption">Product catalogues and mineral parameter sheets.</p></div>\n      <div aria-label="Samples, packing and quotations">' + faq + '</div></div></section>'

    def downloads(self, catalogue):
        rows = []
        for product in self.site.CATALOGUE_PRODUCTS:
            slug = product['slug']
            links = product.get('parameter_docs', [])
            if not links:
                continue
            for _, href in links:
                assert (self.root / href.lstrip('/')).is_file(), href
            rows.append('<div class="download-product"><h3>' + escape(SEO_NAMES[slug]) + '</h3><div>' + ''.join((f'''<a href="{escape(href)}" type="application/pdf" target="_blank" rel="noopener" aria-label="{escape(product['name'] + ': ' + label)} (PDF)">{escape(label)} <span aria-hidden="true">↗</span></a>''' for label, href in links)) + '</div></div>')
        content = '<section class="range-intro"><div class="ml-container"><p class="ml-eyebrow">Buyer resources</p><h1>Catalogues &amp;<br>technical documents.</h1><p>Review industrial mineral technical data sheets, mineral TDS and product specifications. Published parameter sheets identify material references; request current certificates of analysis for the selected lot where available and agreed.</p></div></section>\n      <section class="ml-section download-section" id="catalogues"><div class="ml-container"><p class="ml-eyebrow">Product catalogue</p>'
        content += f"""<a class="download-catalogue" href="/{catalogue['pdf']}" type="application/pdf" target="_blank" rel="noopener"><span>Pipes, fittings &amp; valves</span><span class="download-file-meta">PDF · 33 pages · 19.4 MB <span aria-hidden="true">↗</span></span></a>"""
        content += '<p><a href="/assets/tds/bentonite-technical-data-sheet.pdf">Bentonite drilling and piling technical data sheet</a> · <a href="/products/bentonite/">Bentonite supplier from India: application-specific grades</a></p></div></section><section class="ml-section download-section" id="technical-documents"><div class="ml-container"><h2>Technical references.</h2><p class="download-reference-note">Review the published mineral parameter sheets and confirm the applicable grade before ordering.</p><div class="download-products">' + ''.join(rows) + '</div><p class="piping-note">For products without a published sheet, email us with the material and specification you need.</p></div></section>' + self.contact()
        return self.document('Catalogues & Technical Downloads', '/downloads/', content, seo_title='Mineral Technical Data Sheets & Product Specifications | Jade Waves', description='Review industrial mineral technical data sheets, grade parameter references and the piping catalogue. Confirm current COA and specification requirements.')

    def hdpe_links(self, current=None):
        links = [(HDPE_PATH, 'All pipes & fittings')] + [(path, item['name']) for path, item in HDPE_PAGES.items()]
        return '<nav class="hdpe-range-links" aria-label="HDPE product ranges">' + ''.join(f'<a href="{path}"' + (' aria-current="page"' if path == current else '') + f'>{escape(name)} <span aria-hidden="true">↗</span></a>' for path, name in links) + '</nav>'

    def hdpe_product(self, path):
        product = HDPE_PAGES[path]
        items = [item for item in entries() if item['material'] == 'HDPE' and item['group'] == product['group']]
        photo = next(item for item in items if item['id'] == product['image'])
        content = self.hero(escape(product['name']) + '<br>Supplier from India', product['intro'], '/assets/product-ranges/hdpe-pipes.webp', 'Close-up of black HDPE pipes with blue stripes', 'View sizes & products', '#listed-products', modifier='hdpe-product-hero')
        content += '<section class="ml-section hdpe-product-content"><div class="ml-container">' + self.hdpe_links(path)
        content += '<div class="hdpe-selection"><div data-reveal><p class="ml-eyebrow">Product selection</p><h2>Specify the connection.</h2><p>' + escape(product['selection']) + '</p><p>' + escape(product['detail']) + '</p></div>'
        content += f'<figure data-reveal><img src="/{photo["src"]}" width="{photo["width"]}" height="{photo["height"]}" alt="{escape(photo["name"])} — HDPE catalogue reference" loading="lazy" decoding="async"><figcaption>{escape(photo["name"])} · Catalogue page {photo["page"]}</figcaption></figure></div>'
        rows = ''.join(f'<tr><th scope="row"><a href="{HDPE_PATH}?item={item["id"]}#catalogue">{escape(item["name"])} ↗</a></th><td>{escape(item["size"])}</td><td><a href="/assets/catalogues/jade-waves-fusion-piping-catalogue.pdf#page={item["page"]}" target="_blank" rel="noopener" aria-label="{escape(item["name"])}: catalogue page {item["page"]} (PDF)">{item["page"]} ↗</a></td></tr>' for item in items)
        content += '<div id="listed-products" class="hdpe-product-list"><p class="ml-eyebrow">Catalogue references</p><h2>Listed products &amp; sizes.</h2><div class="catalogue-scroll"><table class="catalogue-table"><thead><tr><th>Product</th><th>Listed size</th><th>PDF page</th></tr></thead><tbody>' + rows + '</tbody></table></div><p class="piping-note">Sizes are catalogue references. Confirm availability, dimensional compatibility, grade, rating and applicable approvals for the selected item.</p></div></div></section>'
        content += self.contact(product['name'])
        html = self.document(product['name'] + ' Supplier from India', path, content, seo_title=product['name'] + ' Supplier India | Jade Waves', description=product['description'])
        # Collection pages describe the range without inventing prices or reviews.
        schema = page_schema(self.site, product['name'] + ' Supplier from India', path)
        schema[0]['@type'] = 'CollectionPage'
        schema[1]['itemListElement'].insert(1, {'@type':'ListItem', 'position':2, 'name':'HDPE Pipes & Fittings', 'item':self.site.BASE_URL+HDPE_PATH})
        schema[1]['itemListElement'][-1]['position'] = 3
        schema.append({'@context':'https://schema.org','@type':'ItemList','name':product['name'],'itemListElement':[{'@type':'ListItem','position':i,'name':item['name'],'url':self.site.BASE_URL+HDPE_PATH+'?item='+item['id']+'#catalogue'} for i,item in enumerate(items,1)]})
        return re.sub(r'<script type="application/ld\+json">.*?</script>', lambda _: '<script type="application/ld+json">' + json.dumps(schema).replace('<','\\u003c') + '</script>', html, count=1, flags=re.S)

    def industries(self):
        sectors = [('Ceramics & sanitaryware', 'Quartz · Feldspar · Kaolin', 'Ceramics & sanitaryware', '<path d="M18 7h12m-10 0v8c0 5-8 9-8 17a12 12 0 0 0 24 0c0-8-8-12-8-17V7M15 25h18M13 33h22"/>'), ('Glass manufacturing', 'Silica sand · Quartz', 'Glass manufacturing', '<path d="m9 13 22-7v28l-22 8Zm8 0 22 5v24l-22-5M23 17l-5 9m10-10-9 16"/>'), ('Construction', 'Sand · Fly ash · Bentonite', 'Construction & infrastructure', '<path d="M7 42V17h19v25m0-32h15v32M12 23h3m5 0h2m-10 7h3m5 0h2m-10 7h3m5 0h2m11-19h3m-3 8h3m-3 8h3M4 42h40"/>'), ('Decorative surfaces', 'Stone · Glass chips · Coloured sand', 'Decorative finishes', '<path d="M7 7h34v34H7ZM7 24h34M24 7v34M10 10l11 11m6 6 11 11M10 38l11-11m6-6 11-11"/>'), ('Piping applications', 'Pipes · Fittings · Valves', None, '<path d="M5 20h17V7h8v13h13v8H30v15h-8V28H5M5 16v16m34-16v16M18 7h16M18 39h16"/>')]
        links = []
        for name, materials, application, drawing in sectors:
            href = '/products/?' + urlencode({'industry': application}) + '#product-directory' if application else HDPE_PATH + '#catalogue'
            links.append(f'<a class="home-industry" href="{escape(href)}" data-reveal>\n          <svg viewBox="0 0 48 48" width="48" height="48" fill="none" stroke="currentColor" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{drawing}</svg>\n          <h3>{escape(name)}</h3><p>{escape(materials)}</p><span class="home-industry-arrow" aria-hidden="true">↗</span></a>')
        return '<section class="ml-section home-industries" id="industries" aria-labelledby="industry-heading"><div class="ml-container">\n      <div class="home-industry-heading" data-reveal><p class="ml-eyebrow">Industries we serve</p><h2 id="industry-heading">Start with your application.</h2></div>\n      <div class="home-industry-grid">' + ''.join(links) + '</div></div></section>'

    def home_dispatch(self):
        return '<section class="ml-section home-dispatch" id="dispatch-footage" aria-labelledby="dispatch-heading"><div class="ml-container">\n      <div class="ml-section-head"><div><p class="ml-eyebrow">Packing &amp; dispatch</p><h2 id="dispatch-heading">From the loading yard.</h2></div><a class="ml-text-link" href="/operations/">See operations <span aria-hidden="true">↗</span></a></div>\n      <div class="home-dispatch-media"><figure data-reveal><video controls muted playsinline preload="none" width="1280" height="720" poster="/assets/jcb-poster.jpg" aria-label="Loading activity during cargo preparation"><source src="/assets/jcb.mp4" type="video/mp4"><a href="/assets/jcb.mp4">Watch the cargo preparation video</a></video><figcaption>Loading activity during cargo preparation</figcaption></figure>\n      <figure data-reveal><img src="/assets/product-ranges/container-bags.webp" srcset="/assets/product-ranges/container-bags-768.webp 768w, /assets/product-ranges/container-bags.webp 1280w" sizes="(max-width: 800px) 92vw, 44vw" alt="White bags stacked inside an open blue shipping container" width="1280" height="1280" loading="lazy" decoding="async"><figcaption>Bagged material loaded into a container</figcaption></figure></div></div></section>'

    def home_process(self):
        steps = [('Your requirement', 'Share the product, application, quantity and destination.'), ('Product selection', 'Align the grade, size, colour or connection type for your application.'), ('Technical review', 'Review available documents and agree any sample requirements.'), ('Packing & dispatch', 'Confirm packing, shipment terms and documents before loading.')]
        rows = ''.join((f'<li class="ml-process-step" data-reveal><span>{number:02d}</span><h3>{escape(name)}</h3><p>{escape(copy)}</p></li>' for number, (name, copy) in enumerate(steps, 1)))
        return '<section class="ml-section home-supply-process" id="process"><div class="ml-container"><div class="ml-section-head"><div><p class="ml-eyebrow">How we work</p><h2>From requirement to dispatch.</h2></div></div><ol class="ml-process">' + rows + '</ol></div></section>'

    def contact(self, product=None):
        href = 'mailto:deep@jadewavesenterprise.com'
        if product:
            href += '?' + urlencode({'subject': product + ' requirement', 'body': 'Product: ' + product + '\nSpecification / size:\nQuantity:\nDelivery destination:\n'})
        return '<section class="ml-section" id="contact"><div class="ml-container export-contact"><div><p class="ml-eyebrow">Export desk</p><h2>Tell us what you need.</h2><p>Share the product, specification, quantity and destination.</p></div><a class="button button--dark" href="' + escape(href) + '">Email your requirement ↗</a></div></section>'

    def market_strip(self):
        """List enquiry markets without asserting completed shipment history."""
        regions = [('Gulf', ('UAE', 'Saudi Arabia', 'Oman', 'Qatar', 'Bahrain')),
                   ('Southeast Asia', ('Vietnam', 'Thailand', 'Philippines', 'Malaysia', 'Singapore')),
                   ('Indian Ocean', ('Mauritius', 'Maldives')),
                   ('East & Southern Africa', ('Tanzania', 'Mozambique', 'Kenya'))]
        groups = ''.join('<div class="market-region"><h3>'+escape(region)+'</h3><ul aria-label="'+escape(region)+' markets open for enquiries">'+''.join('<li>'+escape(country)+'</li>' for country in countries)+'</ul></div>' for region, countries in regions)
        return '<section class="ml-section home-markets market-regions" id="markets" aria-labelledby="market-heading"><div class="ml-container"><div class="market-introduction"><p class="ml-eyebrow">Markets open for enquiries</p><h2 id="market-heading">From India.<br>Let’s discuss your destination.</h2><p class="market-description">Explore material supply enquiries for your market.</p></div><div class="market-region-grid">'+groups+'</div><div class="market-action"><a class="button button--light" href="/export-markets/">Discuss Your Destination <span aria-hidden="true">↗</span></a></div></div></section>'

    def product_rows(self, products):
        rows = []
        for product in products:
            slug = product['slug']
            tags = '|'.join((label for label, slugs in INDUSTRIES.items() if slug in slugs))
            visual = self.site.PRODUCT_VISUALS[slug]
            rows.append(f'''<a class="product-index-row" href="/products/{slug}/" data-product-industries="{escape(tags)}"><img src="{visual.get('thumb', visual['hero'])}" alt="" width="60" height="60" loading="lazy"><div><h3>{escape(SEO_NAMES[slug])}</h3><p>{escape(' / '.join(product['applications'][:2]))}</p></div><span aria-hidden="true">↗</span></a>''')
        return ''.join(rows)

    def portfolio(self, entries):
        content = self.product_search(entries)
        options = '<option value="all">All applications</option>' + ''.join((f'<option value="{escape(label)}">{escape(label)}</option>' for label in INDUSTRIES))
        content += f'<section class="ml-section" id="product-directory"><div class="ml-container"><div class="ml-section-head"><div><p class="ml-eyebrow">Product directory</p><h2>Find the material for your process.</h2></div></div><div class="industry-toolbar"><label for="industry-choice">Browse by application<select id="industry-choice" data-industry disabled>{options}</select></label><p role="status" aria-live="polite" data-industry-count>16 products · piping systems listed separately</p></div>'
        compatibility = ''.join((f'''<span id="{f['id']}"></span>''' for f in self.site.PRODUCT_FAMILIES if f['id'] not in {'decorative-range', 'rubber-surface-media'}))
        content += '<div id="industrial-minerals" data-directory-group>' + compatibility + '<p class="ml-eyebrow">Industrial Minerals & Raw Materials</p>' + self.product_rows(self.minerals) + '</div>'
        content += '<div id="decorative-range" data-directory-group style="margin-top:3rem"><span id="decorative-stone"></span><span id="rubber-surface-media"></span><p class="ml-eyebrow">Surface and Landscape Materials</p>' + self.product_rows(self.surfaces) + '</div>'
        content += '<p class="piping-note">Application groupings help you find a product. Confirm the selected grade and suitability for your process.</p></div></section>' + self.contact()
        return self.document('Minerals, Surface and Landscape Materials & HDPE Pipes', '/products/', content, seo_title='Industrial Minerals & Materials Supplier India | Jade Waves', description='Browse industrial minerals, surface and landscape materials and HDPE pipes and fittings from India. Find products by application and review technical references.')

    def piping(self, entries, catalogue):
        first = entries[0]
        # Lead with recognisable HDPE parts, then retain catalogue order for the rest.
        featured = [product["image"] for product in HDPE_PAGES.values()] + ["p11-10", "p05-15", "p13-09"]
        by_id = {item["id"]: item for item in entries}
        ordered = [by_id[key] for key in featured] + [item for item in entries if item["id"] not in featured]
        cards = []
        for item in ordered:
            name, material, group = (escape(item[key]) for key in ("name", "material", "group"))
            photo = (f'<img loading="lazy" decoding="async" src="/{item["src"]}" alt="" width="{item["width"]}" height="{item["height"]}">'
                     if not item["note"] else '<span class="pipe-photo-note">Image pending confirmation</span>')
            cards.append(f'''<a class="pipe-card" href="{HDPE_PATH}?item={item["id"]}#catalogue" data-group="{group}" data-material="{material}">
              <div class="pipe-card-photo">{photo}</div><div class="pipe-card-description"><small>{material} · {group}</small>
              <h3>{name}</h3><p>{escape(item["size"])}</p></div></a>''')
        materials = sorted({item["material"] for item in entries})
        categories = ('All products', 'Pipes', 'Fittings', 'Valves', 'Accessories', 'Equipment')
        shortcuts = ''.join(f'<button type="button" data-category="{label}" aria-pressed="{str(i == 0).lower()}">{label}</button>' for i, label in enumerate(categories))
        groups = ''.join(f'<option>{escape(group)}</option>' for group in GROUPS if group.endswith('fittings'))
        material_options = ''.join(f'<option>{escape(material)}</option>' for material in materials)
        content = f'''<section class="pipe-directory ml-container" id="catalogue">
          <div class="pipe-directory-heading"><div><p class="ml-eyebrow">Piping catalogue</p><h1>HDPE Pipes &amp; Fittings Supplier from India</h1>
          <p>Jade Waves is an HDPE pipes and fittings supplier and exporter from India. Browse pipes, butt-fusion and electrofusion fittings, then confirm grade, SDR, pressure rating and connection requirements for your project.</p></div>
          <a class="ml-text-link" href="/{catalogue['pdf']}" target="_blank" rel="noopener">Download catalogue (PDF) ↗</a></div>
          <div id="pipe-grid-top"><div class="pipe-filters" hidden>
          <div class="pipe-categories" role="group" aria-label="Product category">{shortcuts}</div>
          <label>Find a product<input type="search" id="pipe-find" placeholder="Search pipes, couplers, elbows…" maxlength="120"></label>
          <label id="pipe-fitting-filter" hidden>Connection<select id="pipe-type-filter"><option value="">All connections</option>{groups}</select></label>
          <label>Material<select id="pipe-material-filter"><option value="">All materials</option>{material_options}</select></label></div>
          <div class="pipe-result-line"><p role="status" id="pipe-result-count">{len(entries)} products</p><button type="button" id="pipe-reset" hidden>Clear filters</button></div>
          <noscript><p>Browse the listed sizes below. Open the PDF catalogue for individual references.</p></noscript><div class="pipe-grid">{''.join(cards)}</div></div></section>'''
        options = ''.join((f'<option>{escape(group)}</option>' for group in GROUPS if any((e['group'] == group and e['material'] == 'HDPE' for e in entries))))
        content += f'''<section class="ml-section pipe-item-detail" id="pipe-detail" hidden><div class="ml-container"><a href="{HDPE_PATH}#pipe-grid-top" class="ml-text-link">← Browse all {len(entries)} products</a>
      <div class="piping-browser" data-piping-browser role="region" aria-roledescription="carousel" aria-label="HDPE and other piping product catalogue" tabindex="0">\n      <div class="piping-stage"><figure data-pipe-stage role="group" aria-roledescription="slide" aria-label="1 of 1: HDPE pipe"><img data-pipe-photo src="/{first['src']}" alt="HDPE pipe — catalogue product reference" width="{first['width']}" height="{first['height']}" loading="lazy" decoding="async"></figure>\n      <div class="piping-control-row" data-pipe-controls hidden><span data-pipe-counter>01 / 01</span><div><button type="button" data-pipe-prev aria-label="Previous product">←</button><button type="button" data-pipe-next aria-label="Next product">→</button></div></div></div>\n      <div class="piping-selection"><div class="piping-selects"><label for="pipe-scope">Catalogue range<select id="pipe-scope" data-pipe-scope disabled><option value="hdpe">HDPE Pipes &amp; Fittings</option><option value="other">Other Piping Materials</option></select></label>\n      <label for="pipe-group">Product type<select id="pipe-group" data-pipe-group disabled>{options}</select></label>\n      <label for="pipe-material">Material<select id="pipe-material" data-pipe-material disabled><option>HDPE</option></select></label>\n      <label for="pipe-item">Product<select id="pipe-item" data-pipe-item disabled><option value="{first['id']}">HDPE pipe</option></select></label></div>\n      <h3 data-pipe-title>{first['name']}</h3><dl><div><dt>Material</dt><dd data-pipe-material-name>HDPE</dd></div><div><dt>Listed sizes</dt><dd data-pipe-size>{first['size']}</dd></div><div><dt>Reference</dt><dd data-pipe-reference>Catalogue page {first['page']}</dd></div></dl>\n      <a class="button button--dark" data-pipe-email href="mailto:deep@jadewavesenterprise.com?subject=HDPE%20pipe%20requirement">Enquire about this product ↗</a>\n      <p class="piping-note">Confirm the exact size, material grade, SDR / pressure rating, jointing method and service conditions before ordering. Catalogue images are product references, not project or certification evidence.</p>\n      <p class="piping-note" data-pipe-note></p>\n      <p class="piping-note" role="status" aria-live="polite" aria-atomic="true" data-pipe-status></p></div></div>\n      <noscript><p>Browse the full item list below or open the catalogue. Interactive selection requires JavaScript.</p></noscript>'''
        content += '<details class="catalogue-details"><summary>HDPE application references</summary><p>' + escape(' · '.join(APPLICATIONS['HDPE'])) + '</p><p class="piping-note">Confirm the selected grade, approvals and operating conditions for the intended service.</p></details>'
        content += '</div></section><div class="ml-container">' + self.hdpe_links(HDPE_PATH) + '</div>'
        sectors = '<details class="catalogue-details"><summary>Application sectors in the catalogue</summary><p>Chemical processing · Water treatment · Pharmaceuticals · Food &amp; beverages · Irrigation · Textile industries · HVAC systems · General industry</p></details>'
        content += '<section class="ml-section" id="other-piping-materials"><div class="ml-container"><div class="ml-section-head"><div><p class="ml-eyebrow">Across the full catalogue</p><h2>Other Piping Materials.</h2><p>Choose a material in the catalogue to see its listed products. Accessories and joining equipment have their own category filters.</p></div></div><div class="piping-application-list">' + ''.join((f'<div><h3>{escape(material)}</h3><ul>' + ''.join((f'<li>{escape(application)}</li>' for application in applications)) + '</ul></div>' for material, applications in APPLICATIONS.items() if material != 'HDPE')) + '</div><p class="piping-note">Applications listed in the catalogue are selection starting points. Material compatibility, approvals and operating limits must be verified for the specific product and service.</p>' + sectors + '</div></section>'
        methods = [('Butt fusion', 'Pipe ends are joined using controlled heating and pressure.'), ('Electrofusion', 'Electrical resistance elements heat the fitting to form the joint.'), ('Socket fusion', 'Pipe and socket are heated, then joined by insertion.'), ('Compression', 'Mechanical connections for compatible PE pipe systems without heat fusion.')]
        content += '<section class="ml-section"><div class="ml-container"><div class="ml-section-head"><div><p class="ml-eyebrow">Jointing options</p><h2>Match the connection to the system.</h2></div></div><div class="piping-methods">' + ''.join((f'<div><h3>{name}</h3><p>{copy}</p></div>' for name, copy in methods)) + '</div></div></section>' + sitewide_seo.hdpe_content() + self.contact()
        data = json.dumps(entries, ensure_ascii=False).replace('<', '\\u003c')
        content += '<script type="application/json" id="piping-data">' + data + '</script><script defer src="/assets/product-ranges/piping-grid.js"></script>'
        html = self.document('HDPE Pipes & Fittings Supplier from India', HDPE_PATH, content, seo_title='HDPE Pipes & Fittings Supplier and Exporter India', description='Source HDPE pipes and butt-fusion, electrofusion, spigot and fabricated fittings from India. Review sizes, catalogue references and other piping materials.')
        return html.replace('</head>', f'<link rel="stylesheet" href="assets/product-ranges/piping-grid.css?v={self.site.BUILD_VERSION}"></head>')

def render_homepage(g):
    from templates.homepage import render
    return render(Renderer(g))

def hdpe_directory_section():
    return '<section class="ml-section" id="hdpe-range"><div class="ml-container steel-review-link"><div><p class="ml-eyebrow">HDPE pipes &amp; fittings</p><h2>Pipes, fittings &amp; connections.</h2><p>Explore HDPE pipes, butt-fusion and electrofusion fittings with sizes and catalogue references.</p></div><a class="button button--dark" href="/products/hdpe-pipes-fittings/">Explore HDPE pipes &amp; fittings ↗</a></div></section>'

def render_products(g):
    return Renderer(g).portfolio(entries()).replace('<section class="ml-section" id="contact">',hdpe_directory_section()+steel_products.directory_section()+'<section class="ml-section" id="contact">').replace('</head>','<link rel="stylesheet" href="/assets/steel/steel.css"></head>')

def render_hdpe(g):
    return Renderer(g).piping(entries(),catalogue_index())

def render_downloads(g):
    return Renderer(g).downloads(catalogue_index())

def product_metadata(product,html):
    c=sitewide_seo.PRODUCTS[product['slug']]
    heading=c['h1']
    title=c['title']
    html=re.sub(r'<title>.*?</title>',lambda _: '<title>'+escape(title)+'</title>',html,count=1,flags=re.S)
    html=re.sub(r'(<meta\b[^>]*(?:name|property)="(?:og:title|twitter:title)"[^>]*content=")[^"]*',lambda match: match[1]+escape(title),html)
    html=re.sub(r'(<meta\b[^>]*(?:name|property)="(?:description|og:description|twitter:description)"[^>]*content=")[^"]*',lambda m:m[1]+escape(product['meta_description']),html)
    html=re.sub(r'(<h1\b[^>]*>).*?(</h1>)',lambda match: match[1]+escape(heading)+match[2],html,count=1,flags=re.S)
    if product['slug'] in {'pebbles','colour-coated-silica-sand','glass-chips','grout-sand','marble-chips'}:
        html=re.sub(r'(<p class="(?:decorative-lead|pebble-lead)">).*?(</p>)',lambda m:m[1]+escape(c['intro'])+m[2],html,count=1,flags=re.S)
        extra=sitewide_seo.special_content(product['slug'], product.get('packing', 'Confirm packing for the selected product'))
        # page_shell has already made fragment URLs page-specific.
        extra=extra.replace('href="#', 'href="/products/'+product['slug']+'/#').replace('href="/', 'href="')
        html=html.replace('<section class="decorative-enquiry ml-section"',extra+'<section class="decorative-enquiry ml-section"',1)
    def revised_schema(match):
        data=json.loads(match[1])
        for item in data:
            if item.get('@type')=='Product':item['description']=product['meta_description']
            elif item.get('@type')=='WebPage':item.update(name=title,description=product['meta_description'])
        return '<script type="application/ld+json">'+json.dumps(data,ensure_ascii=False).replace('<','\\u003c')+'</script>'
    html=re.sub(r'<script type="application/ld\+json">(.*?)</script>',revised_schema,html,count=1,flags=re.S)
    return html.replace('page-product ', 'page-product product-seo ',1)


def render_legacy_piping(g):
    """Preserve bookmarked product selections on the former preview route."""
    html = g['render_redirect_page']('products/fusion-piping-systems', HDPE_PATH)
    html = re.sub(r'<meta\b[^>]*http-equiv="refresh"[^>]*>', '', html, flags=re.I)
    target = json.dumps(g['BASE_URL'] + HDPE_PATH)
    script = '<script>const target = new URL(' + target + '); target.search = window.location.search; target.hash = window.location.hash; window.location.replace(target.href);</script>'
    return html.replace('</head>', script + '</head>')
