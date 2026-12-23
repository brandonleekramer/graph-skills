#!/usr/bin/env python3
"""
Render a co-marketing card by blending the partner's brand into The Graph's template.

The card is a BLEND, matching design/comarketing/: the partner's brand (color + optional
brand artwork) fills the LEFT / top-left, The Graph's deep-purple + circuit-line pattern
fills the RIGHT / bottom-right, and the two transition across the middle. The centered
stack is: partner logo, "+", The Graph lockup.

This script injects the partner's colors + logo (+ optional artwork) into
assets/comarketing-card-template.html and renders it to a 1920x1080 PNG/JPG with a
headless Chromium (Playwright). The Graph circuit layer (assets/graph-circuit.png) and
The Graph lockup are already wired into the template.

Usage:
    python compose_card.py \
        --logo   /path/to/partner-logo.png \
        --out    ./<chain>.jpg \
        --brand1 "#08140d" --brand2 "#0e3a22" --glow "#00C805" \
        [--art  /path/to/partner-brand-artwork.png] \
        [--template assets/comarketing-card-template.html] \
        [--logo-height 120] [--circuit-opacity 0.5]

Colors come from the partner's brand kit:
  --brand1  partner color at the far LEFT edge
  --brand2  partner color blending toward center
  --glow    accent color for the soft top-left glow (usually the partner's brightest brand color)
  --graph-mid / --graph-deep  The Graph purple on the right (defaults are on-brand; rarely change)

Notes:
- Prefer the partner's WHITE knockout logo (transparent PNG). A few partners keep a
  brand-color logo (e.g. Blast yellow) — pass whatever matches their standard treatment.
  Use scripts/recolor_white.py first if you only have a colored transparent logo.
- --art is optional but gets you closest to the real set: drop in a piece of the partner's
  brand texture/illustration and it's auto-faded into the top-left.
- Requires Playwright + Chromium:  pip install playwright  &&  python -m playwright install chromium
"""
import argparse, os, tempfile
from pathlib import Path


def file_url(p):
    return Path(p).resolve().as_uri()


def render(args):
    tpl_path = Path(args.template)
    html = tpl_path.read_text()
    html = html.replace("PARTNER_LOGO_PATH", file_url(args.logo))
    if args.art:
        html = html.replace('src="PARTNER_ART_PATH"', f'src="{file_url(args.art)}"')
    else:
        html = html.replace('src="PARTNER_ART_PATH"', 'src=""')

    override = f"""<style>:root{{
      --brand-1:{args.brand1}; --brand-2:{args.brand2}; --brand-glow:{args.glow};
      --graph-mid:{args.graph_mid}; --graph-deep:{args.graph_deep};
      --partner-logo-height:{args.logo_height}px; --circuit-opacity:{args.circuit_opacity};
    }}</style></head>"""
    html = html.replace("</head>", override)

    # Write the render file INTO the template's folder so graph-circuit.png resolves.
    render_path = tpl_path.parent / "_render_tmp.html"
    render_path.write_text(html)
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
            pg.goto(render_path.resolve().as_uri())
            pg.wait_for_timeout(500)
            ext = args.out.lower().rsplit(".", 1)[-1]
            if ext in ("jpg", "jpeg"):
                pg.screenshot(path=args.out, type="jpeg", quality=92)
            else:
                pg.screenshot(path=args.out)
            b.close()
    finally:
        try: os.remove(render_path)
        except OSError: pass
    return args.out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Render a partner×TheGraph co-marketing card")
    ap.add_argument("--logo", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--template", default=str(Path(__file__).resolve().parent.parent / "assets" / "comarketing-card-template.html"))
    ap.add_argument("--brand1", default="#2b4cf0")
    ap.add_argument("--brand2", default="#3a2fb0")
    ap.add_argument("--glow", default="#6f8cff")
    ap.add_argument("--graph-mid", dest="graph_mid", default="#241a63")
    ap.add_argument("--graph-deep", dest="graph_deep", default="#160f3c")
    ap.add_argument("--art", default=None)
    ap.add_argument("--logo-height", type=int, default=120)
    ap.add_argument("--circuit-opacity", type=float, default=0.5)
    args = ap.parse_args()
    print("wrote", render(args))
