# Co-Marketing Card — Design Spec

Read this before building the social design asset (Step 6). The cards in
`design/comarketing/` are the ground truth — always study 3–4 of them (pick ones with
different brand colors, e.g. `arbitrum.jpg`, `tron.jpg`, `stellar.jpg`, `katana.jpg`)
before building, and compare your output against them.

## The template is a BLEND, not a fixed background

Every card is the same composition — a **two-zone blend**:

- **Left / top-left = the PARTNER's brand.** Their brand color(s), and usually a piece of
  their actual brand artwork or texture: Blast's yellow wireframe cityscape, TRON's red
  triangle particles, Stellar's gold brushstroke, World Chain's spectrum bands, Katana's
  hexagon motif + corner icon. The whole left field takes on the partner's hue.
- **Right / bottom-right = The Graph.** A deep purple/indigo field with The Graph's
  **circuit-line pattern** in thin white lines. This zone is identical on every card.
- **The middle blends** the partner's color into The Graph's purple; the circuit pattern
  is strong on the right and fades out toward the left.
- **Centered stack:** partner logo on top, a white `+`, then The Graph's white lockup.

So the background is *part partner, part The Graph* — that integration is the whole point.
A card that's just The Graph's circuit pattern with a logo dropped on top (no partner
brand on the left) is wrong — that was an earlier mistake; don't repeat it.

### Logo treatment
Most partner logos are the **white knockout** (Arbitrum, Base, TRON, Injective, World
Chain, Katana, Robinhood…). A few keep the brand-color logo (Blast = yellow) or sit on a
small light plate (Stellar). Match the partner's standard treatment; default to white.
The `+` and The Graph lockup are always white. Center of the partner logo ≈ (960, 365)
in the 1920×1080 frame; `+` ≈ (960, 547); The Graph lockup ≈ (960, 709).

## Build it with the bundled template + script

The bundled assets reproduce this system:

- `assets/comarketing-card-template.html` — the blend layout: a partner→Graph color
  gradient, an optional partner-artwork slot (top-left, auto-faded), The Graph circuit
  overlay (right, fading left), and the centered logo stack (The Graph lockup embedded).
- `assets/graph-circuit.png` — The Graph's circuit-line pattern as a transparent white
  layer (extracted from the house pattern). Keep it next to the HTML.
- `scripts/compose_card.py` — injects the partner's colors + logo (+ optional artwork)
  and renders to 1920×1080 with headless Chromium.
- `scripts/recolor_white.py` — turns a colored transparent logo into a white knockout.

```bash
python scripts/compose_card.py \
  --logo   "/path/to/partner-white-logo.png" \
  --out    "./<chain>.jpg" \
  --brand1 "#08140d" --brand2 "#0e3a22" --glow "#00C805" \   # partner brand colors (left→mid, + glow)
  --art    "/path/to/partner-brand-art.png"                  # optional, best parity
```

Requires Playwright + Chromium (`pip install playwright && python -m playwright install chromium`)
and Pillow for the recolor helper.

### Getting the partner's brand inputs (Step 6.2)
From the partner's brand / press / media kit, collect:
1. **Brand colors** — 2–3 hex values (a primary + a bright accent for the glow). These
   drive `--brand1` / `--brand2` / `--glow`.
2. **The logo** — white knockout preferred; run `recolor_white.py` if you only have a
   colored transparent one.
3. **A brand texture / illustration** (optional but ideal) — a pattern, gradient art, or
   key visual from their kit to pass as `--art`. This is what makes cards like Blast/TRON/
   Stellar feel co-branded rather than color-only. If you can't get one, a color-only
   card (good brand gradient + glow) still reads as on-brand.

Brandfetch is a convenient source but may block automated fetches (403) — fall back to the
partner's own newsroom/brand page, or a public logo source, or ask the user to drop assets in.

## The Graph's own assets (already in the repo)
- **White lockup:** `design/logos/the-graph-logo/The Graph - Logo - Light.svg` / `.png`
- **Brand kit (colors, fonts):** `design/brand-kit/the-graph-brand-kit.zip`
- **Background textures:** `design/illustrations/`
- **`partner-template.jpg`** in `design/comarketing/` is a blank *Graph-only* pattern
  plate (no partner brand). It's useful as the circuit source, but on its own it is NOT a
  finished card — the partner-brand left zone must still be added.

## Quality checklist
- 1920×1080. Left clearly carries the **partner's brand** (color + art), right is The
  Graph's purple + circuit; they blend across the middle.
- Circuit pattern continuous (no rectangular gaps), strong right, faded left.
- Logo stack centered: partner logo, `+`, The Graph lockup — all crisp; partner logo in
  the right treatment (usually white).
- Side-by-side with 2–3 real cards, it reads as a sibling — same balance and feel.
- Saved as `<chain>.jpg`.
