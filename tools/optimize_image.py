#!/usr/bin/env python3
"""Make web-sized WebP copies of an image (EXIF orientation applied, metadata dropped).

Usage: python3 tools/optimize_image.py SOURCE OUT_DIR WIDTH[:QUALITY] [WIDTH[:QUALITY] ...]
Example: python3 tools/optimize_image.py photo.jpg src/assets/opt 800:72 1400:72

Writes OUT_DIR/<source name>-<width>.webp for each width (quality defaults to 78).
Images narrower than the requested width are not upscaled.
"""
import sys
from pathlib import Path

from PIL import Image, ImageOps

DEFAULT_QUALITY = 78


def main(argv):
    if len(argv) < 4:
        sys.exit(__doc__)
    source, out_dir = Path(argv[1]), Path(argv[2])
    out_dir.mkdir(parents=True, exist_ok=True)

    with Image.open(source) as im:
        im = ImageOps.exif_transpose(im)
        im = im.convert("RGBA" if "A" in im.getbands() else "RGB")
        for spec in argv[3:]:
            width, _, quality = spec.partition(":")
            width, quality = int(width), int(quality or DEFAULT_QUALITY)
            out = im
            if im.width > width:
                out = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
            dest = out_dir / f"{source.stem}-{width}.webp"
            out.save(dest, "WEBP", quality=quality, method=6)
            print(f"{dest}  {out.width}x{out.height}  {dest.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main(sys.argv)
