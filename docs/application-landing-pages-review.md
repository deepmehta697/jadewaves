# Application landing pages — implementation review

16 December 2026 · Jade Waves Enterprise

## Delivery status

Implemented in the isolated `codex/application-landing-pages` checkout, based on production commit `5a430a3`. Nothing has been committed, pushed or deployed. Existing unrelated changes in the main workspace were left intact.

The mandatory keyword revision is verified separately in [the keyword placement report](application-keyword-placement-report.md), with exact generated-HTML evidence and a pre-publication overlap flag.

Local previews:

- [Silica sand for power plants](http://127.0.0.1:4173/applications/silica-sand-for-power-plants/)
- [Quartz sand for ceramics and tiles](http://127.0.0.1:4173/applications/quartz-sand-for-ceramics-and-tiles/)
- [Vietnamese quartz page](http://127.0.0.1:4173/vi/ung-dung/cat-thach-anh-cho-gom-su-va-gach-men/)

These links require the local preview server. The exported preview has `noindex,nofollow`, a disallow-all robots file and no Google Analytics scripts. Production source and the production build retain normal indexing and analytics settings. Do not upload the preview export as a production release.

## Pages and keyword ownership

| Page | Primary intent | Supporting coverage |
| --- | --- | --- |
| `/applications/silica-sand-for-power-plants/` | Silica sand for power plants; boiler bed silica sand | CFB/BFB and fluidized bed material, boiler bed sand specifications, particle distribution, chemistry, thermal compatibility, replenishment and Philippine procurement |
| `/applications/quartz-sand-for-ceramics-and-tiles/` | Quartz sand for ceramics; quartz sand for tiles | Ceramic and porcelain tile bodies, glazes, quartz sand/grits/powder, chemical composition, iron, whiteness, PSD and firing trials; Vietnam procurement |
| `/vi/ung-dung/cat-thach-anh-cho-gom-su-va-gach-men/` | Vietnamese application searches for cát thạch anh and bột thạch anh | Cát thạch anh dùng trong sản xuất gốm sứ; bột thạch anh cho ngành gốm sứ; nguyên liệu sản xuất gạch men/gốm sứ; bột thạch anh nhập khẩu từ Ấn Độ |

Keywords are strategic targets, not verified search-volume or ranking claims. Country-specific content appears in dedicated sections; the English titles, URLs and H1s remain internationally relevant. The new pages address application evaluation rather than targeting another broad “supplier India” page.

**Power page SEO title:** Silica Sand for Power Plants & Boiler Bed Material | Jade Waves

**Meta description:** Silica sand for power plants and boiler bed applications. Review CFB boiler requirements, discuss specifications and request sample evaluation from India.

**H1:** Silica Sand for Power Plants & Boiler Bed Applications

**Quartz page SEO title:** Quartz Sand for Ceramics & Tiles | Jade Waves Enterprise

**Meta description:** Quartz sand for ceramics and tiles from India. Compare Premium grits and 150/325 mesh powder, review specifications and request sample evaluation.

**H1:** Quartz Sand for Ceramics & Tile Manufacturing

The Vietnamese title, description, H1 and complete body copy are localized separately. Both applications prominently use the exact tagline **Know us before you need us.** The relationship section welcomes evaluation while prospects retain their current supplier; an immediate purchase is not required.

## Existing-page audit and cannibalization

The production silica product page, quartz product page, Vietnam quartz buyer guide and silica exporter guide returned HTTP 200, self-referencing canonical URLs and `index,follow` during the audit. Their existing titles, descriptions, H1s and canonical URLs are preserved and regression-tested. HTTP/indexability checks do not establish whether Google currently indexes a URL; Search Console access was not used.

| Existing page | Retained role |
| --- | --- |
| `/products/silica-sand/` | Broad product range, commercial supply, chemistry, sizing, packing and general applications |
| `/products/quartz-sand-for-ceramics/` | Quartz sand, grits and powder range, distinct grade references and supply enquiry |
| `/blog/quartz-sand-supplier-india-vietnam-buyers-guide/` | Import/RFQ preparation for Vietnam buyers |
| `/blog/silica-sand-exporter-from-india/` | General silica export buyer guidance |

The quartz product page already mentions ceramics. The new application page adds substantially deeper body/glaze/porcelain guidance, raw-material form selection, incoming versus fired colour, analytical methods, PSD, trial acceptance and repeat-order alignment. It links back to the commercial grade range and the import guide. This differentiates search intent without changing the existing product URL or merging established pages.

Some terminology overlap is natural. After launch, compare query-to-page impressions and clicks in Search Console over several weeks. If the wrong page persistently appears for a specific intent, refine anchors and page emphasis using observed data. No rankings or indexing outcomes are promised.

## Internal links

- Silica product page → power-plant application page.
- Silica exporter guide → power-plant application page.
- Quartz product page → ceramics application page.
- Vietnam quartz buyer guide → ceramics application page.
- Power application → silica product range, published silica parameter sheet and operations page.
- English/Vietnamese quartz applications → quartz range, separate Q1, Q2 and powder parameter sheets, and Vietnam buyer guide.
- Quartz applications → feldspar and kaolin as complementary materials, with quartz remaining the subject.
- English and Vietnamese application pages link directly to each other.
- Existing navigation, contact methods and footer destinations remain available.

## Technical SEO and localization

All three pages have distinct metadata, a single H1, self-referencing production canonical, Open Graph/Twitter information and application-specific share imagery. The English/Vietnamese quartz pair carries reciprocal `en`, `vi` and `x-default` alternates, with English the default. The Vietnamese page uses `lang="vi"` and `og:locale="vi_VN"`.

All three routes are included in the 48-URL production sitemap and publication whitelist. New pages use WebPage and BreadcrumbList structured data. No invented Product offers, ratings, certifications or case-study relationships were added, and FAQ rich results are not promised.

Vietnamese localization covers body text, navigation labels, technical tables, FAQs, CTAs, form labels/placeholders, submission messages, footer labels and CAPTCHA language. The exact English brand tagline remains intact. Links to existing English technical PDFs and the English buyer guide are labeled as English. Backend product identity remains `Quartz Sand`, while the visible field is Vietnamese.

**Native-speaker review is still needed**, particularly ceramic terminology, form tone and commercially preferred phrasing. This is an authored translation, not a certified or native-reviewed translation. Linked pre-existing English pages were not translated as part of this application-page scope.

## Content accuracy and confirmation items

The pages explain selection parameters without assigning invented numeric specifications or universal approvals. On 16 December, the user's two screenshots supplied four Premium quartz grit size references and two powder references, now reproduced as HTML tables alongside the five extracted photographs on both quartz application pages. Every supplied number, percentage and comparison sign is preserved. Premium references have not been assigned to Q1/Q2. Existing Q1, Q2 and powder documents remain distinct. Published silica packing includes 50 kg/jumbo bags; the quartz range lists jumbo bags. Other formats and order-specific arrangements require confirmation.

The quality sections describe an acceptance process to agree with the buyer. They do not claim an established in-house laboratory, mandatory batch-test program, new certification or guaranteed sample capability. No Philippine/Vietnamese warehouse, office, customer history, manufacturing or mine ownership is asserted.

Before offering a specific material or committing an order, confirm:

1. **Boiler application:** OEM/model, CFB/BFB type, fuel and ash chemistry, sieve-by-sieve PSD, thermal/agglomeration assessment and the plant's acceptance limits. High SiO₂ alone does not establish suitability.
2. **Ceramic application:** selected grade/form, current analysis and analytical methods, contamination/moisture limits, PSD/residue and actual formulation/firing-trial results. Incoming whiteness does not guarantee fired colour.
3. **Evidence:** identified sample/lot, current available results, sampling method and any separately agreed testing scope or charges.
4. **Commercial arrangements:** sample quantity/cost, transport, order quantity, packing protection, availability, lead time, destination documents and shipment terms.

## Forms and analytics

The existing enquiry form, delivery endpoint, CAPTCHA and payload contract are reused. Only name and email are required. Application context is prefilled; technical CTAs select `TDS` and sample CTAs select `Sample`. No new file-upload service or paid service was introduced.

`application_cta_click` records intent separately from `generate_lead`. A lead is recorded only after the endpoint confirms successful delivery. Fixed parameters distinguish `boiler_bed`/`ceramics_tiles`, technical/sample intent and `en`/`vi`. Form text, email addresses, phone numbers and private notes are excluded from these event parameters. Query strings and fragments are excluded from the explicit event page location.

The new event parameters have not been registered as GA4 custom dimensions in the account. Register `application`, `inquiry_intent` and `content_language` as event-scoped dimensions if they are needed in GA4 exploration reports; verify production events in DebugView after launch. The local export intentionally does not send analytics.

## Validation

- Production static build succeeded; new application/language directories are included.
- **129 Python tests and 135 JavaScript tests passed: 264 total.** Coverage includes exact screenshot specification transcription and English/Vietnamese numeric parity, canonical/hreflang/schema, assets/fragments, sitemap, retained metadata, forms, catalogue identity, intent tracking, confirmed success, failures, duplicate prevention and Vietnamese error/CAPTCHA handling.
- Two pre-existing tests expected previously withdrawn Salt/Copper Slag document links. Both failures were reproduced against the unmodified production baseline; assertions now reflect the existing request-document policy. No withdrawn documents were restored.
- Browser review covered desktop 1440px, mobile 390px and narrow 320px layouts, both language directions, FAQ disclosure, sample selection, translated mobile navigation and contained technical-table scrolling.
- A 320px form-width problem was found and fixed with scoped minimum-width/grid rules. The translated navigation also retains Vietnamese accessible labels after opening/closing.
- Responsive WebP hero variants, eager/high-priority hero loading, lazy lower-page photography and existing reduced-motion behavior are used. No 3D runtime or new framework was added. No Lighthouse score or Core Web Vitals outcome is claimed.
- No real customer enquiry was submitted and no CAPTCHA was solved. Delivery paths were tested with mocked transports; production inbox delivery and real analytics reporting still need a controlled post-launch check.

Screenshots are saved in `/Users/deepmehta/Documents/Jadewaves/output/reviews/application-pages-2026-12-16/`. Desktop viewport requests were 1440px and mobile 390px/320px; saved bitmap widths exclude the browser scrollbar. Full-page screenshots show expanded page content after scrolling through reveal sections. Some captures predate the final invisible accessible-label correction; page layout is unchanged.

## Images and references

The user's existing bulk-bag photograph is reused for packing context. Hero photographs are clearly credited application references, not Jade Waves facilities, employees, customers or supplied projects:

- [Biomass power plant, Ospitale di Cadore — Tiia Monto](https://commons.wikimedia.org/wiki/File:Biomass_power_plant.jpg), CC BY-SA 3.0.
- [Ceramic forming, Sèvres Grand Atelier — Coyau](https://commons.wikimedia.org/wiki/File:S%C3%A8vres_-_Grand_atelier_-_calibrage_022.jpg), CC BY-SA 3.0.

Resized WebP adaptations retain the same license. Visible credits/source/license links appear on the pages; details are recorded in `assets/applications/photo-licenses.txt`.

Technical research informed the explanations, without copying competitor marketing or treating industry guidance as proof of Jade Waves capabilities:

- [Valmet BFB boiler guidance](https://www.valmet.com/energyproduction/bfb-boilers) and [CFB boiler guidance](https://www.valmet.com/energyproduction/cfb-boilers/).
- [Chalmers research on fluidized-bed interactions](https://publications.lib.chalmers.se/records/fulltext/200334/local_200334.pdf).
- [Sibelco ceramics applications](https://www.sibelco.com/en/applications/ceramics) and [silica material guidance](https://www.sibelco.com/en/materials/silica).
- [Google guidance for localized page versions](https://developers.google.com/search/docs/specialty/international/localized-versions).

## Google Search Console — after publication

1. Publish the production artifact after content/design review; do not use the noindex local export.
2. Open the existing verified property for `jadewavesenterprise.com`. Inspect each of the three exact production URLs listed above, replacing the local origin with `https://jadewavesenterprise.com`.
3. Run **Test live URL**. Confirm HTTP 200, indexability, rendered content, self-canonical, accessible CSS/images and reciprocal language links. Check the Vietnamese page is not canonicalized to English.
4. Submit or resubmit `https://jadewavesenterprise.com/sitemap.xml` in Sitemaps, then request indexing once per new canonical URL where the option is available. A successful request is not an indexing guarantee.
5. Monitor Page indexing, sitemap processing and Search results. Compare application queries and country/language performance against the original product/guide pages. Review Google's selected canonicals after crawling.
6. Check successful technical/sample events in GA4 with a controlled test after deployment, coordinating any real inbox test with the business.

No Search Console submissions, production configuration changes, paid services or SEO automations were performed for this preview.
