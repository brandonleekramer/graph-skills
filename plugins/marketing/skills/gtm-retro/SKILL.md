---
name: gtm-retro
description: >
  Phase 5 of The Graph GTM workflow — the loop-closer. After a launch ships, pull the
  metrics (GitHub, X/Farcaster, page views, and especially activation + UTM attribution),
  separate activation from vanity, and write a retro: what worked, what didn't, and the
  next bets — which feed straight back into Phase 0 (/gtm-brief) so every launch sharpens
  the next. Use when the user says "/gtm-retro", "run the launch retro", "how did the
  launch do", "what worked", "post-mortem", "wrap up the campaign", or a week or two after
  distribution. Turns a linear pipeline into a compounding loop.
---

# /gtm-retro — Track, Attribute & Learn

The single most important structural idea in this workflow: it's a cycle, not a line. This
skill measures the launch against its ONE activation metric, attributes results to channels
via UTMs, and produces learnings that seed the next brief. Measure activation, not vanity.

## When to use
- ~1–2 weeks after a launch's distribution, or when the user wants the retro.

## When NOT to use
- Mid-launch (nothing to measure yet) → finish distribution first.

## Inputs
- **Required:** `drafts/<slug>/PLAN.md` (goal + primary metric), `utm-links.csv`,
  `distribution.md`, and the shipped Notion rows.
- **Optional:** access to the tracking dashboard, GitHub repo, analytics, X/LinkedIn stats.

## Process
1. **Load** `PLAN.md` (the primary activation metric this launch was judged on) and
   `references/channels.md` (funnel + attribution). Load `references/content-tracker.md`.
2. **Gather metrics** (verify — never fabricate; CLAUDE.md):
   - **Vanity (context):** X/Farcaster reach + engagement, LinkedIn, impressions.
   - **Interest/Trial:** page views by source (UTM), docs visits, repo stars, clones,
     quickstart starts.
   - **Activation ⭐ (judged):** signups / first successful integration / time-to-first-
     success — whatever `PLAN.md` named as primary.
   - **Attribution:** join dashboard/analytics to `utm-links.csv` by source/medium/content.
3. **Separate signal from vanity.** A viral post with zero integrations is a failure; a
   quiet post that produced shipped subgraphs is a win. Rank channels by activation, not reach.
4. **Write the retro** `drafts/<slug>/retro.md` (see template): results vs. goal, what
   worked, what didn't, per-channel attribution, and 3–5 concrete next bets.
5. **Update Notion:** mark rows `🚢 Shipped`/`🗄️ Archived`; add the live URLs + headline
   result. Optionally post the summary (a bd-style weekly report pattern) if requested.
6. **Close the loop.** The "next bets" become inputs to the next `/gtm-brief`: sharpen the
   message, double down on the channels that activated, cut what didn't. If the primary
   activation metric is still unsettled (see workflow §6), recommend locking it.

## Output — `drafts/<slug>/retro.md`
```markdown
# Retro — <Product/Feature> (slug: <slug>)
## Goal vs. result
- Primary activation metric: <metric> — target <x> / actual <y>

## Metrics
| Layer | Metric | Result | Source |
|---|---|---|---|
| Vanity | reach/engagement | … | X/LI |
| Interest | page views, docs, stars | … | analytics (UTM) |
| Trial | clones, quickstart starts | … | GitHub |
| Activation ⭐ | first integrations | … | dashboard |

## Attribution (by channel)
| Channel | Reach | Activation | Verdict |
|---|---|---|---|
| twitter | … | … | keep/cut/scale |

## What worked / What didn't
## Next bets (→ feed /gtm-brief)
1. …
```

## Guardrails
- Every number verified from a real source; mark gaps `[VERIFY]`. No fabricated metrics.
- Judge on activation, not vanity. Be honest about misses — the loop only compounds if
  learnings are real.
- Follow `references/review-gates.md` for any external posting of the summary.

## Next
Feeds Phase 0: the next `/gtm-brief` starts from these learnings.
