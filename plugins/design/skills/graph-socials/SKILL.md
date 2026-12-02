---
name: graph-socials
description: >
  Composite on-brand social and blog header art from a photo background using a self-contained
  HTML/React template — no generative model needed. Drops the uploaded photo behind The Graph
  chrome (top rule with end-diamonds + logomark, THE GRAPH eyebrow, centered title, bottom rule
  with thegraph.com) and exports PNGs at every canvas size: card (1600×900), wide header
  (3750×1250), header-with-text (1600×900), and X article header (1600×640). Use when the user
  says "/graph-socials", "new blog asset", "new social header", "make a social card", "header art
  for this post", or hands over a title plus a background image. This is the deterministic
  photo-composite path; for the ChatGPT + Claude Design generative variant workflow, see
  /design:blog-header.
---

# /graph-socials — photo-background social & blog assets

Turn one uploaded photo plus a title into a full set of on-brand header images. The template
does the composition deterministically: the exact photo becomes the background, and all brand
chrome comes from `chrome.jsx`. A side panel previews every size and exports each as a PNG.

## When to use
- A post or announcement needs header/social art built from a supplied photo.
- An existing asset needs a new size, re-crop, or tone adjustment.

## When NOT to use
- Generative base-image art (ChatGPT / Claude Design workflow, three blog variants) →
  `/design:blog-header`.
- Procedural / generated art styles (plexus, cubes, datafall, portal) → the separate
  `Blog Assets.html` + `art.jsx` system, not this skill.
- Blog copy itself → `/marketing:gtm-blog`.

## Inputs
- **Required:** the post **title**; a campaign **`<slug>`** (lowercase-hyphenated, matches
  `drafts/<slug>/` and `utm_campaign`); the **background photo** (usually an upload).
- **Optional:** an `objectPosition` focal point, and brightness/contrast/saturate tone notes.

## Files (in `assets/`)
- `_TEMPLATE Blog Asset.html` — start here for each new post. Self-contained: React + Babel +
  `html-to-image` from CDN, the `SIZES` map, the preview panel, and PNG export wiring.
- `chrome.jsx` — `TextChrome`, `GraphGlyph`, `Rule`, `Diamond`. The brand chrome. Never
  hand-roll these; every asset shares them.
- `brand/` — background images actually used by assets. Copy uploads here; never reference
  `uploads/` directly.

## Process

1. **Copy the template.** `assets/_TEMPLATE Blog Asset.html` → `<Post Title>.html` in the
   working folder. Keep `chrome.jsx` and `brand/` beside it.

2. **Fill the placeholders.**
   - `{{TITLE}}` — 3 places: the `<title>` tag and both `TextChrome`/`Asset` title strings.
     Use a literal `\n` to force a line break; raise `lineHeightMult` (default 1.2) for more
     space between title lines — never `wordSpacing`.
   - `{{SLUG}}` — 2 places: the `brand/<slug>-bg.png` image path and the download filename.

3. **Place the background.** Copy the uploaded photo into `brand/<slug>-bg.png`. Use the exact
   uploaded photo as an `<img>` with `objectFit:'cover'`. Do NOT recreate it as SVG art.

4. **Frame and tone.** Two knobs handle almost every note:
   - `objectPosition` (e.g. `'60% 66%'`) to center a focal point / "move it up".
   - `filter: brightness()/contrast()/saturate()` to darken or let texture show through.

5. **Preview and export.** Open the HTML. The side panel offers a radio preview per size and a
   PNG download button per size. Export the sizes the post needs.

## Sizes

The `SIZES` map drives both the preview panel and the export. Adding a row wires both up
automatically.

| key | dimensions | text |
|---|---|---|
| `card` | 1600×900 | no |
| `header3750` | 3750×1250 | no |
| `header1600` | 1600×900 | yes |
| `xarticle` | 1600×640 (5:2) | yes |

URL params: `?view=<key>` shows one size bare; `?export` strips chrome/shadow for clean capture.

## Output
- `<Post Title>.html` (the working file) plus `brand/<slug>-bg.png`.
- Exported PNGs named `thegraph-<slug>-<sizeKey>-<w>x<h>.png` (e.g.
  `thegraph-lisbon2026-card-1600x900.png`).

## Guardrails
- Font is **Poppins** for these assets (`font="'Poppins', sans-serif"`).
- All chrome comes from `TextChrome` in `chrome.jsx` — top rule + logomark, `THE GRAPH` eyebrow,
  centered title, bottom rule + `thegraph.com`. Never hand-roll.
- Use the exact uploaded photo; never procedurally recreate it here.
- In-image text follows repo `STYLE.md` and `GLOSSARY.md` — always "The Graph", never "Graph"
  alone. Approved logo lockups and clear-space only; no recoloring or distortion.
- Anything with a claim or logo rendered inside the image still clears gate **G2 (brand/legal)**
  before distribution.
