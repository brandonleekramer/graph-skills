#!/usr/bin/env python3
"""Make a Graph x partner channel logo: purple gradient circle, The Graph
logomark on the left, the partner mark in white on the right.

Usage:
  python3 make_channel_logo.py --name pancakeswap --mark pancake.svg --out design/channel-logos
Options:
  --mark       partner mark: .svg (preferred, ideally a mono/white variant) or .png/.webp
  --size       max side of the partner mark in px on the 640 canvas (default 168)
  --keep-color keep the mark's own colors instead of turning it white
  --knockout-dark  raster marks only: make dark pixels transparent, for app icons
               where a dark glyph sits on a light or coloured tile
Writes graph-<name>.svg, graph-<name>.png (640) and graph-<name>@2x.png (1280).
Needs rsvg-convert and Pillow.
"""
import argparse, base64, io, os, re, subprocess, tempfile
from PIL import Image

GRAPH = ('M29 43.9999C19.08 43.9999 11 35.9299 11 25.9999C11 16.0699 19.08 7.9999 29 7.9999C38.92 7.9999 47 16.0699 47 25.9999'
 'C47 35.9299 38.92 43.9999 29 43.9999ZM29 13.9999C22.38 13.9999 17 19.3799 17 25.9999C17 32.6199 22.38 37.9999 29 37.9999'
 'C35.62 37.9999 41 32.6199 41 25.9999C41 19.3799 35.62 13.9999 29 13.9999ZM34.12 61.1199L46.12 49.1199C47.29 47.9499 47.29 46.0499 46.12 44.8799'
 'C44.95 43.7099 43.05 43.7099 41.88 44.8799L29.88 56.8799C28.71 58.0499 28.71 59.9499 29.88 61.1199C30.47 61.7099 31.23 61.9999 32 61.9999'
 'C32.77 61.9999 33.54 61.7099 34.12 61.1199ZM50 7.3999C48.02 7.3999 46.4 9.0199 46.4 10.9999C46.4 12.9799 48.02 14.5999 50 14.5999'
 'C51.98 14.5999 53.6 12.9799 53.6 10.9999C53.6 9.0199 51.98 7.3999 50 7.3999Z')
CX, CY = 462, 326  # centre of the right-hand slot, matched to the Mayan template

def rsvg(svg_text, w, out):
    with tempfile.NamedTemporaryFile('w', suffix='.svg', delete=False) as f:
        f.write(svg_text)
    subprocess.run(['rsvg-convert', '-w', str(w), '-h', str(w), f.name, '-o', out], check=True)
    os.unlink(f.name)

def mark_href(path, knockout=False):
    """Return (data URI, tight alpha bbox in px of a 1000px render, render size)."""
    ext = os.path.splitext(path)[1].lower()
    raw = open(path, 'rb').read()
    if ext == '.svg':
        txt = raw.decode()
        vb = re.search(r'viewBox="([^"]+)"', txt)
        if vb:
            _, _, vw, vh = map(float, vb.group(1).replace(',', ' ').split())
        else:
            vw = float(re.search(r'width="([\d.]+)', txt).group(1)); vh = float(re.search(r'height="([\d.]+)', txt).group(1))
        side = 1000
        W, H = (side, round(side * vh / vw)) if vw >= vh else (round(side * vw / vh), side)
        tmp = tempfile.mktemp(suffix='.png')
        subprocess.run(['rsvg-convert', '-w', str(W), '-h', str(H), path, '-o', tmp], check=True)
        im = Image.open(tmp).convert('RGBA'); os.unlink(tmp)
        uri = 'data:image/svg+xml;base64,' + base64.b64encode(raw).decode()
    else:
        im = Image.open(io.BytesIO(raw)).convert('RGBA'); W, H = im.size
        if knockout:
            lum = im.convert('L').point(lambda v: 0 if v < 70 else (255 if v > 140 else (v - 70) * 255 // 70))
            from PIL import ImageChops
            im.putalpha(ImageChops.darker(im.getchannel('A'), lum))
        if max(W, H) < 400:  # upscale small rasters so the edges stay smooth
            k = 800 // max(W, H); im = im.resize((W * k, H * k), Image.LANCZOS); W, H = im.size
        buf = io.BytesIO(); im.save(buf, 'PNG')
        uri = 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()
    bbox = im.getchannel('A').point(lambda a: 255 if a > 8 else 0).getbbox()
    if not bbox:
        raise SystemExit('The mark has no visible pixels: is it white-on-transparent or empty?')
    return uri, bbox, (W, H)

def build(name, mark, size, keep_color, knockout=False):
    uri, (x0, y0, x1, y1), (W, H) = mark_href(mark, knockout)
    s = size / max(x1 - x0, y1 - y0)
    tx = CX - (x1 - x0) * s / 2 - x0 * s
    ty = CY - (y1 - y0) * s / 2 - y0 * s
    filt = '' if keep_color else ' filter="url(#white)"'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="640" height="640" viewBox="0 0 640 640">
<defs>
<linearGradient id="fill" x1="0.18" y1="0.08" x2="0.82" y2="0.92">
<stop offset="0" stop-color="#6B45E8"/><stop offset="0.45" stop-color="#2F2275"/><stop offset="0.75" stop-color="#0D0C26"/><stop offset="1" stop-color="#0A0A1E"/></linearGradient>
<linearGradient id="rim" x1="0.2" y1="0" x2="0.8" y2="1">
<stop offset="0" stop-color="#8C60EA"/><stop offset="0.5" stop-color="#3A2A8A"/><stop offset="1" stop-color="#121038"/></linearGradient>
<filter id="white" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1 0"/></filter>
</defs>
<rect width="640" height="640" fill="#000"/>
<circle cx="320" cy="320" r="314" fill="url(#fill)" stroke="url(#rim)" stroke-width="6"/>
<path transform="translate(56.1 190.1) scale(3.9)" fill="#fff" d="{GRAPH}"/>
<g transform="translate({tx:.2f} {ty:.2f}) scale({s:.5f})"{filt}><image width="{W}" height="{H}" xlink:href="{uri}" href="{uri}"/></g>
</svg>'''

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--name', required=True); ap.add_argument('--mark', required=True)
    ap.add_argument('--out', default='.'); ap.add_argument('--size', type=int, default=168)
    ap.add_argument('--keep-color', action='store_true')
    ap.add_argument('--knockout-dark', action='store_true')
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    svg = build(a.name.lower(), a.mark, a.size, a.keep_color, a.knockout_dark)
    base = os.path.join(a.out, f'graph-{a.name.lower()}')
    open(base + '.svg', 'w').write(svg)
    rsvg(svg, 640, base + '.png'); rsvg(svg, 1280, base + '@2x.png')
    print('wrote', base + '.svg', base + '.png', base + '@2x.png')
