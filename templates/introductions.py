"""Public and unlisted introduction pages, using approved local media."""
from html import escape
import json
from pathlib import Path
import re
import shutil
from urllib.parse import urlsplit

TAGLINE = "Before you need us, know us."
PUBLIC_MEDIA = {
    "video": "/assets/meet-deep/deep-mehta-introduction.mp4",
    "poster": "/assets/meet-deep/deep-mehta-poster-close.jpg",
    "subtitles": "/assets/meet-deep/deep-mehta-en.vtt",
    "width": 810, "height": 1440,
}
MEDIA_EXTENSIONS = {"video": {".mp4"}, "thumbnail": {".jpg", ".jpeg"},
                    "poster": {".jpg", ".jpeg", ".webp", ".png"}, "subtitles": {".vtt"}}
FONTS = "https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&amp;family=Instrument+Serif:ital@0;1&amp;display=swap"


def asset_tags():
    return ('<link rel="stylesheet" href="assets/meet-deep/meet-deep.css?v=3">\n'
            '<script defer src="assets/meet-deep/tracking.js?v=2"></script>\n')


def player(media, label, caption="English captions"):
    video = escape(media["video"], quote=True)
    poster = escape(media["poster"], quote=True)
    track = escape(media["subtitles"], quote=True)
    w, h = int(media["width"]), int(media["height"])
    return f'''<figure class="meet-deep__media" id="introduction-video">
      <video controls playsinline preload="none" width="{w}" height="{h}" poster="{poster}"
             style="aspect-ratio:{w} / {h}" aria-label="{escape(label, quote=True)}">
        <source src="{video}" type="video/mp4">
        <track kind="captions" label="English" srclang="en" src="{track}">
        <a href="{video}">Open the introduction video</a>
      </video>
      <figcaption>{escape(caption)} <span aria-hidden="true">·</span> <a href="{video}">Open video directly</a></figcaption>
    </figure>'''


def contact_details(g, compact=False):
    email = escape(g["CONTACT"]["sales_email"], quote=True)
    phone = escape(g["CONTACT"]["phone"], quote=True)
    whatsapp = re.sub(r"\D", "", phone)
    return f'''<div class="contact-details meet-contact__details">
      <p><strong>Deep Mehta</strong><br>Managing Partner<br>Jade Waves Enterprise</p>
      <a href="mailto:{email}" data-intro-cta="contact">{email}</a>
      <a href="tel:{phone}" data-intro-cta="contact">{phone}</a>
      {'' if compact else f'<div class="meet-contact__links"><a href="https://wa.me/{whatsapp}" data-intro-cta="contact">WhatsApp</a><a href="{escape(g["CEO_LINKEDIN_URL"], quote=True)}" data-intro-cta="contact">LinkedIn</a></div>'}
    </div>'''


