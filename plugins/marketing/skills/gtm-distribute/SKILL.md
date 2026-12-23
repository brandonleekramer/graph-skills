---
name: gtm-distribute
description: >
  Phase 4 of The Graph GTM workflow. After the calendar is approved, push each piece out to
  where developers actually are — the channels not on the calendar: dev communities
  (Discord/Reddit/HN), newsletter, partner + ecosystem co-marketing, syndication, and team
  + founder amplification. Produces a distribution plan and executes the parts that have
  connectors, using UTM-tagged links. Use when the user says "/gtm-distribute",
  "distribute the launch", "push this to the communities", "co-marketing plan", "amplify
  the launch", or after gtm-schedule passes gate G3.
---

# /gtm-distribute — Distribution

Distribution is its own step between the calendar and the dashboard because the places
developers hang out aren't on the calendar. Scheduling books the owned channels; this skill
gets the content into earned/community/partner surfaces and coordinates amplification.

## When to use
- The schedule is approved (gate G3) and it's time to push content out.

## When NOT to use
- Nothing is scheduled/approved yet → run `/gtm-schedule` first.
- Just tagging links → `/gtm-utmlinks` (though this skill uses them).

## Inputs
- **Required:** approved `drafts/<slug>/schedule.md` + `socials.md`; the tagged links from
  `/gtm-utmlinks` (or run it first).
- **Optional:** partner list, newsletter slot, syndication targets, founder handles.

## Process
1. **Load** `references/channels.md` (v1 channels + guidance) and `references/review-gates.md`.
2. **Build the distribution plan** — for each surface: the asset, the exact placement, the
   owner, the tagged link, and timing relative to the owned-channel posts:
   - **Dev communities:** Discord (right channel), Reddit (subreddit rules + affiliation
     disclosure), HN (only if genuinely novel).
   - **Newsletter / Email:** slot + blurb.
   - **Partner + ecosystem co-marketing:** who amplifies, what they need (assets, copy,
     link), and the ask.
   - **Team + founder amplification:** ready-to-post copy for internal amplifiers.
   - **Syndication:** cross-post/canonical targets.
3. **Ensure UTM tags.** Every link must carry a UTM (from `/gtm-utmlinks`) so Phase 5 can
   attribute. Replace any `{{utm}}` placeholders.
4. **Execute where connectors exist** — and only within approved scope:
   - Owned social posting per the calendar (respect scheduled times).
   - Community posts where a connector/tool is available.
   - For anything without a connector, produce a copy-paste-ready packet with the exact
     text, link, and destination.
5. **Log outcomes:** update Notion rows to `🚢 Shipped` as each goes live (with the live URL
   in `Content Doc`/notes); keep `drafts/<slug>/distribution.md` updated.
6. **Handoff to Phase 5:** the tagged links + shipped URLs feed the tracking dashboard and
   `/gtm-retro`.

## Output — `drafts/<slug>/distribution.md`
```markdown
# Distribution — <slug>
| Surface | Asset | Placement | Owner | Tagged link | Timing | Status |
|---|---|---|---|---|---|---|
| Discord #dev | X thread recap | pinned in #dev-announcements | BK | …utm… | launch+0h | Shipped |
| Reddit r/ethdev | value post | text post, affiliation disclosed | BK | …utm… | launch+2h | Queued |
| Partner: <name> | co-post | their X + our RT | BK | …utm… | launch day | Ask sent |
| Newsletter | blurb | next issue | BK | …utm… | launch week | Queued |
```

## Guardrails
- **Nothing goes live without gate G3 approval on record.** In unattended runs, prepare the
  full packet and stop — do not post to live channels or send partner asks autonomously.
- Follow each community's rules; always disclose affiliation on Reddit/HN.
- Only v1 channels active; every link UTM-tagged; no web2-legitimizing framing.

## Next
→ `/gtm-utmlinks` (if not already) and Phase 5 `/gtm-retro`.
