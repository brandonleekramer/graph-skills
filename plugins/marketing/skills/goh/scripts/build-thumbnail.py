#!/usr/bin/env python3
"""Build the Graph Office Hours YouTube thumbnail from the house template.

Replaces the "GOH #<n> - <Month D, YYYY>" line on the template and keeps everything else
(background, logo, title, youtube.com/@graphprotocol line) untouched.

Usage:
  python3 build-thumbnail.py --number 282 --date 2026-11-03 --out "<dated folder>/graph-office-hours-110326.png"
  [--template drafts/graph-office-hours/templates/goh-youtube-template.png]

Needs Pillow, numpy, and opencv-python (cv2). Font: Poppins Bold (system font, or
design/typography/ in the repo as a fallback).
"""
import argparse, datetime, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, *[".."] * 6))
DEFAULT_TEMPLATE = os.path.join(REPO, "drafts/graph-office-hours/templates/goh-youtube-template.png")

# Geometry of the date line on the 1280x720 template (measured from the Oct 27 2026 file).
LINE_BOX = (380, 604, 900, 644)   # glyphs end at y=640; the next line starts at y=648
_unused = None   # x0, y0, x1, y1 region that holds the old text
CENTER_X = 640                    # the line is centered on the canvas
CAP_TOP = 615                     # top of the capital letters
FONT_PX = 30                      # Poppins Bold size that matches the template
FILL = (248, 246, 255)            # Spacesuit White

FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf",
    os.path.expanduser("~/Library/Fonts/Poppins-Bold.ttf"),
    "/Library/Fonts/Poppins-Bold.ttf",
    os.path.join(REPO, "design/typography/Poppins - Alternative Font/Poppins-SemiBold.ttf"),
]


def find_font():
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            return p
    sys.exit("Poppins Bold not found. Install it or add its path to FONT_CANDIDATES.")


def erase_line(img):
    """Remove the old date text by inpainting the bright glyph pixels from the glow around them."""
    import cv2
    arr = np.array(img.convert("RGB"))
    x0, y0, x1, y1 = LINE_BOX
    mask = np.zeros(arr.shape[:2], np.uint8)
    region = arr[y0:y1, x0:x1].astype(int)
    # glyphs are near-white; the background glow under them is dark blue
    glyph = (region.min(axis=2) > 90).astype(np.uint8) * 255
    mask[y0:y1, x0:x1] = glyph
    mask = cv2.dilate(mask, np.ones((5, 5), np.uint8), iterations=2)
    mask[y1 + 2:, :] = 0
    bgr = cv2.cvtColor(arr, cv2.COLOR_RGB2BGR)
    out = cv2.inpaint(bgr, mask, 7, cv2.INPAINT_TELEA)
    # a light blur inside the box hides inpaint seams
    blur = cv2.GaussianBlur(out, (0, 0), 3)
    soft = cv2.GaussianBlur(mask, (0, 0), 4).astype(float)
    soft[y1 + 2:, :] = 0          # never touch the youtube.com line below
    soft = soft[..., None] / 255.0
    out = (out * (1 - soft) + blur * soft).astype(np.uint8)
    return Image.fromarray(cv2.cvtColor(out, cv2.COLOR_BGR2RGB))


def label(number, date):
    return f"GOH #{number} - {date.strftime('%B')} {date.day}, {date.year}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--number", type=int, required=True, help="GOH episode number, e.g. 282")
    ap.add_argument("--date", required=True, help="call date, YYYY-MM-DD")
    ap.add_argument("--out", required=True)
    ap.add_argument("--template", default=DEFAULT_TEMPLATE)
    a = ap.parse_args()

    date = datetime.date.fromisoformat(a.date)
    img = erase_line(Image.open(a.template))
    draw = ImageDraw.Draw(img)
    font = ImageFont.truetype(find_font(), FONT_PX)
    text = label(a.number, date)
    l, t, r, b = draw.textbbox((0, 0), text, font=font)
    cap_offset = draw.textbbox((0, 0), "G", font=font)[1]
    x = CENTER_X - (r - l) / 2 - l
    y = CAP_TOP - cap_offset
    draw.text((x, y), text, font=font, fill=FILL)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    img.save(a.out)
    print(f"{a.out}: {text}")


if __name__ == "__main__":
    main()
