"""Prepare a real introduction video, matching thumbnail and email handoff."""
from __future__ import annotations

import argparse
from html import escape
import json
from pathlib import Path
import re
import secrets
import shutil
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://jadewavesenterprise.com"
FONTS = ROOT / "scripts" / "intro_fonts"
JADE, INK, IVORY = "#0e5a50", "#1f2523", "#f3f0e8"


def run(ffmpeg, *args):
    subprocess.run([ffmpeg, "-hide_banner", "-loglevel", "error", "-nostdin", *map(str, args)], check=True)


def heading_lines(draw, title, size, width):
    font = ImageFont.truetype(str(FONTS / "InstrumentSerif-Regular.ttf"), size)
    if title == "Before you need us, know us.":
        lines = ["Before you need us,", "know us."]
    else:
        lines = [""]
        for word in title.split():
            combined = (lines[-1] + " " + word).strip()
            if lines[-1] and draw.textlength(combined, font=font) > width:
                lines.append(word)
            else:
                lines[-1] = combined
    if len(lines) > 3 or any(draw.textlength(line, font=font) > width for line in lines):
        return heading_lines(draw, title, size-2, width) if size > 23 else None
    return font, lines


def thumbnail(frame, title, output):
    image = Image.new("RGB", (600, 338), IVORY)
    portrait = ImageOps.fit(frame.convert("RGB"), (230, 338), Image.Resampling.LANCZOS, centering=(.5, .42))
    image.paste(portrait, (370, 0))
    with Image.open(ROOT / "assets" / "jade-waves-logo-transparent.png") as logo:
        icon = logo.convert("RGBA").crop((185, 88, 427, 233))
        icon.thumbnail((32, 22), Image.Resampling.LANCZOS)
        image.paste(icon, (28, 26), icon)
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, 4, 337), fill=JADE)
    sans = ImageFont.truetype(str(FONTS / "InstrumentSans.ttf"), 14)
    draw.text((69, 29), "Jade Waves Enterprise", font=sans, fill=JADE)
    draw.line((28, 61, 340, 61), fill="#cccfc5")
    fit = heading_lines(draw, title, 49, 312)
    if fit is None:
        raise ValueError("Thumbnail heading is too long. Use a shorter industry or recipient label.")
    font, lines = fit
    for index, line in enumerate(lines):
        draw.text((28, 83 + index * (font.size - 3)), line, font=font, fill=INK)
    draw.ellipse((28, 251, 83, 306), fill=JADE)
    draw.polygon([(51, 268), (51, 289), (67, 278)], fill=IVORY)
    draw.text((97, 269), "Watch the video", font=sans, fill=JADE)
    for quality in (94, 88, 80, 70):
        image.save(output, "JPEG", quality=quality, optimize=True)
        if output.stat().st_size < 150_000:
            break


def email_files(folder, url, image, title):
    url, image, title = (escape(item, quote=True) for item in (url, image, title))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "email.html").write_text(f'''<!doctype html>
<html lang="en"><meta charset="utf-8"><title>Jade Waves email block</title>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:600px">
<tr><td><a href="{url}"><img src="{image}" width="600" alt="{title}"
style="display:block;width:100%;max-width:600px;height:auto;border:0"></a></td></tr>
<tr><td style="padding-top:12px;font:14px Arial,sans-serif"><a style="color:#0e5a50"
href="{url}">Click here to watch the video</a></td></tr></table></html>
''', encoding="utf-8")
    (folder / "fallback.txt").write_text(f"Click here to watch the video: {url}\n", encoding="utf-8")


def prepare_public(args):
    folder = ROOT / "output" / "introductions" / "public"
    folder.mkdir(parents=True, exist_ok=True)
    video = ROOT / "assets" / "meet-deep" / "deep-mehta-introduction.mp4"
    output = ROOT / "assets" / "meet-deep" / "deep-mehta-email-600.jpg"
    with TemporaryDirectory() as temporary:
        frame = Path(temporary) / "frame.png"
        run(args.ffmpeg, "-ss", args.frame, "-i", video, "-frames:v", 1, frame)
        with Image.open(frame) as photo:
            thumbnail(photo, "Before you need us, know us.", output)
    email_files(folder, BASE + "/meet-deep/", BASE + "/assets/meet-deep/" + output.name,
                "Before you need us, know us.")
    print(output)


