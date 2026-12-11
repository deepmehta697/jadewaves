"""Approved corporate homepage and supplier qualification content."""
from html import escape
from templates.product_ranges import SEO_NAMES

TIMINGS = ['Immediate requirement','Within the next 3 months','Within the next 6 months',
           'Exploring new suppliers','No immediate requirement']


def hero():
    return '''<section class="ml-hero qualification-hero" aria-labelledby="page-heading">
      <img class="ml-hero-media" src="/assets/product-ranges/packing-yard.webp"
        srcset="/assets/product-ranges/packing-yard-768.webp 768w, /assets/product-ranges/packing-yard.webp 1280w"
        sizes="100vw" width="1280" height="720" alt="Packed bags and a loader in the industrial material yard"
        loading="eager" fetchpriority="high" decoding="async">
      <div class="ml-hero-overlay" aria-hidden="true"></div>
      <div class="ml-container ml-hero-content"><div class="qualification-hero-copy" data-reveal>
        <p class="ml-eyebrow">Industrial supply &amp; export</p>
        <h1 id="page-heading">The best time to find your next supplier is before you need one.</h1>
        <p class="qualification-hero-description">Industrial Minerals and Construction materials</p>
        <div class="qualification-hero-actions">
          <a class="button button--light" href="/products/">Explore Our Products <span aria-hidden="true">↗</span></a>
          <a class="button qualification-secondary" href="#supplier-qualification">Evaluate Our Products <span aria-hidden="true">↓</span></a>
        </div>
      </div></div>
    </section>'''


def supply_relationships():
    steps = [
      ('Share Your Requirements','Tell us your application, specifications and quality expectations.'),
      ('Find the Right Product','We assess your requirements against our available product grades.'),
      ('Evaluate Our Products','Review technical documents and representative samples, where applicable.'),
      ('Qualify Us as Your Supplier','Evaluate Jade Waves through your supplier approval process.'),
    ]
    rows=''.join(f'<li data-reveal><span class="supply-relationships-number" aria-hidden="true">{i:02d}</span><h3>{name}</h3><p>{copy}</p></li>' for i,(name,copy) in enumerate(steps,1))
    return '''<section class="ml-section supply-relationships" id="process" aria-labelledby="supply-relationships-heading">
      <div class="ml-container supply-relationships-layout" id="building-supply-relationships">
        <div class="supply-relationships-copy" data-reveal>
          <span id="project-second-source" aria-hidden="true"></span>
          <p class="ml-eyebrow">Building Supply Relationships</p>
          <h2 id="supply-relationships-heading">You don't need an immediate requirement to start a conversation.</h2>
          <p>Get to know our capabilities, evaluate our products and establish technical compatibility before your next purchasing requirement arises.</p>
          <a class="button button--dark" href="#supplier-qualification">Let's Start a Conversation <span aria-hidden="true">↗</span></a>
        </div>
        <ol class="supply-relationships-steps" aria-label="Evaluate Jade Waves as your supplier">''' + rows + '''</ol>
      </div>
    </section>'''


def credibility():
    return '''<section class="ml-section supply-credibility" aria-labelledby="credibility-heading"><div class="ml-container">
      <div class="ml-section-head"><div data-reveal><p class="ml-eyebrow">The details behind the relationship</p><h2 id="credibility-heading">Product detail.<br>People you can reach.</h2></div></div>
      <div class="credibility-points">
        <div data-reveal><h3>Technical references</h3><p>Review available data sheets and grade references. Confirm the specification for your application.</p><a href="/downloads/">View technical documents <span aria-hidden="true">↗</span></a></div>
        <div data-reveal><h3>Packing &amp; export planning</h3><p>Agree packing, destination and shipment terms for the selected product before dispatch.</p><a href="/operations/">See packing &amp; dispatch <span aria-hidden="true">↗</span></a></div>
        <div data-reveal><h3>Direct communication</h3><p>Discuss your requirements with Deep Mehta, from the initial conversation to the next order.</p><a href="mailto:deep@jadewavesenterprise.com">Contact Deep <span aria-hidden="true">↗</span></a></div>
      </div>
    </div></section>'''


