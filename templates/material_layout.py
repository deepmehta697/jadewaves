"""Shared Material Ledger navigation, contact brief, and footer."""

from html import escape
from textwrap import dedent
import re
from urllib.parse import quote, urlencode


def _get(g, key, default=None):
    return g.get(key, default) if isinstance(g, dict) else getattr(g, key, default)


def render_nav(g) -> str:
    company = escape(_get(g, "CONTACT")["company"])
    links = """
        <a href="/products/">Products</a>
        <a href="/industries/">Applications</a>
        <a href="/#process">Working with us</a>
        <a href="/meet-deep/">Our company</a>
        <a href="/#contact">Contact</a>
        <a href="/downloads/">Downloads</a>
    """
    return dedent(f"""
        <a class="skip-link" href="#main-content">Skip to content</a>
        <header class="site-header" data-header>
          <div class="site-header__inner shell">
            <a class="brand-mark" href="/" aria-label="{company} home">
              <img src="/assets/jade-waves-logo-transparent.png" alt="" width="612" height="408" />
              <span class="brand-lockup"><strong>Jade Waves Enterprise</strong><em>Know us before you need us.</em></span>
            </a>
            <nav class="desktop-nav" aria-label="Primary">{links}</nav>
            <div class="header-actions">
              <a class="button button--dark button--compact" href="/#contact" data-set-request="TDS">Request Specifications</a>
              <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-menu" aria-label="Open navigation" data-menu-toggle hidden>Menu</button>
            </div>
          </div>
          <div class="mobile-menu" id="mobile-menu" role="dialog" aria-modal="true" aria-labelledby="mobile-menu-title" tabindex="-1" data-mobile-menu hidden>
            <div class="mobile-menu__top">
              <p id="mobile-menu-title">Jade Waves Enterprise</p>
              <button class="mobile-menu__close" type="button" data-menu-close aria-label="Close navigation">Close <span aria-hidden="true">×</span></button>
            </div>
            <nav class="mobile-menu__links" aria-label="Mobile primary">{links}<a href="/#contact" data-set-request="TDS">Request Specifications →</a></nav>
            <p class="mobile-menu__note">Know us before you need us.</p>
          </div>
          <noscript><nav class="mobile-menu__fallback shell" aria-label="Primary">{links}</nav></noscript>
        </header>
    """).strip()


def render_footer(g) -> str:
    contact = _get(g, "CONTACT")
    return dedent(f"""
        <footer class="site-footer">
          <div class="shell site-footer__inner">
            <div class="site-footer__lead">
              <p class="footer-label">{escape(contact['company'])}</p>
              <p class="footer-copy">Know us before you need us.</p>
              <p class="footer-description">Industrial Materials &amp; Products Supplier from India</p>
              <p class="footer-address">{escape(contact['address'])}</p>
            </div>
            <div class="footer-grid">
              <div>
                <p class="footer-heading">Export desk</p>
                <a href="mailto:{escape(contact['sales_email'])}">{escape(contact['sales_email'])}</a>
                <a href="tel:{escape(contact['phone'])}">{escape(contact['phone'])}</a>
                <p>Export coordination near Mundra Port, Gujarat</p>
              </div>
              <nav aria-label="Footer">
                <p class="footer-heading">Explore</p>
                <a href="/products/">Product ranges</a>
                <a href="/#process">Working with us</a>
                <a href="/export-markets/">Export markets</a>
                <a href="/operations/">Operations</a>
                <a href="/meet-deep/">Meet Deep Mehta</a>
                <a href="/industries/">Industries &amp; applications</a><a href="/downloads/">Technical resources</a><a href="/blog/">Industrial Resources &amp; Buyer Guides</a>
              </nav>
            </div>
            <nav class="footer-divisions" aria-label="Product divisions"><a href="/products/industrial-minerals/">Industrial Minerals</a><a href="/products/foundry-metallurgical-materials/">Foundry &amp; Metallurgical Materials</a><a href="/products/abrasives-surface-preparation/">Abrasives &amp; Surface Preparation</a><a href="/products/steel/">Steel Products</a><a href="/products/hdpe-pipes-fittings/">Piping Systems</a><a href="/products/surface-landscape-aggregates/">Surface &amp; Landscape Aggregates</a></nav>
          </div>
          <div class="shell site-footer__meta">
            <p>© <span data-current-year>2026</span> {escape(contact['company'])}</p>
            <a class="footer-image-credits" href="/assets/photography-credits.txt">Image credits</a><nav class="footer-legal" aria-label="Legal"><a href="/privacy-policy/">Privacy policy</a><a href="/terms-disclaimer/">Terms &amp; disclaimer</a></nav>
          </div>
        </footer>
    """).strip() + render_whatsapp(g)