def contact_form(g):
    key = g["RECAPTCHA_SITE_KEY"]
    email = escape(g["CONTACT"]["sales_email"], quote=True)
    endpoint = escape(g["INQUIRY_ENDPOINT"], quote=True)
    security = (f'<div class="form-security"><div class="g-recaptcha" data-sitekey="{escape(key, quote=True)}"></div>'
                '<p class="form-security__hint">Protected by Google reCAPTCHA.</p></div>'
                if key else '<p class="form-note">Please email Deep directly to start a conversation.</p>')
    if g.get("SITE_PREVIEW"):
        security = '<p class="form-note">Local preview. Live submissions use Google reCAPTCHA.</p>'
    reasons = [
        "I have an immediate requirement.", "I'd like to evaluate your products.",
        "I'm exploring future supply options.", "I'd simply like to connect.",
    ]
    options = "".join(f'<option>{escape(reason)}</option>' for reason in reasons)
    return f'''<section class="ml-section ml-section--chalk meet-contact" aria-labelledby="conversation-heading">
      <div class="ml-container contact-shell" id="contact">
        <div class="contact-copy">
          <h2 id="conversation-heading">Good business begins with a conversation.</h2>
          <p>Whether you're sourcing today or simply planning ahead, I'd welcome the opportunity to connect.</p>
          {contact_details(g)}
        </div>
        <form class="inquiry-form" method="post" data-inquiry-form data-inquiry-endpoint="{endpoint}"
              data-recaptcha-configured="{str(bool(key)).lower()}">
          <input type="hidden" name="company_website" value="" autocomplete="off" tabindex="-1">
          <input type="hidden" name="request_type" value="General Inquiry">
          <div class="form-grid">
            <label><span>Full name *</span><input name="name" type="text" autocomplete="name" maxlength="120" required></label>
            <label><span>Business email *</span><input name="email" type="email" autocomplete="email" maxlength="160" required></label>
            <label><span>Company name</span><input name="company" type="text" autocomplete="organization" maxlength="160"></label>
            <label><span>What brings you here?</span><select name="application"><option value="">Select an option</option>{options}</select></label>
            <label class="form-grid__wide"><span>Message</span><textarea name="notes" rows="3" maxlength="4000"></textarea></label>
          </div>
          {security}
          <div class="form-actions">
            <button class="button button--dark" type="submit" disabled>Let's Start a Conversation</button>
            <p class="form-note" data-form-note role="status" aria-live="polite" aria-atomic="true">We’ll respond by email.</p>
          </div>
          <noscript><p>Please <a href="mailto:{email}">email Deep directly</a>.</p></noscript>
        </form>
      </div>
    </section>'''


