# SEO follow-through — 7 December 2026

## Scope

Three catalogue-backed HDPE range pages, contextual internal links, a descriptive
Downloads snippet, dedicated contact-intent events and expanded keyword targets.
The existing 220-item catalogue, approved PDF, 16 material/decorative product
identities, brand headline and market list are retained.

New canonical routes:

- `/products/hdpe-pipes/`
- `/products/hdpe-butt-fusion-fittings/`
- `/products/hdpe-electrofusion-fittings/`

The pages use the reviewed catalogue JSON for item identities, sizes, images and
PDF references. They explain different selection requirements and link to each
other and the existing full range. No prices, ratings, certifications, grades or
project evidence are invented. CollectionPage, BreadcrumbList and ItemList
describe the ranges. The sitemap contains 45 canonical pages and 117 product
image references, including the 21 references on the new pages. New content dates
are explicitly recorded as 7 December, not derived from a build timestamp.

Keyword monitoring is supplemented in `config/seo-targets.json` and merged by
`scripts/seo/config.py`. Existing local configuration, credentials and market
filters remain intact; default Search Console scope still excludes India.
No automation is created or resumed. Contact event semantics and limitations
are documented in `contact-intent-tracking.md`.

## Pre-release observations

Read-only reporting on 7 December compared finalized Search Console dates
6 November–3 December against 9 October–5 November. Excluding India, reported
property totals were 8 vs 6 clicks, 887 vs 556 impressions and average positions
20.74 vs 22.47. All-market totals were 12 vs 10 clicks and 1,035 vs 638 impressions.
Page/query detail did not reconcile with property totals, so it was not used to
attribute clicks or claim precise page-level growth.

GA4 property 527330659 reported 18 vs 14 Organic Search sessions on the production
host, all countries, in its Asia/Calcutta timezone. No `generate_lead` row was
reported in the latest period; one was reported in the preceding period, with
none attributed to Organic Search on the 13 October QA date. Contact messages
outside the form cannot be inferred from these figures. Search Console uses
Pacific dates. Volumes are small and this is an observational comparison, not
proof of causality or an effect of the 7 December release.

An eight-URL stored-index sample showed the homepage and silica sand, feldspar,
grouting sand, rubber granules and marble chips indexed. HDPE’s parent range and
Downloads were unknown to Google. The sitemap API last recorded 40 web pages
downloaded on 29 November, without errors on the current sitemap. The obsolete
`sitemap.website.xml` submission reported one error. Its cleanup and the current
sitemap resubmission must be recorded only after the live release is verified.

## Verification and release

The production build and site verifier pass for 45 active pages and 27 linked
technical documents. All 114 Python tests and 109 JavaScript tests pass, including
catalogue identity, reciprocal links, event privacy, unchanged confirmed-lead
semantics and analytics failure handling. Whitespace checks pass. Publication
and subsequent Google sitemap acceptance are verified separately after release.
No browser-based mobile check, Core Web Vitals score or successful GA4 ingestion
is claimed. The saved localhost browser denial is respected; no alternate
rendering surface is used.