def prepare_campaign(args):
    config = ROOT / "config" / "introductions.json"
    entries = json.loads(config.read_text(encoding="utf-8"))
    if args.category == "industry":
        if args.recipient or args.company:
            raise ValueError("Industry videos must use an industry label without recipient names.")
        if not args.industry:
            raise ValueError("An industry name is required for an industry introduction.")
        slug = args.slug or re.sub(r"[^a-z0-9]+", "-", args.industry.lower()).strip("-")
        title = f"A quick introduction for {args.industry}"
    else:
        label = args.recipient or args.company
        if not label:
            raise ValueError("Supply a recipient or company label for a personally recorded video.")
        slug = "p-" + secrets.token_hex(12)
        title = f"A personal introduction for {label}"
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) or any(row["slug"] == slug for row in entries):
        raise ValueError("Choose a valid, unused industry slug.")
    if not args.subtitles.read_text(encoding="utf-8-sig").startswith("WEBVTT"):
        raise ValueError("Provide a checked English WebVTT caption file.")
    folder = ROOT / "introduction-media" / slug
    with TemporaryDirectory() as temporary:
        work = Path(temporary)
        video, poster, still = (work / name for name in ("video.mp4", "poster.jpg", "thumbnail.jpg"))
        run(args.ffmpeg, "-i", args.video.resolve(), "-map", "0:v:0", "-map", "0:a:0?",
            "-map_metadata", "-1", "-map_chapters", "-vf",
            "scale='min(iw,1440)':'min(ih,1440)':force_original_aspect_ratio=decrease:force_divisible_by=2,format=yuv420p",
            "-c:v", "libx264", "-profile:v", "main", "-crf", "24", "-maxrate", "1750k", "-bufsize", "3500k",
            "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", video)
        if video.stat().st_size >= 95_000_000:
            raise ValueError("Video exceeds the repository's safe size budget. Use a shorter recording.")
        run(args.ffmpeg, "-ss", args.frame, "-i", video, "-frames:v", 1, "-q:v", 3, poster)
        with Image.open(poster) as photo:
            width, height = photo.size
            thumbnail(photo, title, still)
        folder.mkdir(parents=True, exist_ok=False)
        for file in (video, poster, still):
            shutil.copy2(file, folder / file.name)
        shutil.copy2(args.subtitles, folder / "captions.vtt")
    entries.append({
        "category": args.category, "slug": slug, "headline": args.headline or title,
        "supporting_text": args.supporting, "industry": args.industry or "",
        "recipient_name": args.recipient or "", "company_name": args.company or "",
        "product_of_interest": args.product or "", "cta_destination": args.cta or "",
        "video": "video.mp4", "poster": "poster.jpg", "thumbnail": "thumbnail.jpg",
        "subtitles": "captions.vtt", "width": width, "height": height,
    })
    config.write_text(json.dumps(entries, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    url = BASE + "/introductions/" + slug + "/"
    email_files(ROOT / "output" / "introductions" / slug, url, url + "media/thumbnail.jpg", title)
    print(url)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ffmpeg", default=shutil.which("ffmpeg") or "ffmpeg")
    subs = parser.add_subparsers(dest="command", required=True)
    public = subs.add_parser("public-thumbnail")
    public.add_argument("--frame", type=float, default=75.4)
    add = subs.add_parser("add")
    add.add_argument("--category", choices=["industry", "prospect"], required=True)
    add.add_argument("--video", type=Path, required=True)
    add.add_argument("--subtitles", type=Path, required=True)
    add.add_argument("--frame", type=float, required=True)
    add.add_argument("--supporting", required=True)
    for name in ("industry", "slug", "recipient", "company", "product", "headline", "cta"):
        add.add_argument("--" + name)
    args = parser.parse_args()
    try:
        if args.command == "public-thumbnail":
            prepare_public(args)
        else:
            prepare_campaign(args)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
