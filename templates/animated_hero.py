"""Homepage-only material showcase. Coordinates use the unchanged 1942 × 809 master."""
from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).resolve().parents[1]


def render():
    config = json.loads((ROOT / 'templates/hero-materials.json').read_text())
    image = json.loads((ROOT / 'assets/home-hero/image-manifest.json').read_text())
    srcset = ', '.join(v['src'] + ' ' + str(v['width']) + 'w' for v in image['variants'])
    data = json.dumps(config, separators=(',', ':')).replace('<', '\\u003c')
    return '''<section class="rw-hero rw-hero--materials" aria-labelledby="page-heading" data-material-hero>
      <div class="mh-artwork">
        <img class="mh-image" src="/assets/home-hero/materials-1600.webp" srcset="''' + escape(srcset, quote=True) + '''" sizes="(max-width:900px) 183vw,100vw" width="1942" height="809" fetchpriority="high" loading="eager" decoding="async" alt="Illustrated industrial materials composition: structural steel, HDPE pipes, quartz grits, resin-coated sand, steel shots and silica sand." />
        <svg class="mh-overlay" viewBox="0 0 1942 809" preserveAspectRatio="xMidYMid meet" aria-hidden="true" focusable="false">
          <g class="mh-annotation">
            <circle class="mh-marker-ring" r="8" /><circle class="mh-marker" r="3" />
            <path class="mh-trace" pathLength="1" />
            <text class="mh-label"></text>
          </g>
        </svg>
      </div>
      <div class="ml-container rw-hero-content mh-copy">
        <p class="rw-kicker">Jade Waves Enterprise</p>
        <h1 id="page-heading">Know us before<br>you need us.</h1>
        <p class="mh-support"><strong>Your industrial supply partner from India.</strong></p>
        <p class="mh-description">From raw materials and manufacturing consumables to finished industrial products.</p>
        <div class="rw-actions"><a class="button button--light" href="/products/">Explore Products ↗</a><a class="button rw-ghost" href="#supplier-qualification">Evaluate Our Products ↗</a></div>
      </div>
      <div class="mh-controls" hidden aria-label="Material animation controls">
        <span class="mh-counter" aria-hidden="true">01 / 06</span>
        <button class="mh-toggle" type="button" aria-label="Pause material animation" aria-pressed="false"><span class="mh-toggle-icon" aria-hidden="true"></span><span class="mh-toggle-text">Pause</span></button>
        <button class="mh-next" type="button" aria-label="Show next material"><span aria-hidden="true">→</span></button>
      </div>
      <script type="application/json" class="mh-config">''' + data + '''</script>
    </section>'''


def assets(html):
    # Retain the existing social previews as well as title, description and schema.
    html = html.replace('content="https://jadewavesenterprise.com/assets/home-hero/materials-1600.webp"', 'content="https://jadewavesenterprise.com/assets/refinement/hero-1600.webp"')
    html = html.replace('content="Illustrated industrial materials composition: structural steel, HDPE pipes, quartz grits, resin-coated sand, steel shots and silica sand."', 'content="Bulk bags prepared for industrial material handling"')
    return html.replace('</head>', '<link rel="stylesheet" href="/assets/home-hero/hero.css" />\n</head>', 1).replace('</body>', '<script src="/assets/home-hero/hero.js" defer></script>\n</body>', 1)