def render_public(g, shell, heading, ledger, breadcrumbs):
    title = "Meet Deep Mehta | Managing Partner, Jade Waves Enterprise"
    path = "/meet-deep/"
    description = ("Meet Deep Mehta, Managing Partner of Jade Waves Enterprise, and hear how we build "
                   "lasting relationships with buyers of industrial minerals, decorative materials and piping products.")
    rows = [
        ("Understanding before quoting", "We take the time to understand your application and technical requirements."),
        ("Evaluation before commitment", "Review our technical documentation and representative samples, where applicable."),
        ("Commercial clarity", "Clear communication on pricing, packing, delivery terms and lead times."),
        ("Accountability throughout", "Direct communication from initial enquiry through to shipment."),
        ("Beyond the first order", "A relationship built around consistency and your long-term requirements."),
    ]
    content = f'''
      <div data-video-campaign="public" data-video-key="brand-introduction">
      <section class="meet-deep ml-section" aria-labelledby="meet-heading">
        <div class="ml-container meet-deep__layout">
          <div class="meet-deep__copy">
            <p class="ml-eyebrow">A personal message from our Managing Partner</p>
            <h1 id="meet-heading">Before you need us,<br><em>know us.</em></h1>
            <p class="meet-deep__intro">I believe the best business relationships begin long before the first purchase order.</p>
            <div class="meet-deep__actions">
              <a class="button button--dark" href="#introduction-video" data-intro-watch>Watch My Introduction</a>
              <a class="ml-text-link" href="#contact" data-intro-cta="contact">Connect with Deep <span aria-hidden="true">↗</span></a>
            </div>
          </div>
          <div>
            {player(PUBLIC_MEDIA, "A personal introduction from Deep Mehta", "1 min 16 sec · English captions")}
            <p class="meet-tracking-note">Personalized email links record opens and viewing milestones. <a href="/privacy-policy/">Learn more</a>.</p>
          </div>
        </div>
      </section>
      <section class="ml-section ml-section--chalk" aria-labelledby="personal-note">
        <div class="ml-container meet-note">
          <figure class="meet-note__portrait">
            <img src="/assets/responsive/deep-mehta-ceo-ccde70-480.webp" width="480" height="513" loading="lazy" alt="Deep Mehta, Managing Partner of Jade Waves Enterprise">
            <figcaption>Deep Mehta · Managing Partner</figcaption>
          </figure>
          <div class="ml-reading meet-note__copy">
            <p class="ml-eyebrow">A note from Deep Mehta</p>
            <h2 id="personal-note">Business is personal. And I intend to keep it that way.</h2>
            <p>International trade involves distances, different time zones and a fair amount of uncertainty. I believe the people involved shouldn't add to that uncertainty.</p>
            <p>At Jade Waves Enterprise, I remain personally involved in our customer relationships, from the initial conversation to the eventual shipment.</p>
            <p>I'd rather be transparent about what we cannot deliver than make a commitment we cannot honour. I'd rather have a difficult conversation early than leave a customer dealing with an unexpected problem later.</p>
            <p>To me, a purchase order represents more than a transaction. It represents someone placing their professional confidence in our business.</p>
            <p>That is a responsibility I take personally.</p>
            <p class="ml-signature"><strong>Deep Mehta</strong><span>Managing Partner, Jade Waves Enterprise</span></p>
          </div>
        </div>
      </section>
      <section class="ml-section" aria-label="Our commitment to your business"><div class="ml-container">
        {heading(g, "Our commitment to your business", "What you can expect from us.")}{ledger(g, rows)}
        <a class="ml-text-link meet-commitments__link" href="/products/" data-intro-cta="products">Explore Our Products <span aria-hidden="true">↗</span></a>
      </div></section>
      {contact_form(g)}
      </div>
    '''
    schema = [
        {"@context": "https://schema.org", "@type": "AboutPage", "name": title,
         "description": description, "url": g["BASE_URL"] + path},
        {"@context": "https://schema.org", "@type": "Person", "name": "Deep Mehta",
         "jobTitle": "Managing Partner", "worksFor": {"@type": "Organization", "name": g["CONTACT"]["company"]},
         "url": g["CEO_LINKEDIN_URL"], "image": g["BASE_URL"] + "/assets/deep-mehta-ceo.jpg"},
        breadcrumbs(g, [("Meet Deep Mehta", path)]),
    ]
    page = shell(g, title, description, path, content, schema, "page-meet-deep")
    share_image = g["BASE_URL"] + "/assets/meet-deep/deep-mehta-email-thumbnail.jpg"
    page = re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]+',
                  lambda m: m[1] + share_image, page)
    return (page.replace('name="twitter:card" content="summary"', 'name="twitter:card" content="summary_large_image"')
            .replace('</head>', asset_tags() + '</head>', 1))


