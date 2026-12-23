---
name: bd-calendar-past
description: >
  Pull past external ("outside team") meetings from Google Calendar and log them
  into The Graph BD Tracker (Notion) — each with date, time, Organizations, and
  Attendees — then check Gmail for any call notes or summaries and append them to
  the meeting's Notion page. Looks back over whatever window the user specifies
  (e.g. "last two weeks", "since June 1", "yesterday"); defaults to the start of
  last week. Use this skill when the user asks to "log last week's calls",
  "backfill past meetings", "add the past week to the BD tracker", "sync recent
  BD calls", "catch up the tracker", or runs /bd-calendar-past.
version: 0.2.0
---

# BD — Log Past Calls

Grab every **external / outside-team** meeting from the user's Google Calendar over a
**past time window**, add each to **The Graph BD Tracker** calendar in Notion with full
metadata, and enrich each entry with any call notes found in Gmail.

The BD Tracker only tracks calls with **outside teams**. Internal-only meetings
(all `@thegraph.foundation`), personal blocks, and admin/ops calls are **not** logged
(see "Which meetings count" below). If the user explicitly asks for *all* meetings,
widen the filter and say so.

## Live Notion IDs (The Graph BD Tracker)

- Database page: `<BD_TRACKER_DB_ID>`
- Tracker data source: `collection://<BD_TRACKER_DATA_SOURCE_ID>`
- Calendar view: `https://app.notion.com/<YOUR_WORKSPACE>/<BD_TRACKER_DB_ID>?v=<BD_TRACKER_CALENDAR_VIEW_ID>`
- Organizations Table: `collection://<ORGANIZATIONS_COLLECTION_ID>` (title property: **`Company name`**)
- People Table: `collection://<PEOPLE_COLLECTION_ID>` (title: **`Person`**, plus **`Email`** and an **`Organization`** relation)

Tracker properties: **`Name`** (title), **`Date`** (date — set `date:Date:start` +
`date:Date:is_datetime` = 1 so the **time** shows), **`Organizations`** (relation →
Organizations Table), **`Attendees`** (relation → People Table), `GTMs & Events`
(relation), `Send to Slack` (multi-select).

> If any ID stops resolving, the tracker was likely rebuilt — fetch the database by
> URL and read the current data-source / collection IDs from the result before continuing.

## ⚠️ Avoid the Notion SQL limit

This workspace has repeatedly hit the **"Query Data Source" SQL usage limit**. Do **not**
lean on `mcp__Notion__notion-query-data-sources` in `sql` mode for matching. Instead:

- **Match organizations and people with `mcp__Notion__notion-search`** (semantic search),
  passing `data_source_url` = the Organizations or People collection. This endpoint is
  **not** subject to the SQL quota.
- **Read existing tracker entries** (for dedupe) with `notion-query-data-sources` in
  **`view` mode** against the calendar view (paginate with `next_cursor`), or with
  `notion-search`. Reserve `sql` mode for a single small query only if unavoidable.

## Scope the window

Look back over **whatever window the user specifies** — honor an explicit request like
"last two weeks", "the past month", "since June 1", or "just yesterday". Compute dates
with the shell (`date`), user timezone **America/New_York** (calendar times are stored
UTC; convert).

**Default (no window given): the start of last week through yesterday.** Concretely, from
00:00 on the Monday of the previous calendar week through 23:59 yesterday. If run mid-week
as a catch-up, that captures last week plus any of the current week already elapsed. Always
**state the exact window covered at the top of the output**. If attended and the request is
ambiguous, confirm the window before writing; if unattended (scheduled), assume the default
and state it.

## Which meetings count (outside-team filter)

Pull events with `mcp__Google_Calendar__list_events` for the window (`orderBy: startTime`).
A month-plus of events can exceed the token limit and auto-save to a file — parse those
with a quick `jq`/Python slice, or delegate to a subagent that returns clean JSON
(`summary`, `start`, `end`, `attendees[]`). Then keep an event only if **all** hold:

- It has attendees, and **at least one** attendee's email domain is **not**
  `thegraph.foundation` and **not** `thegraphfoundation.slack.com` (treat
  `teammate.personal@example.com` as internal — it is Ørjan).