def render_whatsapp(g):
    number = re.sub(r'\D', '', _get(g, 'CONTACT')['phone'])
    message = 'Hello Jade Waves Enterprise, I would like to enquire about a product.\nProduct:\nQuantity:\nDelivery destination:\n'
    url = 'https://wa.me/' + number + '?' + urlencode({'text':message}, quote_via=quote)
    return f'''<a class="whatsapp-contact" data-whatsapp-contact href="{escape(url)}" target="_blank" rel="noopener noreferrer" aria-label="Chat with Jade Waves Enterprise on WhatsApp (opens in a new tab)"><svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 11.6a9 9 0 0 1-13.3 7.9L3 21l1.5-4.6A9 9 0 1 1 21 11.6Z"/><path d="m8.1 7.1 1.6 2.7-1 1.1a10 10 0 0 0 4.4 4.1l1-1.2 2.8 1.4c.3.2.3.5.1.8-.6.9-1.6 1.5-2.6 1.2-4.3-1.1-7.6-4.5-8.2-7.8-.2-1 .4-1.9 1.2-2.4.3-.2.6-.2.7.1Z"/></svg><span>WhatsApp</span></a>'''


def render_form(g, product_name: str = "") -> str:
    contact = _get(g, "CONTACT")
    site_key = _get(g, "RECAPTCHA_SITE_KEY", "")
    endpoint = escape(_get(g, "INQUIRY_ENDPOINT", "/api/inquiry"))
    if product_name:
        product_field = f'<input type="text" name="product" value="{escape(product_name)}" maxlength="120" readonly />'
    else:
        options = ['<option value="">Select a material</option>']
        from templates import six_divisions
        for product in six_divisions.records(g).values():
            name = escape(product["name"])
            options.append(f'<option value="{name}">{name}</option>')
        product_field = '<select name="product">' + "".join(options) + '</select>'
    security = (
        f'<div class="form-security"><div class="g-recaptcha" data-sitekey="{escape(site_key)}"></div><p class="form-security__hint">Protected by Google reCAPTCHA.</p></div>'
        if site_key else
        '<div class="form-security form-security--warning"><p>Online inquiry is currently unavailable. Please contact the export desk directly.</p></div>'
    )
    return dedent(f"""
        <div class="contact-shell" id="contact">
          <div class="contact-copy" data-reveal>
            <p class="section-label">Export desk</p>
            <h2>Let's start a conversation.</h2>
            <p>Whether you're sourcing today or exploring future supply options, I'd be happy to hear from you.</p>
            <div class="contact-person">
              <p><strong>Deep Mehta</strong><br />Managing Partner, Jade Waves Enterprise</p>
              <a class="text-link" href="/meet-deep/">Meet Deep Mehta ↗</a>
            </div>
            <div class="contact-details">
              <a href="mailto:{escape(contact['sales_email'])}">{escape(contact['sales_email'])}</a>
              <a href="tel:{escape(contact['phone'])}">{escape(contact['phone'])}</a><a href="https://wa.me/919998835503">WhatsApp ↗</a>
              <p>Export coordination near Mundra Port, Gujarat</p>
            </div>
            <p class="contact-footnote">COA &amp; TDS · 50 kg / jumbo bags · FCL handling</p>
          </div>
          <form class="inquiry-form" method="post" data-inquiry-form data-reveal data-inquiry-endpoint="{endpoint}" data-recaptcha-configured="{str(bool(site_key)).lower()}">
            <input type="hidden" name="company_website" value="" autocomplete="off" tabindex="-1" />
            <div class="form-grid">
              <label><span>Material</span>{product_field}</label>
              <label><span>Request</span><select name="request_type"><option value="Quote">Quote</option><option value="Sample">Sample</option><option value="TDS">Technical data sheet</option><option value="General Inquiry">General inquiry</option></select></label>
              <label><span>Application</span><input type="text" name="application" placeholder="End use or industry" maxlength="160" /></label>
              <label><span>Country / destination port</span><input type="text" name="destination" placeholder="Country or discharge port" maxlength="160" /></label>
              <label><span>Volume</span><input type="text" name="volume" placeholder="Trial or monthly tonnage" maxlength="120" /></label>
              <label><span>Preferred packing</span><input type="text" name="packing_size" placeholder="50 kg / jumbo bags / custom" maxlength="120" /></label>
              <label class="form-grid__wide"><span>Target specification / requirement</span><textarea name="notes" rows="3" placeholder="Chemistry, grain size or other specification points" maxlength="4000"></textarea></label>
              <label><span>Your name <span class="form-required" aria-hidden="true">*</span></span><input type="text" name="name" autocomplete="name" placeholder="Full name" maxlength="120" required /></label>
              <label><span>Company</span><input type="text" name="company" autocomplete="organization" placeholder="Company name" maxlength="160" /></label>
              <label><span>Email <span class="form-required" aria-hidden="true">*</span></span><input type="email" name="email" autocomplete="email" placeholder="you@company.com" maxlength="160" required /></label>
              <label><span>Phone / WhatsApp</span><input type="tel" name="phone" autocomplete="tel" placeholder="Country code and number" maxlength="80" /></label>
            </div>
            {security}
            <div class="form-actions">
              <button class="button button--dark" type="submit" disabled>Send requirement ↗</button>
              <p class="form-note" data-form-note role="status" aria-live="polite" aria-atomic="true">We’ll review your requirement and respond by email.</p>
            </div>
            <noscript><p class="form-note">Please send your requirement directly to <a href="mailto:{escape(contact['sales_email'])}">{escape(contact['sales_email'])}</a> or <a href="tel:{escape(contact['phone'])}">{escape(contact['phone'])}</a><a href="https://wa.me/919998835503">WhatsApp ↗</a>.</p></noscript>
          </form>
        </div>
    """).strip()
