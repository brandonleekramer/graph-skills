---
name: gtm-schedule
description: >
  Phase 4 of The Graph GTM workflow. Log every approved piece of a launch into the Notion
  Content Tracker — the single record of every campaign — with post dates, channels, DRI,
  and status, so the calendar is the source of truth before anything ships. Use when the
  user says "/gtm-schedule", "schedule the posts", "add these to the content calendar",
  "put this on the Notion calendar", "book the launch dates", or after social + design
  assets pass their gates. Ends at gate G3 (schedule approved) before /gtm-distribute.
---

# /gtm-schedule — Notion Content Calendar

`/gtm-schedule` logs everything into the **Notion Content Tracker** first. The calendar
is the single record of every campaign; distribution (`/gtm-distribute`) and tracking
(Phase 5) both read from it. See `references/content-tracker.md` for the full schema.

## When to use
- Social copy + designs are approved and need dates + calendar entries.

## When NOT to use
- Copy/designs not yet approved (finish Phase 2 gates first).
- Pushing content OUT to channels → that's `/gtm-distribute`.

## Inputs
- **Required:** `drafts/<slug>/socials.md`, `PLAN.md`, and the approved designs.
- **Optional:** exact post dates/times, DRI overrides, which channels go first.

## Process
1. **Load** `references/content-tracker.md` and `references/channels.md`. The tracker lives
   in the `thegraphfoundation` workspace (database `<CONTENT_CALENDAR_DB_ID>`);
   fetch it once to read its `collection://` data source URL, then use that. The old
   `bk`-workspace database is deprecated ([OLD]) and must not be written to.
2. **Build the schedule** from `PLAN.md`: one entry per post/asset with a `Post Date`
   (America/New_York), the target `Post Channels`, and `Content DRI` (default BK). Sequence
   so DevRel/docs assets land before or with the social push.
3. **Create/update rows** via the Notion MCP (`mcp__Notion__notion-create-pages` for new,
   `mcp__Notion__notion-update-page` for existing) with exactly these properties:
   - `Name` = `<Product> — <hook>`
   - `Content DRI` = BK (person)
   - `Post Date` = ISO date/time
   - `Post Channels` = subset of the allowed multi_select (use exact option names)
   - `Content Doc` = link to `drafts/<slug>/` doc; `Claude Chat` = this session link
   - `Design Status` = `✅ Completed` (or as-is); `Display` = `TRUE`
   - Do NOT set `Product` (read-only rollup).
4. **Set status to the gate.** `Content Status = ⚠️ BK to Review` for the schedule as a
   whole (not `✅ Ready to Post` yet).
5. **Write** a local mirror `drafts/<slug>/schedule.md` (table of date × channel × asset ×
   Notion row URL) so the plan and calendar stay in sync.
6. **Gate G3.** Surface the proposed calendar (dates, channels, cadence) for BK approval.
   On approval, flip rows to `✅ Ready to Post` / `📅 Scheduled`. Do not distribute before
   approval.

## Output
- Notion Content Tracker rows (one per post) in `⚠️ BK to Review` → `📅 Scheduled`.
- `drafts/<slug>/schedule.md` mirror with row URLs.

```markdown
# Schedule — <slug>
| Post Date | Channels | Asset | DRI | Status | Notion |
|---|---|---|---|---|---|
| 2026-07-24 14:00 ET | The Graph X, LinkedIn | X thread + LI post | BK | 📅 Scheduled | <url> |
```

## Guardrails
- Only v1 channels active (X, LinkedIn, Discord, Reddit + Blog/Newsletter); Farcaster/others parked.
- Exact `Post Channels` option names; never write `Product`.
- Times in America/New_York; avoid weekends/holidays unless intended.
- Honor `references/review-gates.md`: G3 before `/gtm-distribute`; never auto-publish unattended.

## Next
On G3 approval → `/gtm-distribute` + `/gtm-utmlinks`.
