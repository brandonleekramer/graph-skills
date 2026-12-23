---
name: gtm-blog
description: >
  Phase 1 of The Graph GTM workflow — runs AFTER the campaign plan. Turn the approved brief
  and campaign plan (PLAN.md) plus the actual code into a publish-ready blog draft that
  tells the story of the product/feature — written to the plan's core message, personas,
  channels, and SEO/AEO keywords, not just "what the code does." Use when the user says
  "/gtm-blog", "draft the blog", "write the launch post", "turn this feature into a blog",
  or after /gtm-campaign has produced PLAN.md. Requires the code in local context. Feeds
  gtm-socials, gtm-designs, and gtm-devrel. Ends at gate G1 (plan + blog: technical
  accuracy + narrative review).
---

# /gtm-blog — Blog Draft

The blog is the narrative spine of the launch, written against the campaign plan that came
before it. Everything downstream (social, design, DevRel) is derived from it. Write to the
plan's message, personas, channels, and keywords — backed by the real code.

## When to use
- The brief is approved (G0) AND `/gtm-campaign` has produced `drafts/<slug>/PLAN.md`.
- The user wants the launch blog/announcement drafted.

## When NOT to use
- No campaign plan yet → run `/gtm-campaign` first (and `/gtm-brief` before that).
- Formal reference documentation → that's `/gtm-docs`, not the blog.

## Inputs
- **Required:** `drafts/<slug>/brief.md`, `drafts/<slug>/PLAN.md`, and the code in local
  context (repo/PR/changelog).
- **Optional:** target length, tone, must-include examples, prior related posts.

## Process
1. **Download code into local context.** Clone/read the repo or PR so every technical
   claim is grounded. If the code isn't available, ask for it — do not guess behavior.
2. **Load the brief + PLAN.md** and `references/brand-style.md`. Write to the plan's core
   message, personas, channel angles, and keyword/AEO targets (the blog serves the plan).
3. **Outline first** (hook → problem → what it is → how it works, including a real code example
   → what it unlocks → CTA to quickstart/docs). Get the arc right before prose.
4. **Draft** in The Graph's voice (STYLE.md): "The Graph" always, correct product names,
   roles capitalized, no fabricated stats, chain support verified via `networks-registry/`.
5. **Weave in SEO/AEO:** use the plan's target search terms naturally in the title, first
   paragraph, and headers; answer the AEO questions explicitly so LLMs can extract them.
   Add a clear H1 and descriptive H2s.
6. **Include a working, minimal code example** pulled from or validated against the repo.
7. **Write** `drafts/<slug>/blog.md` with front-matter (title, slug, description/meta,
   target keywords, canonical CTA link).
8. **Update Notion:** set the row's `Content Doc`, add `Blog` to `Post Channels`,
   `Content Status = 🚧 In Progress`.
9. **Gate G1.** Set `Content Status = ⚠️ BK to Review` and stop for the combined plan + blog
   review (technical accuracy + narrative). Summarize the draft and flag any claims needing
   verification.

## Output — `drafts/<slug>/blog.md`
```markdown
---
title: <SEO title with primary keyword>
slug: <slug>
description: <150–160 char meta description>
keywords: [<primary>, <secondary>, …]
cta: <quickstart/docs URL>
---

# <H1 — the promise>
<hook: the developer's problem in one or two lines>

## The problem
## What <feature> is
## How it works
```<lang>
<minimal, real, runnable example>
```
## What it unlocks
## Get started
<CTA → quickstart / docs / starter repo>
```

## Guardrails
- Every capability traceable to the code. Mark anything unverified as `[VERIFY]`.
- Serve the plan: lead with the developer's job-to-be-done and the plan's core message.
- No price/financial framing; follow social/emoji caveats even in pull-quotes.
- Honor `references/review-gates.md`: stop at G1; never publish unattended.

## Next
On G1 approval → `/gtm-socials` + `/gtm-designs` (Phase 2), then `/gtm-devrel` + `/gtm-docs`.
