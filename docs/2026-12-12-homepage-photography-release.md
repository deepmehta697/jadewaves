# Homepage photography release

Approved for deployment by the user on 12 December 2026 (Asia/Kolkata).

Replaces the single homepage hero photograph with three owner-supplied images:
quarry landscape (`IMG_0541.jpeg`), material preparation yard (`IMG_0841.jpeg`)
and bulk-bag packing (`IMG_0505.jpeg`). Separate desktop/mobile crops are encoded
as responsive WebP images. No generated imagery or scene changes; export metadata
is stripped. Original source files and local preview exports are not published.

The slideshow keeps the headline fixed, advances every eight seconds and uses a
one-second crossfade. Previous/next and pause/play buttons have 44px targets.
Manual navigation and keyboard focus pause rotation. Hover, hidden tabs and an
offscreen hero suspend automatic changes; reduced-motion visitors start static.
Only the first image loads initially. Failed images retain the last good frame.

Integrated on production commit `728f682`, preserving its current hero headline,
supporting copy, typography, section order, Meet Deep page and searchable piping
catalogue. The older preview's homepage text/order are not restored.

Pre-release checks: 120 Python tests and 128 JavaScript tests pass, including
seven slideshow behaviour tests. Production artifact builds successfully;
responsive photograph targets, canonical/indexability and GA4 are checked.
The preview was reviewed at desktop and 320px/390px mobile widths. Live visual
verification follows the existing GitHub Pages deployment.
