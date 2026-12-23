---
name: gtm-utmlinks
description: >
  Phase 4 of The Graph GTM workflow. Generate consistent UTM-tagged links for every channel
  in a launch and produce an attribution table so the Phase 5 tracking dashboard can tell
  which channels drove activation. Use when the user says "/gtm-utmlinks", "tag the links",
  "make UTM links", "add tracking to these links", "attribution table", or when social copy
  has {{utm}} placeholders to fill. Uses the campaign slug as utm_campaign; feeds
  gtm-distribute and the tracking dashboard.
---

# /gtm-utmlinks — Tagged Links & Attribution

Every outbound link gets tagged so results tie back to a channel. Without this, Phase 5 can
report reach but not attribution — and for dev tooling, attribution to activation is the
whole point. Taxonomy lives in `references/channels.md`.

## When to use
- Social/distribution copy exists with links (or `{{utm}}` placeholders) to tag.

## When NOT to use
- No destination URLs decided yet (finish blog/CTA first).

## Inputs
- **Required:** the base destination URL(s) (blog, docs, quickstart, starter repo); the
  campaign slug; the channel list from `PLAN.md`.
- **Optional:** per-asset content ids, a short-link domain, existing `{{utm}}` placeholders
  in `socials.md`/`distribution.md`.

## Process
1. **Load** `references/channels.md` for the taxonomy:
   - `utm_source` = platform (`twitter`, `linkedin`, `discord`, `reddit`, `farcaster`,
     `newsletter`, `partner`, `hn`)
   - `utm_medium` = `social` | `community` | `email` | `referral` | `paid`
   - `utm_campaign` = the campaign slug (e.g. `horizon-data-services`)
   - `utm_content` = variant/asset id (`x-thread-1`, `li-post`, `discord-devs`, …)
2. **Enumerate every link** across `socials.md` and `distribution.md` (one per channel ×
   asset × destination).
3. **Build tagged URLs** — lowercase, stable source/medium; encode properly; keep the base
   URL canonical. Optionally create short links (note the mapping).
4. **Fill placeholders.** Replace `{{utm:...}}` tokens in `socials.md` / `distribution.md`
   with the finished links.
5. **Write the attribution table** `drafts/<slug>/utm-links.md` (+ a `.csv` the dashboard
   can ingest): channel, asset, destination, full tagged URL, short link.
6. **Handoff:** the CSV feeds the Phase 5 tracking dashboard; `/gtm-distribute` uses the
   finished links.

## Output — `drafts/<slug>/utm-links.md` (+ `utm-links.csv`)
```markdown
# UTM Links — <slug>
| Channel | Asset | Destination | Tagged URL | Short |
|---|---|---|---|---|
| twitter | x-thread-1 | /blog/<slug> | https://thegraph.com/blog/<slug>?utm_source=twitter&utm_medium=social&utm_campaign=<slug>&utm_content=x-thread-1 | … |
| linkedin | li-post | /blog/<slug> | …utm_source=linkedin&utm_medium=social&utm_campaign=<slug>&utm_content=li-post | … |
| discord | discord-devs | /docs/quickstart | …utm_source=discord&utm_medium=community&utm_campaign=<slug>&utm_content=discord-devs | … |
```
CSV columns: `channel,asset,destination,utm_source,utm_medium,utm_campaign,utm_content,tagged_url,short_url`

## Guardrails
- One consistent scheme; lowercase source/medium; slug == folder name == utm_campaign.
- Never mangle the base URL or drop existing query params.
- Keep the CSV canonical for reporting; one row per unique link.

## Next
→ `/gtm-distribute` uses these; Phase 5 dashboard + `/gtm-retro` read the CSV.
