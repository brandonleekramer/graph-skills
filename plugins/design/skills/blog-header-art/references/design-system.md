# Blog header art — the design system

The rules that make every blog header look like part of one family. This file is the source of
truth for the *base art* (the symmetry, the palette, the geometry). It is derived from the
approved set in `design/blog-headers-high-quality/`. Edit the system here; the prompt template
and the SKILL point at this file so they never drift.

Colours are quoted from `design/COLORS.md`. Do not invent new hex values.

---

## 1. Canvas

- **Aspect ratio:** 3:1 wide banner. This is the master format, and it crops down cleanly to the
  square-ish card the downstream skill needs.
- **Master resolution:** generate as wide as the tool allows, then upscale to **3750 × 1250**
  (the standard in `design/blog-headers-high-quality/`). Print/hero variants use 2× at
  **7500 × 2500**.
- **Center-weighted composition.** The focal emblem sits dead center. Keep the outer thirds
  quiet, so the card crop (1600 × 900, centered) loses nothing important. Nothing critical lives
  near an edge.

## 2. The symmetry law (the strongest cohesion trait)

Every header is symmetric. This is the single trait a viewer reads first, and it is what makes
the set cohere.

- **Minimum:** strict bilateral mirror symmetry across the vertical center axis. The left half
  mirrors the right half.
- **Preferred:** 4-fold radial / kaleidoscopic symmetry — mirrored across both the vertical and
  the horizontal axis. Most of the strongest headers use this.
- The central emblem is centered on both axes.
- Small controlled asymmetries in light (a lens streak, a bokeh flare) are fine; the *structure*
  stays symmetric.

## 3. Palette (locked)

Dark blues and purples own roughly 70% of the field. One product accent is the glow at the
center. A warm accent is a spice, never a theme.

**Field / base (the dark ground)**

| Role | Colour | Hex |
|---|---|---|
| Deepest ground, corners, vignette | Galaxy Dark | `#0C0A1D` |
| Cool structural navy | Edge & Node Blue | `#17203E` |
| Near-black | Black | `#000000` |

**Dominant mids (the body of the field)**

| Role | Colour | Hex |
|---|---|---|
| Primary brand purple | Graph Purple | `#6F4CFF` |
| Deep purple | Deep purple | `#5D3FE0` |
| Electric / royal blue | Blue | `#679FEE` |
| Notification dark blue | Dark blue | `#4C66FF` |

**Glow accents (the center light)**

| Role | Colour | Hex |
|---|---|---|
| Magenta / fuchsia glow | Fuchsia | `#9C0997` |
| White-hot core (exact center only) | Spacesuit White | `#F8F6FF` |

**Warm complementary (spice — cap at ~10% of the frame, use in ~1 header of 3)**

| Role | Colour | Hex |
|---|---|---|
| Mustard / orange line work, lens streaks | Mustard | `#FF9E29` |
| Tycho orange | Tycho | `#F18A0E` |

### Per-product accent map

The product the post is about sets the **emblem/glow hue**. This is what lets a series read as
one family while each post still signals its own subject. Everything else in the palette stays
constant.

| Subject | Accent | Hex |
|---|---|---|
| Subgraphs | Graph Purple | `#6F4CFF` |
| Substreams | Blue | `#3289C8` |
| Token API | Fuchsia | `#9C0997` |
| Amp | Teal / Mint | `#00958B` |
| Tycho | Orange | `#F18A0E` |
| JSON-RPC | Deep magenta | `#940159` |
| Horizon | Graph Purple + fuchsia | `#6F4CFF` / `#9C0997` |
| General / brand / ecosystem | Graph Purple + fuchsia glow | `#6F4CFF` / `#9C0997` |

## 4. Layer recipe (back to front)

Build every header from the same stack. Vary the contents of the layers, never the stack.

1. **Base gradient field.** Radial, brightest at the exact center. White-hot core →
   product accent → Graph Purple → deep navy → near-black vignette in the corners.
2. **Texture layer.** Faint circuit-board / PCB lattice, or an intricate symmetric geometric
   pattern. Low contrast. Fills the whole frame. Symmetric.
3. **Mid bokeh layer.** Soft-focus glowing rounded-diamond squares (the Graph logomark
   silhouette), scattered symmetrically and softened by depth-of-field blur.
4. **Structure lines.** Diagonal chevrons/arrows converging on the center (the `><` / X framing),
   and/or concentric orbital rings centered on the emblem.
5. **Central emblem.** One sharp, bright, glowing motif on the center axis (see §5).
6. **Light.** Strong central bloom; optional horizontal lens-flare streak through the midline;
   fine particle/star dots.

## 5. Central emblem — pick ONE

| Emblem | When it fits | Seen in |
|---|---|---|
| Sacred-geometry mandala / seed-of-life / stylized atom with orbital nodes | The flagship look; conceptual or protocol-level topics | `querying-blockchain-data…`, `technical-roadmap` |
| The Graph logomark rounded-diamond, glowing, optionally nested or in an X of diamonds | Brand-forward or Subgraphs topics | `understanding-x402-erc8004`, `agent0-subgraphs-live…` |
| A product logomark as hero (Amp "A", Substreams grid-of-9 squares) | The post is squarely about one product | `verifiable-data-extraction`, `subgraphs-substreams…` |
| Abstract cosmic event — glowing ring, portal, eclipse | Milestones, launches, "something went live" | `horizon-upgrade-live` |

## 6. Secondary motifs — pick 2–3, keep them symmetric

Rounded-diamond bokeh squares · converging diagonal chevron lines · concentric circles /
orbital rings · circuit-board filigree texture · grid-of-9 dot clusters · starfield particles /
floating spheres · faint embedded monospace/terminal text.

Terminal text is rare: use it only when the topic is literally code or verification, keep it a
low-contrast background whisper, never the subject, and never rely on the model to spell real
words correctly — treat any rendered text as non-semantic texture.

## 7. Cohesion rules — how a series stays a family

- Same canvas, same symmetry law, same base palette, same layer recipe on every header.
- Vary only three things: (a) the product accent hue, (b) the central emblem, (c) which 2–3
  secondary motifs appear.
- Keep "space and ethereal darkness" as the mood floor, even for bright topics. This line is the
  connective tissue across the whole set.
- **Attach 2–4 existing headers from `design/blog-headers-high-quality/` as reference images**
  every time the tool accepts them (Nano Banana / GPT Image do). This is the strongest single
  lever for cohesion — it is the main reason to prefer a reference-image model here.

## 8. Avoid

- No text, titles, or logos composed into the base art. That is the downstream job of
  `/design:blog-header` (Prompt 2). The one exception is faint, non-semantic background terminal
  texture.
- No asymmetry, no off-center focal point, no single-corner composition.
- No flat corporate tech gradients, no generic "AI blue swoosh," no stocky 3D-render look.
- No literal photoreal objects — people, devices, cityscapes. This is abstract cosmic key art.
- Do not let orange/warm dominate; do not recolor product accents to hues outside §3.
- No busy detail at the edges — it breaks when the card crop cuts in.
