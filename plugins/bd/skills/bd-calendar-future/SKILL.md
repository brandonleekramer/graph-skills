---
name: bd-calendar-future
description: >
  Pull upcoming external ("outside team") meetings from Google Calendar and add
  them to The Graph BD Tracker (Notion) — each with date, time, Organizations,
  and Attendees — then do call prep for every meeting: pull prior history with
  that org from the tracker, and when no prior notes exist, use the bd-call-prep
  skill to research and prepare. Looks ahead over whatever window the user
  specifies (e.g. "next two weeks", "through the end of the month", "tomorrow");
  defaults to the start of next week. Use this skill when the user asks to "prep
  upcoming calls", "add the upcoming week to the BD tracker", "set up next week's
  meetings", "sync upcoming BD calls", "get me ready for the week ahead", or runs
  /bd-calendar-future.
version: 0.2.0
---

# BD — Prep Upcoming Calls

Grab every **external / outside-team** meeting from the user's Google Calendar over an
**upcoming time window**, add each to **The Graph BD Tracker** calendar in Notion with full
metadata, and write a **call-prep brief** into each meeting's page — sourced from prior
history with that organization, or from fresh research when there's no history.

Only calls with **outside teams** belong in the tracker. Apply the same filter as
`bd-calendar-past` (see "Which meetings count").

## Live Notion IDs (The Graph BD Tracker)

- Database page: `<BD_TRACKER_DB_ID>`
- Tracker data source: `collection://<BD_TRACKER_DATA_SOURCE_ID>`
- Calendar view: `https://app.notion.com/<YOUR_WORKSPACE>/<BD_TRACKER_DB_ID>?v=<BD_TRACKER_CALENDAR_VIEW_ID>`
- Organizations Table: `collection://<ORGANIZATIONS_COLLECTION_ID>` (title: **`Company name`**)
- People Table: `collection://<PEOPLE_COLLECTION_ID>` (title: **`Person`**, plus **`Email`**, **`Organization`** relation)

Tracker properties: **`Name`** (title), **`Date`** (set `date:Date:start` +
`date:Date:is_datetime` = 1 for the time), **`Organizations`** (relation),
**`Attendees`** (relation), `GTMs & Events`, `Send to Slack`.

> If an ID stops resolving, fetch the database by URL and read the current IDs first.

## ⚠️ Avoid the Notion SQL limit

This workspace repeatedly hits the **"Query Data Source" SQL usage limit**. Match orgs and
people with **`mcp__Notion__notion-search`** (pass `data_source_url` = the Organizations or
People collection — not subject to the SQL quota). Read existing entries for dedupe and for
prior history with **`view` mode** against the calendar view (or `notion-search`), not `sql`.

## Scope the window

Look ahead over **whatever window the user specifies** — honor an explicit request like
"next two weeks", "through the end of the month", or "just tomorrow". Compute dates with
the shell (`date`), timezone **America/New_York**.

**Default (no window given): now through the end of next week.** Concretely, from now
through 23:59 on the Sunday that closes the next calendar week — so it always covers the
rest of the current week plus all of next week. Always **state the exact window covered at
the top of the output**. If attended and the request is ambiguous, confirm the window;
if unattended (scheduled), assume the default and state it.

## Which meetings count (outside-team filter)

Pull events with `mcp__Google_Calendar__list_events` (`orderBy: startTime`); large payloads
auto-save to a file — parse with `jq`/Python or a subagent returning clean JSON. Keep an
event only if it has attendees **and** ≥1 external domain (not `thegraph.foundation` /
`thegraphfoundation.slack.com`; `teammate.personal@example.com` is internal). Drop personal/hold/
holiday/booth/governance/webinar/logistics blocks and `Canceled:`/`Hold:` prefixes. Treat
`edgeandnode.com` as near-internal (include only with a real outside partner domain or an
already-tracked series like CIP / Fidelity). When unsure, include and flag.

## Process

1. **Scope the window** and pull calendar events.
2. **Filter** to outside-team meetings; de-duplicate recurring instances.
3. **Dedupe against the tracker** (view mode / `notion-search`): skip meetings already
   logged for those dates; report skips.
4. **Resolve Organizations** via `notion-search` (Organizations collection); create missing
   ones with `notion-create-pages` (`{"Company name": "…"}`).
5. **Resolve Attendees** via `notion-search` (People collection); create missing ones
   (`{"Person","Email","Organization"}`) and link. Search before creating — never duplicate.
6. **Create the tracker entries** with `Name`, `date:Date:start` (ISO + correct offset),
   `date:Date:is_datetime` = 1, `Organizations`, and `Attendees`.
7. **Call prep for every meeting** — write a prep brief into each meeting's Notion page:
   - **First, look for prior history.** For the meeting's organization and attendees, pull
     prior tracker entries (view mode / `notion-search` on the tracker data source). Read
     the most recent 1–3 pages for that org and extract: last meeting date, key topics,
     decisions, and **open action items / follow-ups**.
   - **If prior notes exist**, synthesize them into the brief (relationship history + open
     items + suggested talking points).
   - **If there is no prior history/notes**, invoke the **`bd-call-prep` skill** (a.k.a.
     `bd:bd-call-prep`) to research the organization and prepare — company
     background, what they do, why they'd work with The Graph, and 2–3 suggested talking
     points. Use its output as the brief. (bd-call-prep may also web-search the org.)
   - Append the brief to the page with `mcp__Notion__notion-update-page`
     (`command: insert_content`):

     ```
     ## Call Prep
     **Organization:** <company> — <one-line background>
     **Prior interactions:** <count + last meeting date, or "first interaction">
     **Last meeting:** <key takeaways / where things stand>
     **Open items:** <unresolved action items / follow-ups, or "none on file">
     **Suggested talking points:**
     - <point 1>
     - <point 2>
     - <point 3>

     _Prep basis: <prior tracker notes | fresh research via bd-call-prep>_
     ```
8. **Verify.** Re-fetch 2–3 created pages and confirm date/time, Organizations, Attendees,
   and that the Call Prep section saved.

## Output

Report concisely:

- Count of meetings added and the **exact window covered**.
- A day-by-day list: **Org / Meeting — time**, each with a one-line prep headline and
  whether prep came from **prior history** or **fresh research**.
- Anything **skipped as a duplicate**, borderline "outside team?" inclusions, and any new
  Organization / People pages created.
- Call out meetings with **open action items** from last time — those are the "don't drop
  the ball" ones.

Cite the BD Tracker calendar view under a `Sources:` line.

## Notes

- Times: write `date:Date:start` with the correct EDT/EST offset so the displayed time is right.
- Re-running is safe only because of the dedupe step (step 3) — always run it.
- Related skills: `bd-call-prep` (per-call research/prep — invoked here when no history exists),
  `bd-call-notes` (log a call afterward), `bd-calendar-past` (the retrospective sibling
  that captures what actually happened and pulls Gmail notes), `bd-calendar-prep` (runs
  the past sibling then this one back-to-back).
- Page creation is not SQL-rate-limited; batch `create-pages` and parallelize `update-page`
  calls (~10 at a time).
