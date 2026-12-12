"""Render local-only layout previews with the public introduction video."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import generate_site
from templates import introductions

OUTPUT = ROOT / "_site" / "__review"
previews = {
    "industry": ("A quick introduction for industrial minerals",
                 "See how Jade Waves introduces its industrial minerals range to buyers."),
    "prospect": ("A personal introduction for your team",
                 "See how a private-link video page would look for a customer introduction."),
}
for category, (headline, supporting) in previews.items():
    directory = OUTPUT / category
    directory.mkdir(parents=True, exist_ok=True)
    page = introductions.render_unlisted(vars(generate_site), {
        "category": category,
        "slug": "layout-preview",
        "headline": headline,
        "supporting_text": supporting,
    }, introductions.PUBLIC_MEDIA, preview=True)
    (directory / "index.html").write_text(page, encoding="utf-8")
print(OUTPUT)