def qualification_form(site):
    groups=[]
    decorative={'pebbles','marble-chips','glass-chips','colour-coated-silica-sand','grout-sand','rubber-granules'}
    for label, products in [('Industrial minerals',[p for p in site.CATALOGUE_PRODUCTS if p['slug'] not in decorative]),
                            ('Decorative & surface materials',[p for p in site.CATALOGUE_PRODUCTS if p['slug'] in decorative])]:
        options=''.join(f'<option value="{escape(p["name"])}">{escape(SEO_NAMES[p["slug"]])}</option>' for p in products)
        groups.append(f'<optgroup label="{escape(label)}">{options}</optgroup>')
    groups.append('<optgroup label="Piping products">'+''.join(f'<option>{name}</option>' for name in ['HDPE Pipes &amp; Fittings','HDPE Pipes','HDPE Butt-Fusion Fittings','HDPE Electrofusion Fittings'])+'</optgroup>')
    # Steel is supplied in the user's business brief. No steel items, specifications
    # or product pages are invented; this is a broad enquiry option only.
    groups.append('<optgroup label="Other requirements"><option>Steel products</option></optgroup>')
    options=''.join(f'<option>{escape(value)}</option>' for value in TIMINGS)
    return f'''<section class="ml-section qualification-section" id="contact" aria-labelledby="qualification-heading">
      <div class="ml-container qualification-layout" id="supplier-qualification">
        <div class="qualification-copy" data-reveal>
          <p class="ml-eyebrow">Product &amp; supplier evaluation</p>
          <h2 id="qualification-heading" tabindex="-1">Let's discuss your requirements.</h2>
          <p>Whether you're sourcing today or exploring future supply options, we'd welcome the opportunity to understand your requirements.</p>
          <p class="qualification-contact-label">Your point of contact</p>
          <div class="qualification-person"><img src="/assets/responsive/deep-mehta-ceo-ccde70-160.webp" srcset="/assets/responsive/deep-mehta-ceo-ccde70-160.webp 160w, /assets/responsive/deep-mehta-ceo-ccde70-480.webp 480w" sizes="88px" width="160" height="171" alt="Deep Mehta, Managing Partner of Jade Waves Enterprise" loading="lazy" decoding="async"><div class="contact-person"><strong>Deep Mehta</strong><span>Managing Partner</span><span>Jade Waves Enterprise</span></div></div>
          <div class="contact-details"><a href="mailto:{site.CONTACT['sales_email']}">{site.CONTACT['sales_email']}</a><a href="tel:{site.CONTACT['phone']}">{site.CONTACT['phone']}</a></div>
        </div>
        <form class="inquiry-form qualification-form" method="post" data-inquiry-form data-supplier-qualification
          data-inquiry-endpoint="{escape(site.INQUIRY_ENDPOINT)}" data-recaptcha-configured="true">
          <input type="hidden" name="company_website" value="" autocomplete="off" tabindex="-1">
          <input type="hidden" name="request_type" value="General Inquiry">
          <input type="hidden" name="notes" value="">
          <p class="qualification-form-hint">Only your name and email are required.</p>
          <div class="form-grid">
            <label><span>Full name <span aria-hidden="true">*</span></span><input name="name" type="text" autocomplete="name" maxlength="120" required></label>
            <label><span>Company name</span><input name="company" type="text" autocomplete="organization" maxlength="160"></label>
            <label><span>Business email <span aria-hidden="true">*</span></span><input name="email" type="email" autocomplete="email" placeholder="you@company.com" maxlength="160" required></label>
            <label><span>Country</span><input name="destination" type="text" autocomplete="country-name" maxlength="160"></label>
            <label class="form-grid__wide"><span>Product of interest</span><select name="product"><option value="">Select a product or discuss your requirement</option>{''.join(groups)}</select></label>
            <label class="form-grid__wide"><span>Application or industry</span><input name="application" type="text" maxlength="160" placeholder="Tell us how the product will be used"></label>
            <label class="form-grid__wide"><span>Technical requirements <span class="field-optional">(optional)</span></span><textarea data-qualification-technical rows="4" maxlength="3500" placeholder="Grade, composition, size, colour, pressure rating or a link to your technical sheet"></textarea></label>
            <label class="form-grid__wide"><span>When are you looking to purchase? <span class="field-optional">(optional)</span></span><select data-qualification-timing><option value="">Select a timeframe</option>{options}</select></label>
          </div>
          <div class="form-security"><div class="g-recaptcha" data-sitekey="{escape(site.RECAPTCHA_SITE_KEY)}"></div><p class="form-security__hint">Protected by Google reCAPTCHA.</p></div>
          <div class="form-actions"><button type="submit" class="button button--dark" disabled>Start the Conversation <span aria-hidden="true">↗</span></button><p class="form-note" data-form-note role="status" aria-live="polite" aria-atomic="true">We’ll review your requirements and respond by email.</p></div>
          <p class="qualification-reassurance">No immediate requirement? We'd still be happy to hear from you.</p>
          <noscript><p class="form-note">Please email your requirements to <a href="mailto:{site.CONTACT['sales_email']}">{site.CONTACT['sales_email']}</a>.</p></noscript>
        </form>
      </div>
    </section>'''


def final_cta(site):
    return f'''<section class="ml-section home-conversation" aria-labelledby="conversation-heading"><div class="ml-container conversation-layout">
      <div data-reveal><h2 id="conversation-heading">Before you need us,<br>know us.</h2><p>An opportunity to understand your requirements. A relationship built before you need one.</p><a class="button button--dark" href="#supplier-qualification">Let's Start a Conversation <span aria-hidden="true">↗</span></a></div>
      <div class="conversation-person" data-reveal><strong>Deep Mehta</strong><p>Managing Partner<br>Jade Waves Enterprise</p><a href="tel:{site.CONTACT['phone']}">{site.CONTACT['phone']}</a><a href="mailto:{site.CONTACT['sales_email']}">{site.CONTACT['sales_email']}</a></div>
    </div></section>'''



def render(renderer):
    site = renderer.site
    ranges = renderer.ranges(introduction=True).replace('Find your<br>product range.', 'Explore our products.').replace(
        'Work directly with our export desk to align the product, technical references, packing and shipment details.',
        'Explore our product ranges, available grades and technical specifications for your application.')
    content = (hero() + ranges + supply_relationships() + renderer.industries() + credibility()
               + renderer.home_dispatch() + renderer.market_strip() + renderer.buyer_resources()
               + qualification_form(site) + final_cta(site))
    html = renderer.document('Industrial Minerals & HDPE Pipes Supplier India', '/', content,
        seo_title='Industrial Minerals & HDPE Pipes Supplier India | Jade Waves',
        description='Supplier of industrial minerals, decorative materials and HDPE pipes and fittings from India. Explore product specifications, technical documents and catalogues.')
    return html.replace('</head>',
        f'<link rel="stylesheet" href="assets/homepage-qualification.css?v={site.BUILD_VERSION}">'
        f'<script defer src="assets/homepage-qualification.js?v={site.BUILD_VERSION}"></script></head>')
