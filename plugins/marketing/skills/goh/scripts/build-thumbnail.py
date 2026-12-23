#!/usr/bin/env python3
"""Build the weekly Graph Office Hours image from the house template.

One image serves YouTube (thumbnail), X, Reddit, and Telegram. The script replaces only the
subtitle line on the template ("Episode #<n> · <Month D, YYYY> · 17:00 UTC · Discord").
The background, logo, and title stay untouched.

Usage:
  python3 build-thumbnail.py --number 290 --date 2027-01-05 --out "<dated folder>/graph-office-hours-010527.png"
  [--time "17:00 UTC"] [--place Discord]
  [--template drafts/graph-office-hours/templates/goh-thumbnail.png]

Needs Pillow, numpy, and opencv-python (cv2). Font: Poppins Regular (system font, or
design/typography/ in the repo as a fallback).
"""
import argparse, datetime, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, *[".."] * 6))
DEFAULT_TEMPLATE = os.path.join(REPO, "drafts/graph-office-hours/templates/goh-thumbnail.png")

# Geometry of the subtitle on the 1920x1080 template (measured from the Dec 23 2026 file).
# If the template changes, measure these again.
TEMPLATE_SIZE = (1920, 1080)
LINE_BOX = (930, 892, 1810, 944)  # x0, y0, x1, y1 region that holds the old text
LEFT_X = 946                      # text origin; lines up with the left edge of the title
BASELINE_Y = 926
FONT_PX = 31.3
TEXT_ALPHA = 0.76                 # white at this opacity matches the template's soft grey
RIGHT_LIMIT = 1860                # the line must end before this
SUPERSAMPLE = 4                   # draw large, then reduce, for exact glyph spacing

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/google-fonts/Poppins-Regular.ttf",
    os.path.expanduser("~/Library/Fonts/Poppins-Regular.ttf"),
    "/Library/Fonts/Poppins-Regular.ttf",
    os.path.join(REPO, "design/typography/Poppins - Alternative Font/Poppins-Regular.ttf"),
]


def find_font():
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            return p
    sys.exit("Poppins Regular not found. Install it or add its path to FONT_CANDIDATES.")


def erase_line(img):
    """Remove the old subtitle: inpaint its bright pixels from the background around them."""
    import cv2
    arr = np.array(img)
    x0, y0, x1, y1 = LINE_BOX
    mask = np.zeros(arr.shape[:2], np.uint8)
    mask[y0:y1, x0:x1] = (arr[y0:y1, x0:x1].min(axis=2) > 60).astype(np.uint8) * 255
    mask = cv2.dilate(mask, np.ones((5, 5), np.uint8))
    return Image.fromarray(cv2.inpaint(arr, mask, 5, cv2.INPAINT_TELEA))


def draw_line(img, text):
    s = SUPERSAMPLE
    font = ImageFont.truetype(find_font(), FONT_PX * s)
    right = LEFT_X + font.getlength(text) / s
    if right > RIGHT_LIMIT:
        sys.exit(f"The subtitle is too long (ends at x={right:.0f}, limit {RIGHT_LIMIT}).")
    top, height = BASELINE_Y - 60, 90
    layer = Image.new("L", (img.width * s, height * s), 0)
    ImageDraw.Draw(layer).text((LEFT_X * s, (BASELINE_Y - top) * s), text, font=font,
                               fill=round(255 * TEXT_ALPHA), anchor="ls")
    layer = layer.resize((img.width, height), Image.BOX)
    img.paste((255, 255, 255), (0, top), layer)
    return img


def label(number, date, time, place):
    return f"Episode #{number} · {date.strftime('%B')} {date.day}, {date.year} · {time} · {place}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--number", type=int, required=True, help="GOH episode number, e.g. 290")
    ap.add_argument("--date", required=True, help="call date, YYYY-MM-DD")
    ap.add_argument("--out", required=True)
    ap.add_argument("--time", default="17:00 UTC")
    ap.add_argument("--place", default="Discord")
    ap.add_argument("--template", default=DEFAULT_TEMPLATE)
    a = ap.parse_args()

    if os.path.abspath(a.out) == os.path.abspath(a.template):
        sys.exit("--out is the template itself. Write to the dated folder instead.")
    img = Image.open(a.template).convert("RGB")
    if img.size != TEMPLATE_SIZE:
        sys.exit(f"Template is {img.size}, expected {TEMPLATE_SIZE}. Measure the geometry again.")
    text = label(a.number, datetime.date.fromisoformat(a.date), a.time, a.place)
    img = draw_line(erase_line(img), text)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    img.save(a.out, optimize=True)
    print(f"{a.out}: {text} ({img.width}x{img.height}, {os.path.getsize(a.out) / 1e6:.2f} MB)")


if __name__ == "__main__":
    main()
