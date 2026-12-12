"""Crop the owner's photographs without generating or replacing scene content.

Run once with the directory of the three original JPEGs. Originals stay outside
published assets. Exports remove EXIF (including location) and retain natural
colour; the website supplies the text-readability overlay.
"""
from pathlib import Path
import argparse
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
PHOTOS = [
    ('quarry', 'IMG_0541.jpeg', (0, 550, 4032, 2818), (1050, 450, 2940, 2970)),
    ('material-yard', 'IMG_0841.jpeg', (0, 756, 4032, 3024), (800, 504, 2690, 3024)),
    ('bulk-bags', 'IMG_0505.jpeg', (0, 560, 4032, 2828), (1200, 400, 3090, 2920)),
]


def prepare(source):
    destination = ROOT / 'assets/homepage-photography'
    destination.mkdir(parents=True, exist_ok=True)
    for name, original, desktop_box, mobile_box in PHOTOS:
        image = ImageOps.exif_transpose(Image.open(source / original)).convert('RGB')
        if image.size != (4032, 3024):
            raise ValueError(f'Unexpected source dimensions: {original}: {image.size}')
        for width in (768, 1280, 1920):
            cropped = image.crop(desktop_box).resize((width, width * 9 // 16), Image.Resampling.LANCZOS)
            cropped.save(destination / f'{name}-{width}.webp', quality=84, method=6)
        for width in (420, 840):
            cropped = image.crop(mobile_box).resize((width, width * 4 // 3), Image.Resampling.LANCZOS)
            cropped.save(destination / f'{name}-mobile-{width}.webp', quality=84, method=6)
    print(f'Prepared three authentic photographs in {destination}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    prepare(parser.parse_args().source)
