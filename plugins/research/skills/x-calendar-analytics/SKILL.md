---
name: x-calendar-analytics
description: >
  Pull the latest X (Twitter) post analytics from the repo's data/x-analytics
  folder and write them into the Analytics column of The Graph Content Tracker
  calendar in Notion, matching each post to its calendar entry by date and content
  and refreshing metrics on posts that already have values. Use this skill when the
  user asks to "update X analytics", "add analytics to the calendar", "sync X post
  metrics", "put my X stats on the content calendar", "refresh post analytics", or
  any request to get impressions / likes / replies / reposts onto the content calendar.
version: 0.1.0
---

# X Analytics → Content Calendar

Reads the latest X analytics export from the local repo and stamps each past post's
metrics into the **Analytics** column of **The Graph Content Tracker** calendar, in the
format:

```
📊 5.8K ❤️ 57 💬 8 🔄 8
```

Order is always **Impressions · Likes · Replies · Reposts** (`📊 impressions ❤️ likes 💬 replies 🔄 reposts`).

## Always ask first (two questions, before doing anything)

Every run starts by confirming scope with the user. Use the `AskUserQuestion` tool (or
plain questions if it is unavailable) and do **not** proceed until both are answered:

1. **Is the data fresh?** — "Have you just re-exported / updated the CSV in
   `data/x-analytics`?" If the user says it is stale, stop and ask them to drop in the
   latest export first (the export drives everything downstream).
2. **What timeframe?** — "How far back should I update — last 2 weeks, last 4 weeks, or a
   custom range?" Convert their answer to a start date relative to today and only touch
   calendar entries with a `Post Date` on or after that start date.

If the session is unattended (scheduled/headless) and cannot ask, assume the data is fresh
and default the timeframe to **the last 2 weeks**, and state that assumption at the top of
the output.

## Inputs

- **Analytics export (local, on the user's machine):** the newest `.csv` inside the repo's
  analytics folder. The user maintains this at
  `graph-gtm-kit/data/x-analytics/`. Older exports used a space (`data/x analytics/`), so
  match the folder loosely (`data/x*analytics`) and pick the **most recently modified**
  `.csv` in it — never assume a fixed filename.
  - Read it via the device bridge: `mcp__remote-devices__device_list_dir` to find the
    latest file, then `device_stage_files` to pull it into the workspace for parsing.
  - Relevant columns (X account export schema): `Date`, `Post text`, `Post Link`,
    `Impressions`, `Likes`, `Replies`, `Reposts`. (Others — Engagements, Bookmarks, Shares,
    Profile visits, etc. — are ignored.) The export is for the **@graphprotocol / The Graph X**
    account.

- **Notion — The Graph Content Tracker (live IDs):**
  - Database page: `<XCAL_ANALYTICS_DB_ID>`
  - Data source: `collection://<XCAL_ANALYTICS_DATA_SOURCE_ID>`
  - Calendar view: `https://app.notion.com/<YOUR_WORKSPACE>/<XCAL_ANALYTICS_DB_ID>?v=<XCAL_ANALYTICS_VIEW_ID>`
  - Target property: **`Analytics`** (a plain text field)
  - Date property: **`Post Date`** (`date:Post Date:start`, stored in UTC; calendar shows America/New_York)
  - Channel property: **`Post Channels`** (posts from this export live under `The Graph X`, and occasionally `Market Across` or `X article`)

  > If these IDs ever stop resolving, the tracker may have been rebuilt — re-fetch the
  > database by the URL the user gives and read the current data-source/view IDs from the
  > fetch result before continuing.

## Process

1. **Confirm scope** — ask the two questions above; compute the timeframe start date.

2. **Load the latest export** — find and stage the newest CSV, parse it, and keep the
   fields: date, post text, link, impressions, likes, replies, reposts. Filter to rows
   whose date is within the timeframe.

3. **Pull calendar entries in range** — query the Content Tracker for entries with
   `Post Date >= start date`.
   - **Prefer `mcp__Notion__notion-query-data-sources` in `view` mode** against the calendar
     view and paginate with `next_cursor`. The calendar view is **not** sorted
     chronologically, so page through all results and filter by `date:Post Date:start`
     client-side rather than stopping early.
   - **Avoid SQL mode** unless needed: this workspace has hit the "Query Data Source" SQL
     usage limit before. View mode does not count against it.
   - Pages can be large and may be auto-saved to a file instead of returned inline — parse
     those with a quick Python slice. For anything more than ~1 page, **delegate the
     pagination to a subagent** (Agent tool) that returns only the in-range rows as clean
     JSON (`name`, `url`/page id, `post_date`, `post_channels`, current `analytics`) to keep
     the main context small.

4. **Match posts to entries** — for each in-range calendar entry that is an X post
   (`Post Channels` includes `The Graph X` / `Market Across` / `X article`), find the CSV
   row that matches by **date + content**:
   - **Date:** compare by calendar date. Allow ±1 day of slack — evening America/New_York
     posts roll into the next UTC day, and the CSV date has no time component.
   - **Content:** match the tweet text against the entry `Name` and, when needed, the entry's
     page body (post drafts are often pasted there — fetch the page to disambiguate).
   - **Threads:** a calendar entry that represents a thread maps to the **lead (head) tweet**;
     use the head tweet's metrics, not a sub-reply's.
   - **Near-duplicates:** if two CSV rows have nearly identical text (a repost / re-publish),
     use the one with **higher impressions**.
   - Leave unmatched entries alone and report them (see Output). Do **not** force a match.

5. **Format each value** — `📊 {impressions} ❤️ {likes} 💬 {replies} 🔄 {reposts}`.
   - Impressions: thousands with one decimal + `K` (e.g. `5753 → 5.8K`, `10012 → 10.0K`,
     `32055 → 32.1K`). For a post under 1,000 impressions, show the raw integer instead of `K`.
   - Likes / replies / reposts: raw integers.
   - Use exactly these emoji: `📊` `❤️` `💬` `🔄`.

6. **Write / refresh** — update each matched entry with
   `mcp__Notion__notion-update-page` (`command: update_properties`, `{"Analytics": "…"}`).
   - **Always overwrite**, even if the entry already has an Analytics value — metrics grow
     over time and the point of a re-run is to refresh older posts to their latest numbers.
   - Only skip a write if the freshly computed string is identical to what's already there.
   - These are independent page updates — fire them in **parallel batches** (~10 at a time).
   - Never touch `Product` (read-only rollup) or any other property.

7. **Verify** — re-fetch 2–3 updated pages and confirm the `Analytics` value saved and the
   page body/text actually matches the tweet you matched it to.

## Output

Report back concisely:
- How many entries were updated, and the timeframe covered.
- Any **low-confidence matches** (e.g. a metric placed on an `Idea/Planning` slot) so the
  user can eyeball them.
- Any in-range calendar entries with **no matching CSV row** (left blank), and any CSV posts
  with no calendar home — usually posts from a different handle or missing from the export.

Cite the calendar view URL under a `Sources:` line.

## Notes

- The CSV is the source of truth for numbers — **never invent or estimate metrics.** If a
  post isn't in the export, it doesn't get a value.
- Data lives on the user's computer; use the `mcp__remote-devices__*` device tools to read
  it. Notion updates go through the Notion MCP.
- Re-running is safe and idempotent: same export + same timeframe → same values.
