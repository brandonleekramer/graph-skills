---
name: blog-header
description: >
  Produce the three on-brand header images every blog post ships with — card, SEO, and wide
  header — from one generated base image. Sets brand context from design/blog-training/,
  carries the two prompts (base image generation, then variants with title/logo composition),
  enforces the canvas specs and filename convention, and files the results in
  design/blog-headers/ for loading into blog staging. Use when the user says "/blog-header",
  "make the blog header", "create the header images", "we need a header for this post", or
  after a blog draft clears gate G1. Stops at gate G2 (brand/legal check).
---

# /blog-header — Blog header, card & SEO images

Three files per post, one base image. The generative step is taste-driven and human-judged;
everything after it is deterministic composition. This skill carries the context, prompts,
specs, naming, and filing — a human still runs the two image tools.

## When to use
- A blog draft is approved (gate G1) and needs its header set.
- An existing post needs its header regenerated or resized.

## When NOT to use
- Per-platform social covers → that workflow is orphaned by the `/gtm-designs` split; see
  `graph-design-workflow.md` §5.
- Blog copy itself → `/marketing:gtm-blog`.
- Interactive demos or diagrams → `/marketing:gtm-devrel`.

## Inputs
- **Required:** the final approved blog **title**; the campaign **`<slug>`**; a **visual
  inspiration** (a place, motif, or physical metaphor for the topic).
- **Optional:** a reference header from `design/blog-headers/` to match; a must-include product
  icon or chain mark.

If the inspiration is missing, ask for it — do not invent one. It is the single field that
makes each header specific to its post.

## Process

1. **Read the specs.** Load `references/prompts.md` (both prompts, verbatim) and
   `../../../marketing/references/brand-style.md` (asset paths, logo rules).

2. **Step 1 — base image.** In **ChatGPT**, use *add files* to reference the
   `design/blog-training/` folder, setting brand context. Then run **Prompt 1** from
   `references/prompts.md` with `{inspiration}` filled in. Generate 2–4 candidates.
   *Attach the folder every time, in a fresh chat.* Do not request text or logos here.

3. **Human picks the keeper.** Surface the candidates and stop. Rejecting a base image costs
   one reprompt; rejecting a finished set costs three files. Never self-select.

4. **Step 2 — variants.** In **Claude Design**, under **The Graph's account**, start from the
   chosen base image and run **Prompt 2** with `{title}` filled in. Three outputs:

   | Variant | Canvas | Type & logos |
   |---|---|---|
   | Card | 1600 × 900 | none |
   | SEO | 1600 × 900 | title; logo + rule top; `thegraph.com` + rule bottom |
   | Header | 3750 × 1250 | none |

   Card and Header are the same art at different crops. Only SEO carries type — it is the OG
   image, so the title must be legible at small sizes.

5. **Gate G2 (brand/legal).** Set Notion `Content Status = ⚠️ Legal to Review` and stop.
   Surface all three for BK's check: logo lockup and clear-space, no recoloring or distortion,
   trademark, and any claim rendered *inside* the image. Do not publish before approval.

6. **Land the files.** Download all three, rename to convention, save into
   `design/blog-headers/`:

   ```
   thegraph-<slug>-card-1600x900.png
   thegraph-<slug>-seo1600-1600x900.png
   thegraph-<slug>-header3750-3750x1250.png
   ```

   Copy references into `drafts/<slug>/assets/` if a campaign folder exists.

7. **Load into blog staging.** Card → blog index card; SEO → the post's OG/social preview tag;
   Header → the wide hero at the top of the post.

8. **Update Notion.** `Design Status = 🎨 In Progress` → `✅ Completed`; set `Design Deadline`
   if one was given.

## Output
- `design/blog-headers/thegraph-<slug>-card-1600x900.png`
- `design/blog-headers/thegraph-<slug>-seo1600-1600x900.png`
- `design/blog-headers/thegraph-<slug>-header3750-3750x1250.png`
- Optional copies in `drafts/<slug>/assets/`; the three loaded into blog staging.

## Model selection
Base image: **ChatGPT** (swappable with Google Gemini, MidJourney, or Claude Design — ChatGPT
currently produces the best images from this reference set). Variants and composition:
**Claude Design** under The Graph's account. This ranking is empirical; when it changes, update
the table in `references/prompts.md`, not this process.

## Guardrails
- Attach `design/blog-training/` before prompting — every time, fresh chat.
- Never ask an image model to render the title or logo; composition happens in step 2 only.
- Approved logo lockups only; correct clear-space; no recoloring or distortion.
- Never publish before G2. A human picks the base image and a human clears the gate.
- Terminology in any in-image text follows repo `STYLE.md` and `GLOSSARY.md` — always
  "The Graph", never "Graph" alone.

## Next
→ `/marketing:gtm-schedule` once copy and design have both cleared their gates.
