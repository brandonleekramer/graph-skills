# marketing

A code-driven, skill-orchestrated GTM engine for **The Graph's developer & protocol
tooling**. Ten `/slash` skills carry a launch from positioning all the way through to a
retro that seeds the next launch. The full design, rationale, and Mermaid diagrams live in
[`graph-marketing-workflow.md`](graph-marketing-workflow.md); this README is the operating
manual.

> **The retro feeds the next brief.** Phase 5 feeds Phase 0 (positioning), so every launch
> makes the next one sharper. A linear pipeline treats each launch as a one-off; here each
> launch compounds into the next.

## The loop at a glance

```
Phase 0  Positioning & Research   /gtm-brief ─────────────────────┐  (G0 message sign-off)
Phase 1  Campaign Plan & Blog     /gtm-campaign → /gtm-blog        │  (G1 plan+blog)
Phase 2  Social & Design          /gtm-socials → blog-header ↗     │  (G2 brand/legal)
Phase 3  DevRel & Docs            /gtm-devrel  +  /gtm-docs        │  (GDOC docs edits)
Phase 4  Schedule & Distribute    /gtm-schedule → /gtm-distribute → /gtm-utmlinks  (G3 schedule)
Phase 5  Track, Attribute, Learn  /gtm-retro ──────────────────────┘
                                        └──► next /gtm-brief
```

## Skills inventory

| Skill | Phase | Input → Output |
|---|---|---|
| [`/gtm-brief`](skills/gtm-brief/SKILL.md) | 0 | idea/code → `brief.md` (message, ICP, keywords/AEO, positioning) |
| [`/gtm-campaign`](skills/gtm-campaign/SKILL.md) | 1 | brief → `PLAN.md` (strategy, personas, channels, SEO/AEO, metrics+UTM) |
| [`/gtm-blog`](skills/gtm-blog/SKILL.md) | 1 | brief + PLAN.md + code → blog draft |
| [`/gtm-socials`](skills/gtm-socials/SKILL.md) | 2 | blog → channel-native social copy |
| [`/design:blog-header`](../design/skills/blog-header/SKILL.md) ↗ | 2 | blog → card, SEO, header images |
| [`/gtm-devrel`](skills/gtm-devrel/SKILL.md) | 3 | code+blog → tutorial, video scripts, starter repo, demo |
| [`/gtm-docs`](skills/gtm-docs/SKILL.md) | 3 | code+blog → new docs page; `docs-plan.md` edits on a git branch |
| [`/gtm-schedule`](skills/gtm-schedule/SKILL.md) | 4 | assets → Notion Content Tracker entries |
| [`/gtm-distribute`](skills/gtm-distribute/SKILL.md) | 4 | assets → community/partner/amplification plan + execution |
| [`/gtm-utmlinks`](skills/gtm-utmlinks/SKILL.md) | 4 | channel plan → tagged links + attribution table |
| [`/gtm-retro`](skills/gtm-retro/SKILL.md) | 5 | metrics → learnings + next-launch inputs |

> ↗ **Design moved out.** The old `/gtm-designs` skill now lives in its own plugin,
> [`design`](../design/), split into per-asset skills starting with
> `/blog-header`. Design is human-in-the-loop and multi-tool (a model generates the art, a
> design tool composes the type and logo lockups), which does not compress into one skill. Its
> place in the loop is unchanged: Phase 2, owning gate **G2**. Install it alongside this one:
> `/plugin install design@graph-gtm-kit`.

## Outside the launch loop

These run standalone. They do not need a brief or a campaign plan.

| Skill | Input → Output |
|---|---|
| [`/subgraph-story`](skills/subgraph-story/SKILL.md) | a subgraph and/or Token API data → 3-5 candidate stories, then a verified blog post + charts + CSVs in `content/<slug>/` (stop: G1) |
| [`/comarketing-chain`](skills/comarketing-chain/SKILL.md) | chain integration → co-marketing announcement package |
| [`/comarketing-chain-update`](skills/comarketing-chain-update/SKILL.md) | integration change → refreshed announcement |
| [`/newsletter-quarterly`](skills/newsletter-quarterly/SKILL.md) | quarter's activity → ecosystem newsletter |
| [`/newsletter-monthly`](skills/newsletter-monthly/SKILL.md) | last month's GOH, blog, Notion tracker and repo-tracker → {Month Year} in Review blog, newsletter and channel copy |
| [`/goh`](skills/goh/SKILL.md) | the week's updates → GOH deck + Discord announcement (before the call); one GOH image for YouTube, X, Reddit, and Telegram, YouTube copy, forum summary, Discord/X/Telegram/Reddit posts, and a Notion Content Calendar entry (after), all in `drafts/graph-office-hours/<YYYY-MM-DD>/` |
| [`/weekly-socials`](skills/weekly-socials/SKILL.md) | `strategy/` + the X analytics export → next week's slot-by-slot X calendar in `content/socials/` |
| [`/ecosystem-impacts`](skills/ecosystem-impacts/SKILL.md) | Networks registry + DefiLlama + client repos + news → twice-weekly upstream digest, open-items ledger, and the GOH Adjacent ecosystems slide in `crons/ecosystem-impacts/` |
| [`/gtm-roadmap-update`](skills/gtm-roadmap-update/SKILL.md) | A component's Notion parent and child GTM pages + `drafts/<component>/` → a synced umbrella roadmap, phase playbooks, product-colored headings, and Content Tracker links |

