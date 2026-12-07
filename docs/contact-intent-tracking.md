# Contact intent tracking — 7 December 2026

The shared site script records these events for primary clicks on Jade Waves’
existing business contact links:

| Event | Interaction |
| --- | --- |
| `contact_whatsapp_click` | Opens the business WhatsApp link |
| `contact_email_click` | Opens an email draft to the export desk |
| `contact_phone_click` | Opens the business telephone link |

These measure intent, not sent messages, connected calls or qualified enquiries.
They are not emitted as `generate_lead` and are not automatically marked as key
events. The existing server-confirmed form lead remains unchanged.

Event names are separate so the standard GA4 event-name report can distinguish
channels without requiring a new custom dimension or changing Google settings.
Each payload contains only a fixed contact method, canonical page origin/path,
fixed title and empty referrer. Destinations, draft bodies, link text, query
strings and fragments are not included. These overrides apply to these custom
events; they do not change GA4’s existing page-view or automatic-event settings.

Delegation supports links updated by catalogue/carousel scripts and clicks on
nested icons. Cancelled clicks, other destinations and non-primary clicks are
ignored. No handler blocks or waits for navigation; missing or blocked analytics
does not affect the contact link. No live test inquiry or external message is
sent during verification.

For reporting, use property `527330659`, event name and the production host
`jadewavesenterprise.com`. Keep organic-channel contact counts separate from
all-traffic contact counts and from `generate_lead`. Apply the desired market
scope explicitly: the repository’s Search Console reporting excludes India by
default, whereas unfiltered GA4 totals cover all countries. The 13 October
Website QA Test is a non-commercial form lead, not a contact-click event.

Offline checks:

```sh
node --test scripts/tests/contact_analytics.test.cjs scripts/tests/inquiry_analytics.test.cjs
```

Browser receipt in GA4 is not established
by these tests; Realtime and subsequent API event rows can verify real activity
after release, subject to consent and blockers.
