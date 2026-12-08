#!/usr/bin/env python3
"""Generate web-sized WebP thumbnails and full-size images from the media-grid originals.

Reads:  src/assets/media-grid/*.jpg
Writes: src/assets/media-grid/thumbs/*.webp (600px wide, for the on-page grid)
        src/assets/media-grid/full/*.webp   (1800px wide, for the lightbox)

EXIF orientation is applied, then all metadata is dropped. Originals are untouched.
Prints a ready-to-paste `galleryPhotos` array of filenames (no extension).
Usage: python3 tools/resize_media_grid.py
"""
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "assets" / "media-grid"
SIZES = {"thumbs": (600, 75), "full": (1800, 80)}  # name: (max width, webp quality)


def main():
    for name in SIZES:
        (SRC / name).mkdir(exist_ok=True)

    originals = sorted(p for p in SRC.iterdir() if p.suffix.lower() in {".jpg", ".jpeg"})
    entries = []
    for src in originals:
        with Image.open(src) as im:
            im = ImageOps.exif_transpose(im).convert("RGB")
            for name, (width, quality) in SIZES.items():
                out = im
                if im.width > width:
                    out = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
                dest = SRC / name / f"{src.stem}.webp"
                out.save(dest, "WEBP", quality=quality, method=6)  # no exif/icc passed -> stripped
                if name == "thumbs":
                    entries.append(f'"{src.stem}"')
        print(f"{src.name}: " + ", ".join(
            f"{n} {(SRC / n / (src.stem + '.webp')).stat().st_size // 1024} KB" for n in SIZES))

    print(f"\nProcessed {len(originals)} images. Paste into index.html:\n")
    print("    const galleryPhotos = [")
    for i in range(0, len(entries), 7):
        print("      " + ", ".join(entries[i:i + 7]) + ",")
    print("    ];")


if __name__ == "__main__":
    main()
