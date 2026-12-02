---
name: gtm-brief
description: >
  Phase 0 of The Graph GTM workflow. Turn a raw product/feature idea or codebase into a
  one-page positioning brief (brief.md) before any content is written: ONE core message,
  the ICP/persona and their job-to-be-done, SEO + AEO keyword targets (search terms AND
  the questions LLMs get asked), the competitive/positioning angle, and the funnel goal.
  Use when the user says "/gtm-brief", "start a GTM brief", "write a positioning brief",
  "who is this for and what's the message", "kick off a launch", or hands over a new
  feature/repo to market. This is the FIRST skill in the workflow and feeds gtm-blog and
  gtm-campaign. Ends at gate G0 (BK message sign-off).
---

# /gtm-brief — Positioning & Research

Before a single word of content is written, decide what you're actually claiming and who
it's for. For developer/protocol tooling this is where SEO/AEO is won or lost: the
keywords and questions you target here determine whether developers — and the LLMs they
now ask — ever find the content.

## When to use
- Starting a new launch for a product or feature (Subgraphs, Substreams, Token API, Amp, Tycho, Horizon, etc.).
- The user hands over a repo, PR, changelog, or a rough idea and wants it marketed.

## When NOT to use
- The brief already exists for this launch (go to `/gtm-blog`).
- Pure copy edits or a one-off social post with no launch behind it.

## Inputs
- **Required:** a product/feature idea, OR a link/path to the code (repo, PR, changelog).
- **Optional:** target audience hints, competitor names, a deadline, the funnel goal.

## Process
1. **Read the source.** If given code, read the repo/PR/changelog to understand what it
   actually does. Verify every capability against the repo — never infer features. Pull
   canonical product descriptions from `llms.txt` / `products/<product>.md`.
2. **Comply with governance.** Load `references/brand-style.md`; obey `CLAUDE.md`,
   `STYLE.md`, `GLOSSARY.md`. Never fabricate stats; verify chain support against
   `networks-registry/`.
3. **Choose a campaign slug** (lowercase-hyphenated, e.g. `horizon-data-services`) and
   create the campaign folder `drafts/<slug>/`.
4. **Draft the brief** with these sections (see template). Push for ONE core message — if
   you can't say it in a sentence, the positioning isn't done.
5. **Keyword + AEO research.** List target search terms AND the natural-language questions
   a developer would ask an LLM ("how do I index <chain> events without a custom backend?").
   Note which existing docs/pages should rank. Use web search to sanity-check demand and
   competitor coverage; cite sources.
6. **Write** `drafts/<slug>/brief.md`.
7. **Log to Notion** (optional but preferred): create a Content Tracker row via the Notion
   MCP (`Name`, `Content DRI` = BK, `Product`, `Content Doc` = link to the brief),
   `Content Status = 💡Idea/Planning`. See `references/content-tracker.md`.
8. **Gate G0.** Set `Content Status = ⚠️ BK to Review` and stop. Summarize the core
   message and the single decision needed. Do not advance to `/gtm-blog` until BK approves.

## Output — `drafts/<slug>/brief.md`
```markdown
# GTM Brief — <Product/Feature>
- **Campaign slug:** <slug>
- **Date / DRI:** <date> / BK

## Core message (ONE sentence)
<the single claim>

## ICP / persona
- Who: <role, e.g. "protocol devs shipping their first subgraph">
- Job-to-be-done: <what they're trying to accomplish>
- Where they are: <channels/communities>

## SEO + AEO targets
- Search terms: <keyword, keyword, …>
- Questions LLMs get asked: <question; question; …>
- Pages that should rank / be created: <urls or docs paths>

## Competitive / positioning angle
- Alternatives: <what devs use today>
- Why this vs. alternatives: <the wedge>

## Funnel goal
- Primary stage: <awareness | interest | trial | activation>
- Primary metric this launch is judged on: <metric>  (see references/channels.md)

## Notes / open questions
```

## Guardrails
- One message, not three. Ruthless.
- Every product claim traceable to the repo/docs. No invented metrics or chain counts.
- Follow `references/review-gates.md`: stop at G0 for BK; never skip in unattended runs.

## Next
On approval → `/gtm-blog` (uses this brief) → `/gtm-campaign`.
