# Introduction videos

The public introduction is at `/meet-deep/`. It uses the original recording, portrait frame, reviewed English captions, and the existing recipient-tagged email links.

## To add an industry or prospect video

1. Record the relevant video and prepare a checked English WebVTT caption file. Pick a time in the recording where you want the thumbnail taken.
2. Give Codex the video and caption files, the industry or recipient label, any headline and one short supporting line, and the frame time. For a prospect, optionally supply the company, the product of interest, and the reply destination. Use a name only for footage recorded for that recipient and only if it is suitable for an unlisted public URL.
3. Ask for a local preview and the email block. Approve publishing separately. Copy the rendered thumbnail and text into the email, with the text link as a fallback for email editors that strip image links.

The preparation tool needs FFmpeg and Pillow already available locally. For example:

```sh
python3 scripts/prepare_introduction.py add --category industry --industry 'Glass and ceramics' \
  --video /path/to/recording.mp4 --subtitles /path/to/captions.vtt --frame 8.5 \
  --supporting 'A short introduction to the Jade Waves glass and ceramics range.'
```

For a prospect, use `--category prospect --recipient 'Display label'`. Other fields are available via `add --help`. The tool generates a random prospect URL, web-ready portrait or landscape MP4, matching poster and 600-pixel JPEG, and an email HTML block and plain-text fallback under `output/introductions/<slug>/`. The public thumbnail can be regenerated with `public-thumbnail`. Prefer the existing tracking-link tool for personalized send links to the public video.

The site build reads `config/introductions.json` and copies the selected assets from `introduction-media/<slug>/`. Removing a record removes its page and assets from the next build. For a review build, run `SITE_PREVIEW=1 python3 scripts/build_site.py --regenerate` and then `python3 scripts/preview_introductions.py`. The review build disables production Analytics and routes the form away from production. The local examples are marked as layouts and use the public video. No industry or prospect page ships until real, approved media has been added and entered in the configuration.

## Visibility and reporting

Unlisted pages and files can be opened by anyone with their URL. The pages have noindex and nofollow markup and are absent from navigation and sitemap. The site source repository is public, so anything committed there can also be found through the repository or its history. Keep private information and confidential documents out of both the video and configuration. A real access-control requirement would need separate hosting.

Analytics event names begin with `meet_deep_`, `intro_industry_`, or `intro_prospect_`. Each category sends page visits, video starts, 25%, halfway, 75% and 100% watched, plus contact and product CTA events. Playback time is measured from the player’s played ranges. The 100% event requires reaching the end and allows a small browser timing tolerance. Use the `eventName` and `pageLocation` dimensions in GA4 to distinguish categories and campaign codes. The existing private public-link report continues to show its original visit, start, halfway and finish measures. Analytics events do not confirm who watched.

## Hosting and the former URL

The primary site is hosted on GitHub Pages. The old `/hear-from-ceo/` page is a static redirect with a canonical link and preserves query parameters and fragments when JavaScript is available. GitHub Pages serves that HTML with HTTP 200. A true HTTP 301 on the branded hostname needs a separately approved host or edge rule. No DNS or hosting migration has been made.

GitHub Pages publishes static media with the site and has site-size and bandwidth limits. Keep introductions short, retain the optimized MP4s, and review the total site size as the library grows. The preparation tool rejects encodes of 95 MB or larger to leave room under GitHub’s per-file limit.
