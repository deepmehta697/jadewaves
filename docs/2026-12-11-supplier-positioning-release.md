# Supplier positioning and brand consistency release

Approved for production by the user on 11 December 2026 (Asia/Kolkata), following
the supplier-positioning and concise-copy previews.

- The permanent tagline is "Before you need us, know us." in shared branding.
- The approved hero supporting text is exactly "Industrial Minerals and
  Construction materials"; the existing campaign headline is retained.
- Homepage copy and four evaluation steps clearly describe Jade Waves as the
  supplier being evaluated. Product categories, search, media and enquiry
  infrastructure remain in place.
- The enquiry section includes the existing professional portrait, Managing
  Partner role, clickable contact details and name/email-only required fields.
- All listed countries are labelled markets open for enquiries, as explicitly
  confirmed by the user; no completed-shipment history is asserted.
- Company copy, relevant metadata and product schema align with the approved
  supply/export positioning without unsupported manufacturing ownership claims.
- Canonical product addresses, product data, grades and sitemap are unchanged.

Pre-release verification: 119 Python and 121 JavaScript tests passed. The
production artifact was checked across 45 canonical pages, including local asset
targets, 545 section links, unique IDs, normal indexability, GA4 presence and
absence of localhost/preview parameters. Preview exports, reports and unrelated
workspace apps are excluded from the publishing artifact.

The design was previously reviewed on desktop, tablet and mobile. No fresh live
email enquiry or analytics test event was submitted for this release. Existing
mail delivery code and CAPTCHA protections are preserved; offline forwarding,
failure/retry and confirmed-success analytics checks pass. File uploads remain
unsupported by the existing JSON enquiry endpoint.
