#!/usr/bin/env python3
"""
Scan the photos/ folder and generate photos.json for the slideshow.

Put this file beside index.html. Add your images to the photos/ folder,
then run: python generate.py
"""

from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parent
PHOTO_DIR = ROOT / "photos"
OUTPUT_FILE = ROOT / "photos.json"

SUPPORTED_EXTENSIONS = {
    ".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp"
}


def natural_sort_key(filename: str):
    """Sort image names naturally: photo2 before photo10."""
    return [
        int(part) if part.isdigit() else part.casefold()
        for part in re.split(r"(\d+)", filename)
    ]


def main():
    PHOTO_DIR.mkdir(exist_ok=True)

    images = [
        path.name
        for path in PHOTO_DIR.iterdir()
        if path.is_file() and path.suffix.casefold() in SUPPORTED_EXTENSIONS
    ]
    images.sort(key=natural_sort_key)

    OUTPUT_FILE.write_text(
        json.dumps(images, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )

    print(f"Found {len(images)} image(s).")
    print(f"Updated: {OUTPUT_FILE}")

    if not images:
        print("Add JPG, PNG, WEBP, GIF, or BMP files to the photos folder.")
    print("Next: open the site using a local web server, or upload the folder to your host.")


if __name__ == "__main__":
    try:
        main()
    except OSError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(1)
