# Blog header prompts

Copy-paste prompts for the two generative steps of the blog-header workflow. `{curly braces}`
mark fields to fill in. Keep these verbatim and edit *here* — the SKILL points at this file so
the agent-run and human-run versions never drift.

---

## Prompt 1 — Base image generation (ChatGPT)

**Tool:** ChatGPT. Swappable with Google Gemini, MidJourney, or Claude Design — but ChatGPT
currently produces the best images from this reference set.

**Before prompting — set the context.** In ChatGPT, use *add files* and reference the
`design/blog-training/` folder. This is the step that keeps output inside The Graph's visual
language; skipping it produces generic tech-gradient art. Attach the folder every time, in a
fresh chat, before the prompt below.

**Prompt:**

```
Using these images as context, help me create a new blog header image. My inspiration for the design is {lisbon themed waves}, but I still want the image to contain aspects of space and ethereal darkness like The Graph's brand typically conveys.
```

**Fill in:**

| Field | What goes here | Examples |
|---|---|---|
| `{inspiration}` | The visual hook for this specific post — a place, a motif, a physical metaphor for the topic | `lisbon themed waves`, `deep ocean currents`, `a horizon at dusk`, `interlocking lattice structures` |

**Notes**

- Generate 2–4 candidates, not one. The cost of a reprompt at this stage is one message; the cost of discovering a weak base image after composition is three files.
- Do not ask for text, titles, or logos here. Type composited by an image model is unreliable and off-brand — that is step 2's job.
- Keep "space and ethereal darkness" in the prompt even when the inspiration is bright. It is the connective tissue across every header in `design/blog-headers/`.
- A human picks the keeper. Do not self-select.

---

## Prompt 2 — Variants, text & logos (Claude Design)

**Tool:** Claude Design, under **The Graph's account** (so the brand system is available).

**Setup:** Start from the base image chosen in step 1. Give the title first, then ask for the
three variants.

**Prompt:**

```
The title should be: {"Building with The Graph at ETHGlobal Lisbon 2026"}

Using this image, create three different variants of this image:

- Card: Size of 1600 x 900 with no words or logos
- SEO: Size of 1600 x 900 with title. Be sure to include the logo and line on top as well as thegraph.com and line on the bottom
- Header: Size of 3750 x 1250 with no words or logos
```

**Fill in:**

| Field | What goes here |
|---|---|
| `{title}` | The exact blog post title, in quotes. Use the final approved headline — not a working title. |

**Notes**

- Card and Header are the same art at different crops (feed square-ish vs. wide hero
  letterbox); only SEO carries type.
- SEO is the OG image — it is what appears in link unfurls, so the title must be legible at small sizes. Short titles win.
- Logo lockup: approved lockups only, correct clear-space, no recoloring or distortion.
- If the title runs long and crowds the safe area, shorten the *title* rather than shrinking
  the type below legibility.

---

## Naming & filing

Rename the three downloads before they land in `design/blog-headers/`:

```
thegraph-<slug>-card-1600x900.png
thegraph-<slug>-seo1600-1600x900.png
thegraph-<slug>-header3750-3750x1250.png
```

`<slug>` is lowercase-hyphenated and matches the campaign slug used in `drafts/<slug>/` and
`utm_campaign`. Example for the ETHGlobal Lisbon post (`<slug>` = `lisbon2026`):

```
thegraph-lisbon2026-card-1600x900.png
thegraph-lisbon2026-seo1600-1600x900.png
thegraph-lisbon2026-header3750-3750x1250.png
```

---

## Model selection

| Job | Default | Swappable with |
|---|---|---|
| Base image (prompt 1) | ChatGPT | Google Gemini, MidJourney, Claude Design |
| Variants + composition (prompt 2) | Claude Design (The Graph's account) | — |

This ranking is empirical and will change. When it does, update this table — the prompts and
the workflow are tool-agnostic and should not need edits.
