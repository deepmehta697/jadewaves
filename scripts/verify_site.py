"""Check generated routes, documents, semantics, and redesign invariants.

This is a source/build check; it does not replace browser visual review.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self, markup):
        super().__init__()
        self.tags = []
        self.ids = []
        self.headings = 0
        self.feed(markup)

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        self.tags.append((tag, attrs))
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        if tag == 'h1':
            self.headings += 1


def load_generator():
    import sys
    sys.path.insert(0, str(ROOT))
    spec = importlib.util.spec_from_file_location('site_generator', ROOT / 'generate_site.py')
    generator = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(generator)
    return generator


def verify(root):
    g = load_generator()
    routes = ['/', '/products/', '/products/steel/', '/blog/', '/operations/', '/export-markets/', '/meet-deep/', '/industrial-minerals-exporter-india/', '/privacy-policy/', '/terms-disclaimer/']
    routes += ['/downloads/', g.product_ranges.HDPE_PATH]
    routes += list(g.product_ranges.HDPE_PAGES)
    routes += list(g.application_pages.PAGES)
    routes += g.six_divisions.routes()
    routes += [f'/products/{p["slug"]}/' for p in g.CATALOGUE_PRODUCTS]
    routes += [f'/blog/{p["slug"]}/' for p in g.BLOGS]
    errors = []
    documents = set()
    cached = {}
    titles = []
    descriptions = []
    sitemap = ET.parse(root / 'sitemap.xml')
    sitemap_routes = {urlsplit(node.text).path for node in sitemap.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')}
    if sitemap_routes != set(routes):
        errors.append(f'Sitemap differs from production pages: {sitemap_routes ^ set(routes)}')
    for entry in sitemap.findall('{http://www.sitemaps.org/schemas/sitemap/0.9}url'):
        page_url = entry.findtext('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')
        image_urls = [node.text for node in entry.findall('{http://www.google.com/schemas/sitemap-image/1.1}image/{http://www.google.com/schemas/sitemap-image/1.1}loc')]
        expected_images = g.product_sitemap_images(urlsplit(page_url).path)
        if image_urls != expected_images:
            errors.append(f'{page_url}: incomplete product image sitemap')
        for image_url in image_urls:
            if not image_url.startswith(g.BASE_URL + '/') or not (root / urlsplit(image_url).path.lstrip('/')).is_file():
                errors.append(f'{page_url}: missing/non-local sitemap image {image_url}')
    redirects = dict(g.LEGACY_REDIRECTS)
    redirects.update({path: target for path, _, target in g.malformed_redirect_entries()})
    for source, target in redirects.items():
        path = root / source / 'index.html'
        if not path.exists():
            errors.append(f'/{source}/: missing SEO redirect')
            continue
        page = Page(path.read_text())
        canonical = next((a.get('href') for t, a in page.tags if t == 'link' and a.get('rel') == 'canonical'), '')
        robots = next((a.get('content', '') for t, a in page.tags if t == 'meta' and a.get('name') == 'robots'), '')
        if canonical != g.BASE_URL + target or 'noindex' not in robots:
            errors.append(f'/{source}/: incorrect SEO redirect canonical or indexing policy')
        if target.split('#', 1)[0] not in routes:
            errors.append(f'/{source}/: redirect does not target an active route: {target}')
    for private_name in ('crm-cloudflare', 'integrations', 'templates', 'website-templates', 'demos', 'previews'):
        if root.resolve() != ROOT.resolve() and (root / private_name).exists():
            errors.append(f'Unexpected private source or preview in site artifact: {private_name}')
    for route in routes:
        path = root / route.strip('/') / 'index.html'
        if not path.exists():
            errors.append(f'{route}: missing page')
            continue
        markup = path.read_text()
        title = re.search(r'<title>(.*?)</title>', markup, re.S)
        if not title or not title.group(1).strip():
            errors.append(f'{route}: missing title')
        else:
            titles.append(title.group(1).strip())
        page = Page(markup)
        robots = next((a.get('content','') for t,a in page.tags if t=='meta' and a.get('name')=='robots'),'')
        if robots != 'index,follow' or any(marker in markup for marker in ('Private preview', 'data-preview-disabled-form', 'range-preview-note')):
            errors.append(f'{route}: preview state or incorrect production indexing policy')
        cached[route] = page
        description = next((attrs.get('content', '') for tag, attrs in page.tags if tag == 'meta' and attrs.get('name') == 'description'), '')
        if not description.strip():
            errors.append(f'{route}: missing meta description')
        else:
            descriptions.append(description.strip())
        canonical = next((attrs.get('href') for tag, attrs in page.tags if tag == 'link' and attrs.get('rel') == 'canonical'), '')
        if canonical != g.BASE_URL + route:
            errors.append(f'{route}: wrong canonical {canonical}')
        if page.headings != 1:
            errors.append(f'{route}: expected one h1, found {page.headings}')
        if len(page.ids) != len(set(page.ids)):
            errors.append(f'{route}: duplicate element IDs')
        if 'main-content' not in page.ids:
            errors.append(f'{route}: no server-rendered skip target')
        schemas = []
        for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', markup, re.S):
            try:
                schemas.extend(json.loads(raw))
            except (ValueError, TypeError):
                errors.append(f'{route}: invalid JSON-LD')
        if not schemas:
            errors.append(f'{route}: missing JSON-LD')
        schema_types = {item.get('@type') for item in schemas if isinstance(item, dict)}
        if route in g.application_pages.PAGES and not {'WebPage','BreadcrumbList'} <= schema_types:
            errors.append(f'{route}: missing application page schema')
        metas = {a.get('property', a.get('name')): a.get('content', '')
                 for t, a in page.tags if t == 'meta'}
        share_image = metas.get('og:image', '')
        if not share_image or metas.get('twitter:image') != share_image or not metas.get('og:image:alt'):
            errors.append(f'{route}: missing/inconsistent social image metadata')
        if not share_image.startswith(g.BASE_URL + '/') or not (root / urlsplit(share_image).path.lstrip('/')).is_file():
            errors.append(f'{route}: missing/non-local social image')
        sources = {g.BASE_URL + '/' + a.get('src', '').lstrip('/') for t, a in page.tags if t == 'source'}
        posters = {g.BASE_URL + '/' + a.get('poster', '').lstrip('/') for t, a in page.tags if t == 'video'}
        for item in schemas:
            if item.get('@type') != 'VideoObject': continue
            if item.get('contentUrl') not in sources or not set(item.get('thumbnailUrl', [])) <= posters:
                errors.append(f'{route}: video schema differs from visible media')
            if not all(item.get(key) for key in ('name', 'description', 'thumbnailUrl', 'contentUrl', 'uploadDate', 'duration')):
                errors.append(f'{route}: incomplete video metadata')
        decorative_routes = {'/products/pebbles/', '/products/colour-coated-silica-sand/', '/products/glass-chips/', '/products/grout-sand/', '/products/marble-chips/'}
        required_product_schema = {'Product', 'BreadcrumbList'} if route in decorative_routes else {'Product', 'FAQPage', 'BreadcrumbList'}
        if route in g.product_ranges.HDPE_PAGES:
            if not {'CollectionPage', 'BreadcrumbList', 'ItemList'} <= schema_types:
                errors.append(f'{route}: missing HDPE range schema')
        elif route == g.product_ranges.HDPE_PATH:
            if not {'CollectionPage','BreadcrumbList','ItemList'} <= schema_types:
                errors.append(f'{route}: missing catalogue collection schema')
            email = [a.get('href','') for t,a in page.tags if t=='a' and 'data-pipe-email' in a]
            if not email or not email[0].startswith('mailto:'+g.CONTACT['sales_email']+'?'):
                errors.append(f'{route}: missing contextual piping enquiry')
        elif route in {'/products/steel/', *[g.six_divisions.category_url(k) for k,*_ in g.six_divisions.CATEGORIES]}:
            if not {'CollectionPage','BreadcrumbList'} <= schema_types:
                errors.append(f'{route}: missing steel collection schema')
        elif route.startswith('/products/') and route != '/products/' and not required_product_schema <= schema_types:
            errors.append(f'{route}: missing product schema')
        if route.startswith('/blog/') and route != '/blog/' and 'BlogPosting' not in schema_types:
            errors.append(f'{route}: missing article schema')
        if route.startswith('/blog/') and route != '/blog/':
            post = next((post for post in g.BLOGS if route == f'/blog/{post["slug"]}/'), None)
            article = next((item for item in schemas if item.get('@type') == 'BlogPosting'), {})
            expected_dates = g.article_dates(post) if post else {}
            actual_dates = {key: article[key] for key in ('datePublished', 'dateModified') if key in article}
            if actual_dates != expected_dates:
                errors.append(f'{route}: article dates do not match persisted content metadata')
        if any(term in markup for term in ['data-route-network', '<canvas', 'data-parallax', 'autoplay']):
            errors.append(f'{route}: obsolete decorative motion or autoplay')
        forms = [attrs for tag, attrs in page.tags if tag == 'form' and 'data-inquiry-form' in attrs]
        if route in g.application_pages.PAGES and not forms:
            errors.append(f'{route}: missing application enquiry form')
        if route.startswith('/products/') and route not in decorative_routes | {'/products/', g.product_ranges.HDPE_PATH} | set(g.product_ranges.HDPE_PAGES) and not forms:
            errors.append(f'{route}: missing contextual form')
        if route == '/products/pebbles/':
            email = [a.get('href', '') for t, a in page.tags if t == 'a' and 'data-email' in a]
            if not email or not email[0].startswith('mailto:' + g.CONTACT['sales_email'] + '?') or 'data-carousel' not in markup:
                errors.append(f'{route}: missing contextual email enquiry or collection carousel')
        if route == '/products/colour-coated-silica-sand/':
            email = [a.get('href', '') for t, a in page.tags if t == 'a' and 'data-sand-email' in a]
            if not email or not email[0].startswith('mailto:' + g.CONTACT['sales_email'] + '?') or 'data-sand-carousel' not in markup:
                errors.append(f'{route}: missing contextual email enquiry or colour carousel')
            raw = re.search(r'<script type="application/json" id="coated-sand-data">(.*?)</script>', markup, re.S)
            try:
                entries = json.loads(raw.group(1)) if raw else []
                if len(entries) != 6 or any(not (root / e['src']).is_file() for e in entries):
                    errors.append(f'{route}: missing colour catalogue or image asset')
            except (ValueError, KeyError, TypeError):
                errors.append(f'{route}: invalid colour catalogue')
        if route in {'/products/glass-chips/', '/products/grout-sand/', '/products/marble-chips/'}:
            email = [a.get('href', '') for t, a in page.tags if t == 'a' and 'data-product-email' in a]
            if not email or not email[0].startswith('mailto:' + g.CONTACT['sales_email'] + '?') or 'data-product-carousel' not in markup:
                errors.append(f'{route}: missing contextual email enquiry or manual carousel')
            raw = re.search(r'<script type="application/json" id="decorative-product-data">(.*?)</script>', markup, re.S)
            try:
                data = json.loads(raw.group(1)) if raw else {}
                entries, colours = data.get('entries', []), data.get('colours', [])
                count = {'/products/glass-chips/': 6, '/products/grout-sand/': 2, '/products/marble-chips/': 12}[route]
                if len(entries) != count or any(not (root / e['src']).is_file() for e in entries + colours):
                    errors.append(f'{route}: invalid product catalogue or missing asset')
                if len(data.get('sizes', [])) != (5 if route == '/products/marble-chips/' else 3):
                    errors.append(f'{route}: missing grade options')
                if route == '/products/grout-sand/':
                    radios = [a for t, a in page.tags if t == 'input' and 'data-product-colour' in a]
                    if len(colours) != 25 or [a.get('value') for a in radios] != [c['id'] for c in colours]:
                        errors.append(f'{route}: missing named colour options')
            except (ValueError, KeyError, TypeError):
                errors.append(f'{route}: invalid product data')
        if route == '/products/colour-coated-silica-sand/':
            full = re.search(r'<(?:section|details) class="coated-full-applications".*?</(?:section|details)>', markup, re.S)
            if not full or full.group(0).count('<li>') != 16 or 'not a safety certification' not in full.group(0):
                errors.append(f'{route}: incomplete application list or missing suitability qualification')
        if forms:
            names = {attrs.get('name') for tag, attrs in page.tags if tag in {'input', 'select', 'textarea'}}
            required = {'request_type', 'product', 'name', 'email', 'application', 'destination', 'volume', 'packing_size', 'notes', 'company_website'}
            if route == '/meet-deep/':
                required -= {'product','destination','volume','packing_size'}
                if not any((attrs.get('name')=='request_type' and attrs.get('value')=='General Inquiry') or (tag=='option' and attrs.get('value')=='General Inquiry' and 'selected' in attrs) for tag,attrs in page.tags):
                    errors.append(f'{route}: missing general enquiry request type')
            if any('data-supplier-qualification' in attrs for attrs in forms):
                required -= {'volume','packing_size'}
                for marker in ('data-qualification-technical','data-qualification-timing'):
                    if not any(marker in attrs for _,attrs in page.tags):
                        errors.append(f'{route}: missing qualification control {marker}')
            if not required <= names:
                errors.append(f'{route}: missing inquiry fields {required - names}')
            if not all(attrs.get('data-inquiry-endpoint') for attrs in forms):
                errors.append(f'{route}: missing inquiry endpoint')
        for tag, attrs in page.tags:
            if tag == 'img' and ('alt' not in attrs or not attrs.get('width') or not attrs.get('height')):
                errors.append(f'{route}: image lacks alt or intrinsic dimensions {attrs.get("src")}')
            for key in ('href', 'src', 'poster'):
                reference = attrs.get(key)
                if not reference:
                    continue
                url = urlsplit(reference)
                if url.scheme or url.netloc:
                    continue
                # Generated base element points to /, including on deep routes.
                relative = unquote(url.path).lstrip('/')
                target = root / relative
                if url.path in ('', './'):
                    target = root
                if target.is_dir():
                    target /= 'index.html'
                if not target.exists():
                    errors.append(f'{route}: missing {key} target {reference}')
                elif url.fragment:
                    if target.suffix == '.html' and url.fragment not in Page(target.read_text()).ids:
                        errors.append(f'{route}: missing anchor {reference}')
                if target.suffix == '.pdf':
                    documents.add(str(target.relative_to(root)))
            if attrs.get('srcset'):
                for entry in attrs['srcset'].split(','):
                    if entry.strip().startswith('/'):
                        errors.append(f'{route}: responsive candidate ignores project base {entry.strip()}')
                    target = root / entry.strip().split()[0].lstrip('/')
                    if not target.exists():
                        errors.append(f'{route}: missing responsive image {target}')
    css = (root / 'styles.css').read_text()
    js = (root / 'script.js').read_text()
    for kind, values in (('title', titles), ('meta description', descriptions)):
        if any(count > 1 for count in Counter(values).values()):
            errors.append(f'Duplicate active-page {kind}s')
    for product in g.PRODUCTS:
        posts = [post for post in g.BLOGS if post['product_slug'] == product['slug']]
        product_page = cached.get(f'/products/{product["slug"]}/')
        product_links = {urlsplit(attrs.get('href', '')).path.lstrip('/') for tag, attrs in product_page.tags if tag == 'a'} if product_page else set()
        if not posts or not any(f'blog/{post["slug"]}/' in product_links for post in posts):
            errors.append(f'{product["slug"]}: missing linked supporting buyer guide')
    if 'generate_lead' not in js:
        errors.append('Missing successful-inquiry analytics event')
    for banned in ('backdrop-filter', 'radial-gradient', 'border-radius: 999', 'getContext("2d")'):
        if banned in css + js:
            errors.append(f'Design system retains {banned}')
    if ':focus-visible' not in css or 'prefers-reduced-motion' not in css:
        errors.append('Missing accessibility styling')
    if len(css.splitlines()) > 1600:
        errors.append('CSS has not been consolidated')
    for error in sorted(set(errors)):
        print('FAIL', error)
    if errors:
        raise SystemExit(1)
    print(f'PASS: {len(routes)} active pages; {len(documents)} linked technical documents; local links, anchors, images, forms, structured data, and design invariants.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    verify(args.root)
