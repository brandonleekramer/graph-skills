---
name: bd-summary
description: >
  Generate a BD activity summary from the Notion BD Tracker and publish it in one
  pass: summarize the calls in the period, then write the summary back to the
  tracker as a Summary page that triggers a Slack notification to the team. Works
  over any period — defaults to the current week, but can also summarize a month
  or a quarter (or an explicit date range). Use this skill when the user asks to
  "do the BD summary", "write the weekly report", "summarize this week/month/
  quarter", "give me the monthly BD summary", "post the quarterly summary", or
  runs /bd-summary (optionally with "week", "month", "quarter", or a range).
version: 0.3.0
---

# BD — Activity Summary (write + publish)

Produce a BD activity summary from the Notion **BD Tracker** and publish it in a single
run. This skill both drafts the report and posts it — no separate review-and-send step.

It works over **any period**. The default is the **current week**; the user can instead ask
for a **month**, a **quarter**, or an explicit date range. The period only changes the
window, the grouping granularity, and the page title/date — the write-then-publish flow is
the same throughout.

> Supersedes the split `bd-write-weekly` (draft) and `bd-send-weekly` (publish) skills, and
> the weekly-only `bd-weekly`. Those did a manual review before sending and covered a week
> only; this skill trusts the summary, does both, and spans week/month/quarter. If the user
> wants to review before publishing, they can ask to "just draft it" and skip the publish step.

## Live Notion IDs (The Graph BD Tracker)

- Database page: `<BD_TRACKER_DB_ID>`
- Tracker data source: `collection://<BD_TRACKER_DATA_SOURCE_ID>`
- Calendar view: `https://app.notion.com/<YOUR_WORKSPACE>/<BD_TRACKER_DB_ID>?v=<BD_TRACKER_CALENDAR_VIEW_ID>`

> If an ID stops resolving, fetch the database by URL and read the current data-source /
> collection IDs from the result before continuing.

## Choose the period

Read the period from the user's request; **default to the current week** when none is given.
Compute dates with the shell (`date`), timezone **America/New_York**, and always state the
exact window covered at the top of the output.

| Period | Default window | Group entries by | Page title |
|---|---|---|---|
| **Week** (default) | Mon–Fri of the current week (or the past week if run after it) | day of week (Mon–Fri) | `Weekly Summary` |
| **Month** | 1st through last day of the target month | ISO week (e.g. "Week of Aug 4") | `Monthly Summary` |
| **Quarter** | first through last day of the target quarter (Q1 Jan–Mar … Q4 Oct–Dec) | month | `Quarterly Summary` |
| **Custom range** | exactly what the user specifies | day if ≤2 weeks, else week | `BD Summary` |

If the user says "last month" / "this quarter" / "Q2" etc., resolve to the concrete dates
and confirm at the top. Longer periods hold more entries — read in pages and don't truncate.

## Process

### 1. Write the summary

1. Read all BD Tracker entries whose `Date` falls in the period's window (use `view` mode
   against the calendar view or `notion-search` — avoid `sql` mode; this workspace hits the
   Query Data Source SQL limit). Paginate with `next_cursor` for month/quarter windows.
   Exclude prior Summary pages themselves from the counts.
2. For each call, write a **1–3 sentence summary** capturing the key discussion points,
   decisions, and next steps. If an entry lacks detail, note that and include whatever is
   available. Never invent content.
3. Assemble the body, grouped by the **granularity for the period** (see the table — day for
   a week, ISO week for a month, month for a quarter). Omit empty groups. Format each entry:

   ```
   - **[Call Title](notion-page-url)** — 1–3 sentence summary.
   ```

   For month/quarter summaries, open with a short **roll-up paragraph** (total calls, notable
   orgs/themes, standout outcomes) before the grouped list.

### 2. Publish to the tracker

4. Create a new page in the BD Tracker (`notion-create-pages`, parent = tracker data source):
   - **Title:** the period's title from the table (prefix the 📄 emoji), with the period's
     date (e.g. `📄 Weekly Summary — Aug 4–8`, `📄 Monthly Summary — August 2026`,
     `📄 Quarterly Summary — Q3 2026`).
   - **Date:** pin to the **last Friday of the period at 8:00 PM (20:00) ET** —
     `date:Date:start` = that Friday's ISO 8601 datetime with the correct EDT/EST offset
     (e.g. `2026-08-07T20:00:00-04:00`), and `date:Date:is_datetime` = 1 so the **time**
     shows. For a week that's the week's Friday; for a month/quarter, the last Friday in the
     window. This keeps every summary pinned to a Friday 8pm slot on the calendar.
   - **Body:** the summary from step 1–3.
   - **Properties:**
     - `Attendees` relation → **BK: Brandon Kramer**
     - `Organizations` relation → **The Graph Foundation**
     - `GTMs & Events` relation → **[O] Weekly BD Reports**
     - `Send to Slack` multi-select → the option matching the period if one exists
       (**Weekly / Monthly / Quarterly Summary**); if only **Weekly Summary** exists, use
       that and note it in the output.
5. The `Send to Slack` value triggers the automated Slack notification — no further action is
   needed once the page saves.
6. **Verify.** Re-fetch the created page and confirm the Friday-8pm date/time, the four
   relation/multi-select properties, and that the body saved. If any relation or Slack option
   doesn't resolve, ask the user rather than guessing.

## Output

- The **period and exact window** covered, and a link to the new Summary page.
- The summary you posted (so the user sees what went out).
- Confirmation that `Send to Slack` was set (Slack notification triggered), noting which
  option was used if it fell back to Weekly.

Cite the BD Tracker under a `Sources:` line.

## Notes

- **Default is the current week** — running `/bd-summary` with no period behaves like the old
  weekly report.
- **Date convention:** every summary is dated the **last Friday of its period at 8:00 PM ET**
  — always write the correct EDT/EST offset so it displays right.
- Related skills: `bd-calendar-past` / `bd-calendar-future` / `bd-calendar-prep` (keep the
  tracker current before reporting), `bd-call-notes` (log a single call).