`/weekly-socials` is the between-launches motion: it fills the weeks when there is no
release to announce. It recomputes optimal posting slots from the analytics export on
every run (post IDs are snowflakes, so exact post times are recoverable even though the
export carries no timestamps), then drafts against pillars.md and content-types.md and
validates every post mechanically before handing it over. Hand the finished calendar to
`/gtm-schedule`. Use `/gtm-socials` instead when the week does have a launch in it.

`/subgraph-story` is data-first rather than launch-first: it starts from a deployment
instead of a release, surfaces candidate angles for a human to choose between, and runs a
mandatory adversarial fact-check before handing anything back. Use it when the story is in
the data. Use `/gtm-blog` when the story is in the code.

## Systems of record (two canonical stores)

- **Notion Content Tracker**: all scheduling + campaign tracking. One row per piece.
  Schema, status→gate mapping, and how to write to it: [`references/content-tracker.md`](references/content-tracker.md).
  Database: <https://app.notion.com/p/thegraphfoundation/<XCAL_ANALYTICS_DB_ID>> (in the `thegraphfoundation` workspace). The old `bk`-workspace database is deprecated ([OLD]).
- **Local `graph-gtm-kit` repo**: brand assets (`design/`) and docs. Style + asset paths:
  [`references/brand-style.md`](references/brand-style.md).

## Review gates: BK owns every gate

| Gate | Question | After |
|---|---|---|
| G0 | Message approved? | `/gtm-brief` |
| G1 | Plan + blog approved? | `/gtm-campaign` + `/gtm-blog` |
| G2 | Brand / legal check | `/design:blog-header` ↗ |
| GDOC | Docs edits approved? | `/gtm-docs` |
| G3 | Schedule approved? | `/gtm-schedule` |

Each gate maps to a Notion `Content Status` (`⚠️ BK to Review` / `⚠️ Legal to Review`).
Skills stop and surface the artifact; they never advance themselves or publish without an
approval on record, including in unattended runs. See [`references/review-gates.md`](references/review-gates.md).

## Conventions

- **Campaign folder:** each launch gets `drafts/<slug>/` in the repo. `<slug>` is
  lowercase-hyphenated (e.g. `horizon-data-services`) and is reused as `utm_campaign`.
- **Artifacts:** `brief.md → PLAN.md → blog.md → socials.md → design/… → devrel/ → docs/ →
  schedule.md → distribution.md → utm-links.(md|csv) → retro.md`.
- **Channels v1:** X (`The Graph X`, `Graph Devs X`), LinkedIn, Discord, Reddit + Blog/
  Newsletter/Forum + partner + team amplification. Farcaster/others deferred.
- **Governance:** all skills obey repo-root `CLAUDE.md`, `STYLE.md`, `GLOSSARY.md`,
  `strategy/roadmap.md`. Never fabricate stats; verify chain support via `networks-registry/`.

## Shared references

| File | Purpose |
|---|---|
| [`references/content-tracker.md`](references/content-tracker.md) | Notion schema, status→gate map, how to write rows |
| [`references/brand-style.md`](references/brand-style.md) | Brand asset paths + non-negotiable style/emoji rules |
| [`references/review-gates.md`](references/review-gates.md) | The gates, how skills honor them, unattended rules |
| [`references/channels.md`](references/channels.md) | v1 channels, UTM taxonomy, activation funnel |

## Install (Claude Code / Cowork plugin)

This directory is a plugin (`.claude-plugin/plugin.json`, `name: marketing`). It
is listed in the repo-root marketplace catalog `.claude-plugin/marketplace.json`
(marketplace name: `graph-gtm-kit`), so colleagues install it in two commands:

```
/plugin marketplace add graphprotocol/graph-gtm-kit
/plugin install marketing@graph-gtm-kit
```

Once installed, the 10 skills are available **namespaced** by the plugin name:
`/marketing:gtm-brief`, `/marketing:gtm-blog`, … (run `/help` to list
them). To try it locally while iterating, point Claude Code at the folder instead of
installing: `claude --plugin-dir ./skills/plugins/marketing`. Run the skills
in phase order; each SKILL.md lists its inputs, outputs, and the gate it stops at.

## Typical run

```
/gtm-brief    <feature or repo>      → brief.md            (stop: G0)
/gtm-campaign                        → PLAN.md
/gtm-blog                            → blog.md             (stop: G1)
/gtm-socials ; blog-header ↗         → socials.md, headers  (stop: G2)
/gtm-devrel   ;  /gtm-docs           → devrel/, docs/      (stop: GDOC)
/gtm-schedule                    → Notion calendar     (stop: G3)
/gtm-distribute ; /gtm-utmlinks     → distribution + tagged links
/gtm-retro                           → retro.md → next /gtm-brief
```

## Status

v0.1.0, production-ready first pass, refined over time. Open items (primary activation
metric, changelog-as-content, A/B hooks, skill versioning, localization) are tracked in
[`graph-marketing-workflow.md`](graph-marketing-workflow.md) §6.
