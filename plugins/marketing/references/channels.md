# Reference — Channels, UTM Taxonomy & Activation Funnel

## v1 channels in scope
**Now:** X/Twitter (`The Graph X`, `Graph Devs X`), LinkedIn, Discord, Reddit.
**Later (deferred):** Farcaster, Telegram, and others.
Plus non-social distribution: Blog, Newsletter/Email, Forum, partner/ecosystem
co-marketing, and team + founder amplification.

These map to the Notion `Post Channels` multi_select. Use the exact option names from
`references/content-tracker.md` when writing rows.

## Channel-native guidance (developer audience)
- **X / Farcaster:** thread format, technical hook first, code/diagram in post 1–2, link last.
- **LinkedIn:** single narrative post, business/adoption angle, lighter jargon.
- **Discord:** conversational, link to docs/quickstart, invite questions; post in the right channel.
- **Reddit:** value-first, no marketing tone, follow subreddit rules (e.g. r/ethdev, r/thegraph); disclose affiliation.
- **HN:** only when genuinely novel/technical; plain title, no hype.

## UTM taxonomy
Every outbound link gets tagged so the tracking dashboard can attribute activation.

`utm_source` = channel platform: `twitter`, `linkedin`, `discord`, `reddit`, `farcaster`, `newsletter`, `partner`, `hn`
`utm_medium` = `social`, `community`, `email`, `referral`, `paid`
`utm_campaign` = campaign slug (same slug as the `drafts/<slug>/` folder), e.g. `horizon-data-services`
`utm_content` = variant/asset id, e.g. `x-thread-1`, `li-post`, `discord-devs`, `blog-header-cta`

Example:
`https://thegraph.com/…?utm_source=twitter&utm_medium=social&utm_campaign=horizon-data-services&utm_content=x-thread-1`

Keep source/medium lowercase and stable so reporting stays clean. One row per tagged link
in the campaign's `utm-links.md` / `utm-links.csv`.

## Developer activation funnel (map every asset to a stage)
For dev tooling, a viral post with zero integrations is a failure; a quiet post that
produces 20 shipped subgraphs is a win. Map each asset to the stage it serves.

| Stage | Assets | Primary metric |
|---|---|---|
| Awareness | social threads, HN/Reddit, blog SEO/AEO | reach, impressions, referral traffic |
| Interest | blog deep-dive, demo video, docs landing | time on page, docs visits, repo stars |
| Trial | quickstart, starter repo, playground | repo clones, quickstart starts |
| Activation ⭐ | tutorial, office hours, support | **first successful integration** |
| Retention / Advocacy | changelog, community, showcases | repeat usage, community posts |

**Primary activation metric is still open** (candidates: signups, first successful
integration, time-to-first-success) — lock it in before the first live run and record it
in each campaign's `PLAN.md`.
