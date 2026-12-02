# design

Design production workflows for **The Graph's** Marketing team. Split out of
`marketing` (where it lived as the single `/gtm-designs` skill) because design has
its own shape: it is **human-in-the-loop and multi-tool**: a generative model makes the art,
a design tool composes the type and logo lockups, and a human judges every step. That does not
compress into one skill, so it gets its own plugin.

The full workflow map and Mermaid diagrams live in
[`graph-design-workflow.md`](graph-design-workflow.md); this README is the operating manual.

> **Two models, two jobs.** One model is good at *making an image* (ChatGPT today). A
> different one is good at *composing an image*: exact canvas sizes, type, logo lockups,
> clear-space (Claude Design today). Asking either to do both produces worse output than
> handing off between them.

## The flow at a glance

```
Step 1  Base image      ChatGPT + design/blog-training/  →  base art (inspiration + brand feel)
                                                            ↓  (BK picks the keeper)
Step 2  Variants        Claude Design (The Graph account) →  card / SEO / header
                                                            ↓  (G2 brand check)
Step 3  Land + publish  design/blog-headers/              →  blog staging
```

## Skills inventory

| Skill | Input → Output |
|---|---|
| [`/blog-header-art`](skills/blog-header-art/SKILL.md) | blog topic + product → a filled, on-system base-image prompt (symmetry, palette, motifs) + reference picks → base-image candidates for a human to pick, handed to `/blog-header` |
| [`/blog-header`](skills/blog-header/SKILL.md) | chosen base image + blog title → three on-brand variants in `design/blog-headers/`, loaded into blog staging |
| [`/graph-socials`](skills/graph-socials/SKILL.md) | post title + background photo → on-brand PNGs at every size (card, wide header, header-with-text, X article), composited by a self-contained HTML template |

`/blog-header-art` is the creative front end: it art-directs the base image so it is symmetric,
on-palette, and cohesive with the rest of the set, using the design system in
[`skills/blog-header-art/references/design-system.md`](skills/blog-header-art/references/design-system.md).
It hands the chosen base image to `/blog-header`, which composes the type and logo and exports the
three variants.

Planned (not yet scaffolded): `/event-graphic`, `/deck-template`.

## The three blog-header variants

Every blog post ships three files off one base image. All three are the same artwork;
they differ in canvas and in whether type/logos are composited on.

| Variant | Canvas | Type & logos | Used for |
|---|---|---|---|
| **Card** | 1600 × 900 | None | In-feed / index card on the blog |
| **SEO** | 1600 × 900 | Title, logo + rule top, `thegraph.com` + rule bottom | OG / social preview image (the one that shows in link unfurls) |
| **Header** | 3750 × 1250 | None | Wide hero banner at the top of the post |

Naming convention, matching what is already in `design/blog-headers/`:

```
thegraph-<slug>-card-1600x900.png
thegraph-<slug>-seo1600-1600x900.png
thegraph-<slug>-header3750-3750x1250.png
```

`<slug>` is lowercase-hyphenated and matches the campaign slug used in `drafts/<slug>/` and
`utm_campaign` (e.g. `lisbon2026`, `horizon-data-services`).

## Prompts

Both prompts (the base-image prompt and the variant/composition prompt) are kept verbatim in
[`skills/blog-header/references/prompts.md`](skills/blog-header/references/prompts.md) so they
can be copy-pasted into whichever tool is in use. `{curly braces}` mark the fields to fill in.
Edit prompts there rather than in the SKILL, so the skill and the human-run version never drift.

## Model selection

| Job | Default | Swappable with | Why |
|---|---|---|---|
| Base image generation | **ChatGPT** | Google Gemini, MidJourney, Claude Design | Currently produces the best images from the `blog-training` reference set |
| Variants + composition | **Claude Design** (The Graph's account) | n/a | Holds exact canvas sizes and reproduces logo/type lockups reliably |

This ranking is empirical and will change. When it does, update this table and the
Model Selection note in the SKILL, not the workflow itself, which is tool-agnostic.

## Systems of record

- **Local `graph-gtm-kit` repo**: `design/blog-training/` (brand context set fed to the model),
  `design/blog-headers/` (finished headers), `design/logos/`, `design/colors/`,
  `design/typography/`, `design/gds/` (Graph Design System). Asset paths and non-negotiable
  brand rules: [`../marketing/references/brand-style.md`](../marketing/references/brand-style.md).
- **Notion Content Tracker**: `Design Status` and `Design Deadline` per post.
  Schema: [`../marketing/references/content-tracker.md`](../marketing/references/content-tracker.md).

## Review gates

Design owns gate **G2 (brand / legal)** in the GTM loop, unchanged by this split. BK checks
logo usage, clear-space, trademark, and any claim rendered *inside* the image before anything
is distributed. See [`../marketing/references/review-gates.md`](../marketing/references/review-gates.md).

There is also a soft human checkpoint **before** G2: after step 1, a human picks which
generated base image is worth carrying forward. Skills stop and ask; they do not self-select.

## Install (Claude Code / Cowork plugin)

This directory is a plugin (`.claude-plugin/plugin.json`, `name: design`), listed in
the repo-root marketplace catalog `.claude-plugin/marketplace.json` (marketplace name:
`graph-gtm-kit`):

```
/plugin marketplace add graphprotocol/graph-gtm-kit
/plugin install design@graph-gtm-kit
```

Skills are then namespaced by plugin: `/design:blog-header`. To iterate locally
without installing: `claude --plugin-dir ./skills/plugins/design`.

## Status

v0.1.0, first pass. `/blog-header` is documented end-to-end; the generation and composition
steps are still run by a human in ChatGPT and Claude Design, with the skill carrying the
context, specs, prompts, naming, and filing.
