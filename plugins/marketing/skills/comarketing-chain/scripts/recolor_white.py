#!/usr/bin/env python3
"""
Recolor a transparent logo to solid white (knockout), preserving its alpha.

Most co-marketing cards use the partner's WHITE logo. Brand kits often only give you a
colored transparent PNG/SVG — this converts any such logo to white without touching the
shape or edges (keeps anti-aliasing via the alpha channel).

Usage:
    python recolor_white.py --in partner-logo.png --out partner-white.png

For an SVG, rasterize it to a tall transparent PNG first (e.g. render at ~600px height
with a headless browser or `rsvg-convert`/`cairosvg`), then run this on the PNG.
Requires Pillow (pip install pillow).
"""
import argparse
from PIL import Image


def recolor(inp, out):
    im = Image.open(inp).convert("RGBA")
    r, g, b, a = im.split()
    white = Image.new("RGBA", im.size, (255, 255, 255, 0))
    white.putalpha(a)  # solid white everywhere the original had opacity
    white.save(out)
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    print("wrote", recolor(a.inp, a.out))
