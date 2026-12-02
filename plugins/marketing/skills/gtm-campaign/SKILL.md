---
name: gtm-campaign
description: >
  Phase 1 of The Graph GTM workflow — runs BEFORE the blog. Turn an approved brief into a
  full campaign plan (PLAN.md): strategy + goals, personas, the explicit channel plan,
  SEO + AEO steps, and success metrics + UTM plan. Use when the user says "/gtm-campaign",
  "build the campaign plan", "PLAN.md", "how do we launch this", "what channels and
  metrics", or after the brief is approved (gate G0). The plan sets the strategy, personas,
  channels, and keywords the blog is then written against, and it orchestrates Phases 2–5:
  it names what social, design, DevRel, and docs assets get built, where they go, and how
  success is measured. Hands off to /gtm-blog; the plan is reviewed with the blog at G1.
---

# /gtm-campaign — Campaign Plan

The campaign plan is the operating doc for the launch, and it comes first: plan the whole
campaign, then write the blog against it. It turns the approved brief (message, ICP,
keywords, positioning, funnel goal) into a concrete list of assets, channels, dates, and
metrics that the rest of the workflow — starting with the blog — executes against.

## When to use
- The brief is approved (gate G0 passed), or the user explicitly wants the plan.

## When NOT to use
- No approved brief yet → run `/gtm-brief` first.

## Inputs
- **Required:** `drafts/<slug>/brief.md`.
- **Optional:** launch date, priority channels, partner/co-marketing intent, budget.

## Process
1. **Load** the brief and `references/channels.md` (v1 channels, UTM taxonomy, funnel) and
   `references/review-gates.md`.
2. **Set the goal + primary metric.** State the one activation metric this launch is judged
   on (not vanity). Map every planned asset to a funnel stage.
3. **Channel plan.** Choose from v1 channels (X/`The Graph X`, `Graph Devs X`, LinkedIn,
   Discord, Reddit) + Blog/Newsletter/Forum + partner + team amplification. For each: the
   angle, the asset needed, and the owner. Defer Farcaster/others explicitly.
4. **SEO + AEO steps.** Concrete actions: target keywords per asset (including the blog),
   internal links, docs updates to request (hand to `/gtm-docs`), and the AEO questions to
   answer where.
5. **UTM plan.** Define the campaign slug (matches the folder), and the source/medium/
   content scheme per channel (defer full link generation to `/gtm-utmlinks`).
6. **Timeline.** Sequence assets: the blog is written next (`/gtm-blog`); DevRel/docs assets
   are built BEFORE distribution (for dev tooling, conversion happens in docs + first
   integration, not on social).
7. **Write** `drafts/<slug>/PLAN.md`.
8. **Update Notion:** ensure a Content Tracker row exists per planned piece with intended
   `Post Channels` and `Post Date` placeholders; `Content Status = 🚧 In Progress`.
9. **Handoff to `/gtm-blog`.** The plan drives the blog first, then Phase 2
   (`/gtm-socials`, `/gtm-designs`), Phase 3 (`/gtm-devrel`, `/gtm-docs`), Phase 4
   (`/gtm-schedule`, `/gtm-distribute`, `/gtm-utmlinks`), Phase 5 (`/gtm-retro`). The plan
   is reviewed together with the blog at gate G1; note any later gate (G2 brand/legal).

## Output — `drafts/<slug>/PLAN.md`
```markdown
# Campaign Plan — <Product/Feature>  (slug: <slug>)

## Strategy & goals
- Objective: <one line>
- Primary activation metric: <metric>  ⭐
- Funnel focus: <stage(s)>

## Personas
<from brief; who + job-to-be-done + where they are>

## Channel plan
| Channel | Angle | Asset | Owner | Funnel stage |
|---|---|---|---|---|
| The Graph X | … | X thread | BK | Awareness |
| LinkedIn | … | post | BK | Awareness |
| Discord | … | dev post | BK | Interest |
| Reddit | … | value post | BK | Awareness |
| Blog | … | launch post | BK | Interest |
| Partner/co-mkt | … | … | BK | … |

## SEO + AEO steps
- Keywords per asset (incl. the blog); internal links; docs to update (→ /gtm-docs); AEO Q&A placement.

## Success metrics + UTM plan
- Vanity (context): reach, impressions, stars.
- Activation (judged): <metric>.
- UTM scheme: campaign=<slug>; source/medium/content per channel (→ /gtm-utmlinks).

## Timeline
| Date | Asset | Channel | Status |
|---|---|---|---|

## Gates
- G1 plan + blog approval; G2 brand/legal on designs + any claims; G3 schedule approval before distribution.
```

## Guardrails
- Metrics must include a real activation metric, not just reach.
- Only v1 channels in the active plan; park the rest under "later".
- Follow `references/review-gates.md`.

## Next
→ `/gtm-blog` — written against this plan (brief + PLAN.md + code). The plan and blog are
reviewed together at gate G1, then Phase 2 (`/gtm-socials`, `/gtm-designs`).
