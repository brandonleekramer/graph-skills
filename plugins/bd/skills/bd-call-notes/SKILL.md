---
name: bd-call-notes
description: >
  Log a single BD call to The Graph BD Tracker (Notion) from notes, a transcript,
  or a file — create the tracker entry with title, date, Organizations, and
  Attendees, then write a structured summary (key points, decisions, action items)
  into the page body. Also checks Gmail for related emails around the call and
  folds any extra context in. Use this skill when the user asks to "log this call",
  "add call notes to the BD tracker", "log my meeting notes", "save this transcript
  to Notion", "create a BD entry from these notes", or runs /bd-call-notes with
  notes or a file path.
version: 0.2.0
---

# BD — Log Call Notes

Turn one call's notes or transcript into a single, well-formed entry in **The Graph
BD Tracker** (Notion): the tracker row with the right relations, plus a structured
write-up in the page body — enriched with any related email context found in Gmail. This
is the manual, one-call counterpart to `bd-calendar-past` (which backfills a past window
from the calendar) — use this when you have the notes in hand and just want them logged.

## Input to expect

The user provides the meeting content one of two ways:

- **A file path** (e.g. a transcript or notes file) — read it and use its contents.
- **Pasted text** after the command — use that directly.

If neither is present, ask the user to paste the notes or give a file path before
proceeding. Never invent meeting content.

## Live Notion IDs (The Graph BD Tracker)

- Database page: `<BD_TRACKER_DB_ID>`
- Tracker data source: `collection://<BD_TRACKER_DATA_SOURCE_ID>`
- Calendar view: `https://app.notion.com/<YOUR_WORKSPACE>/<BD_TRACKER_DB_ID>?v=<BD_TRACKER_CALENDAR_VIEW_ID>`
- Organizations Table: `collection://<ORGANIZATIONS_COLLECTION_ID>` (title property: **`Company name`**)
- People Table: `collection://<PEOPLE_COLLECTION_ID>` (title: **`Person`**, plus **`Email`** and an **`Organization`** relation)

Tracker properties: **`Name`** (title), **`Date`** (date — set `date:Date:start`; add
`date:Date:is_datetime` = 1 only if a specific **time** is known), **`Organizations`**
(relation → Organizations Table), **`Attendees`** (relation → People Table),
`GTMs & Events` (relation), `Send to Slack` (multi-select).

> If any ID stops resolving, the tracker was likely rebuilt — fetch the database by URL
> and read the current data-source / collection IDs from the result before continuing.

## ⚠️ Avoid the Notion SQL limit

This workspace has repeatedly hit the **"Query Data Source" SQL usage limit**. Do **not**
use `mcp__Notion__notion-query-data-sources` in `sql` mode for matching. Instead:

- **Match organizations and people with `mcp__Notion__notion-search`** (semantic search),
  passing `data_source_url` = the Organizations or People collection. This endpoint is
  **not** subject to the SQL quota.
- Only if you must check for an existing duplicate meeting entry, read the tracker in
  **`view` mode** against the calendar view (not `sql`).

## Workflow

### 1. Parse the meeting content

From the notes or transcript, extract:

- **Meeting title** — use a stated title, or infer a clear one (e.g. `Org Name — topic`).
- **Date** — the meeting date if stated; **default to today** if not. Note the time only
  if the content makes it unambiguous.
- **Attendees** — names (and emails, if present).
- **Organization(s)** — the outside team(s) involved.
- **Key discussion points**, **decisions**, and **action items with owners** (and due
  dates if mentioned).

### 2. Resolve Organizations

For each organization, find its page with `notion-search` against the **Organizations**
collection (match on `Company name`). If none exists, **create** it with
`notion-create-pages` (`{"Company name": "…"}`) and use the new page URL. If the
organization is genuinely ambiguous (e.g. a common name with multiple candidates), **ask
the user which to select rather than guessing.**

### 3. Resolve Attendees

Match each attendee to a **People** page via `notion-search` (People collection), by name
and/or email. For attendees with no page, **create** one
(`{"Person": "Full Name", "Email": "…", "Organization": ["<org url>"]}`) and link it. Do
not duplicate people who already exist — search first. When a name is ambiguous, ask the
user rather than guessing.

### 4. Create the tracker entry

Create a page in the BD Tracker data source (`notion-create-pages`) with:

- **`Name`** = the meeting title.
- **`Date`** = `date:Date:start` in ISO 8601 (with the `-04:00`/`-05:00` America/New_York
  offset if a time is set; otherwise a plain date). Default to today when unstated.
- **`Organizations`** = array of resolved org page URLs.
- **`Attendees`** = array of resolved people page URLs.

### 5. Check Gmail for related context

Before writing the notes, look for related email around the call and fold in any extra
context the notes don't already capture. Search Gmail (`mcp__Gmail__search_threads`, then
`get_thread`) using the **attendee emails**, the **organization name**, and terms like
`notes`, `recap`, `summary`, `follow up`, `follow-up`, `agenda`, `intro`, bounded to the
call date ±3 days with `after:`/`before:`. Read any relevant thread and extract substantive
context: agenda items, decisions, action items, next steps, and any commitments made over
email that surround the call.

Use this only to **enrich** the write-up — merge it into the sections below and attribute it.
Never invent content, and don't add unrelated email chatter. If nothing relevant is found,
proceed with the notes as-is and say so in the output.

### 6. Write the structured notes into the page body

Append the write-up with `mcp__Notion__notion-update-page` (`command: insert_content`),
organized as:

```
## Summary
<2–3 sentence summary>

## Key Discussion Points
- …

## Decisions
- …

## Action Items
- <owner> — <action> (<due date if mentioned>)

## Additional Context (from email)
- <extra context found in Gmail — omit this section entirely if none>

_Source: <file name or "pasted notes"> (<call date>)_
_Email context: <email subject(s) + date, or "none found">_
```

Only include sections that have content. Never fabricate decisions or action items that
aren't in the source or the related email.

### 7. Confirm

Re-fetch the created page to confirm the date, Organizations, and Attendees saved
correctly, then tell the user what was created and give the **link to the new Notion
page**. Note any new Organization or People pages you created, and flag anything you had
to ask about or leave unlinked.

## Output

Report concisely: the meeting logged (title + date), the Organizations and Attendees
linked, any new org/people pages created, and the link to the Notion entry. Cite the BD
Tracker under a `Sources:` line.

## Notes and edge cases

- **Ask, don't guess** when an attendee or organization name doesn't clearly match an
  existing relation — surface the candidates and let the user choose.
- **Times:** Notion stores UTC and the calendar renders America/New_York. If you set a
  time, write the correct EDT/EST offset so it displays right; if the notes don't give a
  time, a date-only entry is fine.
- **Related skills:** `bd-calendar-past` (backfill a past window from the calendar),
  `bd-calendar-future` (log + prep upcoming meetings), `bd-calendar-prep`
  (chains both), `bd-summary` (write + publish the BD report). This skill
  is the single-call front door that feeds the same tracker.
- This skill supersedes the thin `/meeting-notes` command in the `research`
  plugin; prefer this skill.