- It is not a personal/hold/admin block. Drop titles that are holidays, "Personal/Family time",
  booth shifts, "Foundation Sync", "Council Agenda", governance/council syncs, internal
  webinars ("How I Use AI"), event-staffing/logistics, and `Canceled:` / `Hold:` prefixes.
- Treat `edgeandnode.com` as **near-internal**: include an E&N meeting only when it also
  has a genuine outside partner domain (e.g. `fmr.com`, an ENS/partner domain) **or** the
  user's convention has logged that series before (e.g. CIP Strategy Call, Fidelity).

When unsure whether a series is "outside team," lean toward including it and flag it in the
output rather than silently dropping it.

## Process

1. **Scope the window** and pull calendar events for it.
2. **Filter** to outside-team meetings per the rules above. De-duplicate recurring instances.
3. **Dedupe against the tracker.** Read existing tracker entries whose `Date` falls in the
   window (view mode or `notion-search`) and skip any meeting already logged (same org +
   same date/time, or same title + date). Report anything skipped.
4. **Resolve Organizations.** For each meeting, derive the org from the external attendee
   domain and find its page with `notion-search` against the Organizations collection.
   If none exists, **create** it (`notion-create-pages`, `{"Company name": "…"}`) and use
   the new URL. Meetings with no clear external org (e.g. an internal process call that
   still has an outside contact) may be left without an Organizations link.
5. **Resolve Attendees.** Match each attendee email to a People page via `notion-search`
   (People collection); confirm by name/email. For attendees with no page, **create** one
   (`{"Person": "Full Name", "Email": "…", "Organization": ["<org url>"]}`) and link it.
   Do not duplicate people who already exist — search first. Ørjan's `@thegraph.foundation`
   and personal Gmail are the **same** person; link once.
6. **Create the tracker entries** (`notion-create-pages`, parent = tracker data source).
   Per entry set `Name` (keep the calendar title, lightly cleaned), `date:Date:start`
   (ISO 8601 with the `-04:00`/`-05:00` offset), `date:Date:is_datetime` = 1,
   `Organizations` (array of page URLs), and `Attendees` (array of page URLs).
7. **Find & attach call notes from Gmail.** For each meeting, search Gmail
   (`mcp__Gmail__search_threads`, then `get_thread`) for notes/recaps/follow-ups around the
   meeting date — query by attendee emails, org name, and terms like `notes`, `recap`,
   `summary`, `follow up`, `follow-up`, plus `after:`/`before:` bounding the meeting date
   ±3 days. If a relevant thread exists, extract the substantive notes (agenda, decisions,
   action items, next steps) and append them to the Notion page with
   `mcp__Notion__notion-update-page` (`command: insert_content`) as:

   ```
   ## Notes / Summary
   <concise summary — key discussion points, decisions, action items, next steps>

   _Source: <email subject> (<date>)_
   ```

   Never invent notes. If no email is found, leave the page body empty and list the meeting
   under "No notes found" in the output.
8. **Verify.** Re-fetch 2–3 created pages and confirm the date/time, Organizations,
   Attendees, and any notes saved correctly.

## Output

Report concisely:

- Count of meetings logged and the **exact window covered**.
- A short list grouped by day: **Org / Meeting — time** (✓ notes added / — no notes).
- Anything **skipped as a duplicate**, and any **borderline "outside team?"** calls you
  included so the user can eyeball them.
- New Organization or People pages you created.

Cite the BD Tracker calendar view under a `Sources:` line.

## Notes

- Times: Notion stores UTC; the calendar renders America/New_York. Always write the
  `date:Date:start` with the correct EDT/EST offset so the displayed time is right.
- Re-running is safe **only** because of the dedupe step — always run step 3.
- This session's related skills: `bd-calendar-future` (the forward-looking sibling
  that logs and preps upcoming meetings), `bd-calendar-prep` (runs this skill then
  the future one back-to-back), `bd-call-notes` (log a single call from a transcript),
  `bd-summary` (write + publish the BD report). This skill is the
  "capture the past" front end that feeds them.
- Creating Notion pages is not rate-limited the way SQL querying is; batch `create-pages`
  (up to ~100 per call) and fire independent `update-page` calls in parallel batches (~10).
