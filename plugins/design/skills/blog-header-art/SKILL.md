---
name: blog-header-art
description: >
  Art-direct the base image for a blog header so it is symmetric, on-palette, and cohesive with
  the rest of The Graph's headers — the creative step upstream of /blog-header. Carries the
  design system (canvas, symmetry law, locked palette, per-product accent map, layer recipe,
  emblem and motif vocabulary) and turns a blog topic into a filled, ready-to-run base-image
  prompt for Nano Banana / GPT Image / Flux, plus reference-image picks. Use when the user says
  "/blog-header-art", "design the header", "I need the initial header design", "make a base image
  for this post", "art direction for the header", or is struggling to get symmetry, the right
  colors, or a consistent look across posts. Hands the chosen base image to /design:blog-header
  for title, logo, and the card/SEO/header variants.
---

# /blog-header-art — Base-image art direction

The creative front end of the header workflow. `/blog-header` already turns a base image into the
three shipped variants; what it does not do is design that base image. Its Prompt 1 is thin
("inspiration + space and ethereal darkness"), so symmetry, palette, and a consistent look across
posts are left to chance. This skill owns that: it applies The Graph's header design system and
produces a specific, filled base-image prompt so every post starts from art that already belongs
to the family.

## When to use
- A blog draft is approved and needs its header, and you want the base art directed — not left to
  a generic prompt.
- Headers across recent posts feel inconsistent (symmetry, color, or motif) and you want them
  pulled back into one look.
- You need a base image before running `/design:blog-header`.

## When NOT to use
- Adding the title, logo lockup, or exporting card / SEO / header sizes → that is
  `/design:blog-header` (Prompt 2), downstream of this.
- Blog copy → `/marketing:gtm-blog`. Diagrams or interactive demos → `/marketing:gtm-devrel`.
- Per-platform social covers → `/design:graph-socials`.

## Inputs
- **Required:** the blog **topic** (one line), and the **subject/product** it is about
  (Subgraphs, Substreams, Token API, Amp, Tycho, Horizon, JSON-RPC, or general/ecosystem).
- **Optional:** a preferred **emblem** idea, a **reference header** to match, and the campaign
  **`<slug>`**.

If the subject is unclear, ask which product the post is about — it sets the accent color and is
the one input that makes the header signal its topic.

## Process

1. **Load the system.** Read `references/design-system.md` (the DNA) and
   `references/prompt-template.md` (the fillable prompt). Colors come from `design/COLORS.md`;
   never invent hex values.

2. **Make the three choices.** Everything else is locked. Decide only:
   - **Accent** — from the per-product accent map (design-system §3). This is the emblem/glow hue.
   - **Emblem** — pick ONE central motif (design-system §5).
   - **Secondary motifs** — pick 2–3, kept symmetric (design-system §6).
   Default the symmetry to radial/kaleidoscopic unless there is a reason to use plain bilateral.

3. **Pick references.** Choose 2–4 headers from `design/blog-headers-high-quality/` closest to the
   chosen emblem/accent (the prompt template lists picks by look). These get attached to the image
   tool. Cohesion comes mostly from this step.

4. **Fill the prompt.** Complete the five fields in `references/prompt-template.md` and surface the
   finished prompt plus the reference list, ready to paste.

5. **Generate candidates.** In Nano Banana / GPT Image (attach the references) or Flux, generate
   **2–4** base images at a 3:1 ratio. No text, no logos. Upscale the keeper toward 3750 × 1250.

6. **A human picks the keeper.** Surface the candidates and stop. Never self-select — rejecting a
   base image costs one reprompt; rejecting a finished set costs three files.

7. **Hand off.** Take the chosen base image to `/design:blog-header` (Prompt 2) for title, logo
   lockups, and the card / SEO / header exports, then its gate G2 brand check.

## Output
- A filled, paste-ready base-image prompt (from the template).
- The 2–4 reference headers to attach.
- 2–4 generated base-image candidates for a human to choose from.
- Optional: save the keeper into `drafts/<slug>/assets/base.png` if a campaign folder exists.

## Model selection
Prefer a **reference-image model** — **Nano Banana (Gemini)** or **GPT Image** — so existing
headers can be attached for cohesion. **Flux** is an option for its bloom and geometry but has no
native image reference and drifts on symmetry; generate more candidates and pick the most
symmetric. This ranking is empirical; when it changes, update the per-tool table in
`references/prompt-template.md`, not this process.

## Guardrails
- Vary only accent, emblem, and secondary motifs. Canvas, symmetry law, base palette, and layer
  recipe stay constant across every header — that constancy is the cohesion.
- Symmetry is non-negotiable: bilateral at minimum, radial preferred. Restate it in the prompt for
  tools that drift.
- No text, titles, or logos in the base art (faint non-semantic terminal texture is the only
  exception). Type and logos are `/design:blog-header`'s job.
- Keep dark blues/purples dominant (~70%); the accent is the center glow; warm orange is capped
  spice (~10%), not a theme. Never recolor a product accent outside design-system §3.
- A human picks the base image. This skill does not self-select.
- Terminology: always "The Graph", never "Graph" alone; product names per repo `STYLE.md`.

## Next
→ `/design:blog-header` to compose the title/logo and export the three variants.
