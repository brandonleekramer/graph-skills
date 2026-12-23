# Base-image art-direction prompt

The copy-paste prompt for the base art. It encodes the design system in
[`design-system.md`](design-system.md) so the generated image is symmetric, on-palette, and part
of the family — before any title or logo is added. `{curly braces}` mark fields to fill in.

Default tools: **Nano Banana (Gemini), GPT Image, or Flux.** Prefer a reference-image model
(Nano Banana / GPT Image) so you can attach existing headers for cohesion.

---

## Step 0 — Attach references (Nano Banana / GPT Image)

Before prompting, attach **2–4 headers from `design/blog-headers-high-quality/`** as reference
images. Choose ones close to the emblem or accent you want. Optionally attach the product icon
from `design/icons/`. This is the strongest cohesion lever — do not skip it when the tool
supports it. (Flux text-to-image has no image reference; see the Flux note below.)

Good reference picks by look:

- Mandala / atom emblem → `querying-blockchain-data-natural-language-mcp-skills.png`,
  `technical-roadmap.png`
- Logomark diamond emblem → `understanding-x402-erc8004.png`, `agent0-subgraphs-live-erc-8004-agent-economy.png`
- Product logomark hero → `verifiable-data-extraction.jpg` (Amp), `subgraphs-substreams-ai-applications-onchain-data.png`
- Cosmic-event / portal → `horizon-upgrade-live.jpg`

---

## The prompt

Fill in the five fields, then paste.

```
A wide 3:1 abstract cosmic key-art banner for The Graph, in the same visual family as the
attached reference images.

Composition: perfectly {symmetry} symmetric, center-weighted. A single glowing emblem sits
dead center on the axis; the outer thirds stay quiet and uncluttered.

Central emblem: {emblem}, sharply rendered and softly glowing.

Palette: a deep galaxy-dark field (#0C0A1D) with indigo navy (#17203E), bodied with Graph
Purple (#6F4CFF) and electric blue. The emblem and its central glow are {accent_name}
({accent_hex}), rising to a white-hot core (#F8F6FF) at the exact center. Dark vignette in the
corners. Space and ethereal darkness throughout.

Layers, back to front: a radial gradient brightest at center; a faint symmetric circuit-board /
sacred-geometry lattice filling the frame; soft-focus glowing rounded-diamond squares scattered
symmetrically with depth-of-field blur; {secondary_motifs}; then the central emblem; then a
strong central bloom with fine starfield particles.

Mood: premium, technical, cosmic, verifiable. High detail, volumetric glow, clean geometry.

No text, no words, no letters, no logos, no watermark. No people, devices, or real-world
objects. Not asymmetric, not off-center, not a flat corporate gradient.
```

### Fields

| Field | What goes here | Source |
|---|---|---|
| `{symmetry}` | `bilaterally` (mirror) or `radially / kaleidoscopically` (4-fold — preferred) | design-system §2 |
| `{emblem}` | The one central motif, described concretely | design-system §5 |
| `{accent_name}` / `{accent_hex}` | The product accent for this post's subject | design-system §3 accent map |
| `{secondary_motifs}` | 2–3 items, e.g. "diagonal chevron lines converging on the center and concentric orbital rings" | design-system §6 |

**Worked example** — a Substreams post about parallel indexing:

- `{symmetry}` → `radially / kaleidoscopically`
- `{emblem}` → `a glowing grid of nine rounded squares (the Substreams mark)`
- `{accent_name}` / `{accent_hex}` → `Substreams blue` / `#3289C8`
- `{secondary_motifs}` → `converging diagonal chevron lines and a faint grid-of-nine dot cluster echoed left and right`

---

## Per-tool notes

| Tool | Reference images | Aspect ratio | Notes |
|---|---|---|---|
| **Nano Banana (Gemini)** | Yes — attach 2–4 headers | Ask for 3:1; output is ~1024px, so upscale to 3750×1250 after | Best cohesion. Restate "perfectly symmetric, centered" — it drifts otherwise. |
| **GPT Image** | Yes — attach 2–4 headers | Generate at 1536×1024 landscape, then crop/extend to 3:1 and upscale | Strong at following the "no text / no logos" constraint. |
| **Flux** | Text-to-image only (use Flux Kontext/Redux to pass a reference) | Set dimensions to a 3:1 ratio (e.g. 1824×608), then upscale | Excellent bloom and geometry, weaker at strict symmetry — generate 3–4 and pick the most symmetric, or drive it with a symmetric reference via Kontext. |

Whatever the tool: generate **2–4 candidates**, never one. A reprompt here costs one message;
a weak base image discovered after composition costs three files downstream.

## Handoff

A human picks the keeper base image. Then take it to **`/design:blog-header` (Prompt 2)** to add
the title and logo lockups and export the card / SEO / header variants. Do not add type here.