def render_unlisted(g, entry, media, preview=False):
    category = entry["category"]
    headline = escape(entry["headline"])
    supporting = escape(entry["supporting_text"])
    cta = escape(entry.get("cta_destination") or "mailto:" + g["CONTACT"]["sales_email"], quote=True)
    code = escape(entry["slug"], quote=True)
    measurement = g["GA4_MEASUREMENT_ID"]
    # Keep recipient names, titles and readable URLs out of Analytics defaults.
    tracking = (f'''<script async src="https://www.googletagmanager.com/gtag/js?id={escape(measurement)}"></script>
    <script>window.dataLayer = window.dataLayer || []; function gtag(){{dataLayer.push(arguments);}}
    gtag('js', new Date());
    gtag('config', {json.dumps(measurement)}, {{send_page_view:false,
      page_location:{json.dumps(g["BASE_URL"] + "/introductions/")},page_title:'Jade Waves introduction',page_referrer:''}});</script>'''
                if measurement and not preview else '')
    preview_note = '<p class="intro-preview">Layout preview · Public video shown for demonstration</p>' if preview else ''
    return g["make_project_pages_safe"](f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow, noarchive">
<meta name="referrer" content="no-referrer">
<title>Video introduction | Jade Waves Enterprise</title>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="/styles.css">
{asset_tags()}{tracking}</head>
<body class="page-meet-deep page-introduction">
<header class="intro-header"><div class="ml-container">
  <a class="brand-mark" href="/" aria-label="Jade Waves Enterprise home">
    <img src="/assets/jade-waves-logo-transparent.png" alt="" width="56" height="56">
    <span class="brand-lockup"><strong>Jade Waves Enterprise</strong></span>
  </a>
</div></header>
<main class="meet-deep ml-section" data-video-campaign="{category}" data-video-key="{code}">
  <div class="ml-container meet-deep__layout">
    <div class="meet-deep__copy">
      {preview_note}
      <h1>{headline}</h1>
      <p class="meet-deep__intro">{supporting}</p>
      <div class="meet-deep__actions">
        <a class="button button--dark" href="{cta}" data-intro-cta="contact">Reply to Deep</a>
        <a class="ml-text-link" href="/products/" data-intro-cta="products">Explore Our Products</a>
      </div>
      {contact_details(g, compact=True)}
    </div>
    {player(media, "Video introduction from Deep Mehta")}
  </div>
</main>
<footer class="intro-footer"><div class="ml-container"><p>{TAGLINE}</p><a href="/privacy-policy/">Privacy policy</a></div></footer>
</body></html>''')


def build_unlisted(g, root, output):
    config_file = root / "config" / "introductions.json"
    records = json.loads(config_file.read_text(encoding="utf-8"))
    if not isinstance(records, list):
        raise ValueError("Introduction configuration must be a list.")
    seen = set()
    for entry in records:
        category = entry["category"]
        slug = entry["slug"]
        if category not in {"industry", "prospect"} or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
            raise ValueError("Invalid introduction category or URL slug.")
        if category == "prospect" and not re.fullmatch(r"p-[a-f0-9]{24}", slug):
            raise ValueError("Prospect pages must use a random p- slug. See the introductions guide.")
        if slug in seen:
            raise ValueError(f"Duplicate introduction slug: {slug}.")
        seen.add(slug)
        if any(not isinstance(entry.get(key), str) or not entry[key].strip()
               for key in ("headline", "supporting_text")):
            raise ValueError(f"Headline and supporting text are required for {slug}.")
        if category == "industry" and (entry.get("recipient_name") or entry.get("company_name")):
            raise ValueError("Use recipient or company names only for a genuinely personalized video.")
        if entry.get("cta_destination"):
            parsed = urlsplit(entry["cta_destination"])
            if not ((parsed.scheme == "https" and parsed.hostname) or (parsed.scheme == "mailto" and parsed.path)):
                raise ValueError("The reply destination must be an HTTPS or mailto URL.")
        dims = {k: entry.get(k) for k in ("width", "height")}
        if any(type(value) is not int or not 1 <= value <= 4096 for value in dims.values()):
            raise ValueError(f"Set valid video width and height for {slug}.")
        source_dir = root / "introduction-media" / slug
        destination = output / "introductions" / slug
        media = {**dims}
        for field, suffixes in MEDIA_EXTENSIONS.items():
            name = entry.get(field, "")
            if field == "poster" and not name:
                media["poster"] = media["thumbnail"]
                continue
            if not isinstance(name, str) or not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.-]*", name):
                raise ValueError(f"{slug} needs a local {field} filename.")
            source = source_dir / name
            if source.suffix.lower() not in suffixes or source.is_symlink() or not source.is_file() or not source.stat().st_size:
                raise ValueError(f"Missing or invalid {field} for {slug}.")
            if field == "subtitles" and not source.read_text(encoding="utf-8-sig").startswith("WEBVTT"):
                raise ValueError(f"Subtitles for {slug} must be WebVTT.")
            published = field + source.suffix.lower()
            target = destination / "media" / published
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source, target)
            media[field] = f"/introductions/{slug}/media/{published}"
        (destination / "index.html").write_text(render_unlisted(g, entry, media), encoding="utf-8")
