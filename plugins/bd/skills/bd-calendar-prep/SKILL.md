---
name: bd-calendar-prep
description: >
  End-to-end BD calendar refresh: first run bd-calendar-past to backfill
  recent external ("outside team") meetings into The Graph BD Tracker (Notion)
  and attach any call notes from Gmail, then run bd-calendar-future to
  log and prep upcoming meetings with a call-prep brief on each. On a default run
  it then summarizes the past week's and upcoming week's calls. One command to
  close out the past window, get ready for the one ahead, and see the whole picture.
  Use this skill when the user asks to "prep my BD calendar", "refresh the BD
  tracker", "catch up and get me ready", "run the calendar prep", "do my weekly BD
  calendar", "reconcile past and upcoming calls", or runs /bd-calendar-prep.
version: 0.2.0
---

# BD — Calendar Prep (past + upcoming + weekly summary)

A single workflow that keeps **The Graph BD Tracker** current in both directions: it
**closes out the recent past** (logs meetings that happened and pulls their notes from
Gmail), then **preps the road ahead** (logs upcoming meetings and writes a call-prep brief
on each). On a **default run** it finishes by **summarizing the past week's and upcoming
week's calls** so you get the whole picture in one place. Run it as the weekly BD cadence,
or any time the tracker has drifted from the calendar.

This skill is an **orchestrator** — it does not re-implement the calendar/Notion/Gmail
logic. It runs the two sibling skills in order and reports a combined summary.

## What it runs

1. **`bd-calendar-past`** — backfills past external meetings into the tracker
   (date, time, Organizations, Attendees) and appends any Gmail call notes to each page.
2. **`bd-calendar-future`** — logs upcoming external meetings and writes a
   call-prep brief into each page (prior tracker history, or fresh research via
   `bd-call-prep` when there's no history).

Both siblings share the same outside-team filter, the same Notion IDs, and the same
SQL-limit guardrails — trust their SKILL.md for those details rather than duplicating them.

## Time windows

Each phase takes its own window and each has a sensible default:

- **Past phase** defaults to **the start of last week through yesterday**.
- **Upcoming phase** defaults to **now through the end of next week**.

If the user gives windows, pass them through to the matching phase. Honor phrasing like
"backfill the last two weeks and prep the next two", "just yesterday and tomorrow", or
"catch up since June 1 and prep through month-end". If the user gives a single window with
no direction, apply it to **both** phases (e.g. "do the last and next two weeks"). When
nothing is specified, use both defaults and **state both windows at the top of the output**.

## Process

1. **Confirm scope.** Determine the past window and the upcoming window from the user's
   request, or fall back to the two defaults above. State them before doing work.
2. **Phase 1 — past.** Invoke **`bd-calendar-past`** (a.k.a. `bd:bd-calendar-past`)
   for the past window. Let it run its full process: scope, filter, dedupe, resolve
   Organizations/Attendees, create entries, and attach Gmail notes. Capture its result.
3. **Phase 2 — upcoming.** Invoke **`bd-calendar-future`** (a.k.a.
   `bd:bd-calendar-future`) for the upcoming window. Let it run its full process:
   scope, filter, dedupe, resolve relations, create entries, and write a call-prep brief
   on each. Capture its result.
4. **Do not double-log.** Both phases run their own dedupe against the tracker, so meetings
   already present are skipped. If the past and upcoming windows overlap (e.g. a meeting
   earlier today), rely on that dedupe — don't create it twice.
5. **Phase 3 — summarize (default runs only).** When invoked with the **default windows**
   (no custom range given), finish by summarizing **all the calls across the past week and
   the upcoming week** — drawing on the notes just attached in Phase 1 and the prep briefs
   from Phase 2. Split into **Past week** and **Upcoming week**, one line per call
   (*Org / Meeting — key takeaway or prep headline*), and call out any open action items.
   This is a **readout in the response**, not a published tracker page — to publish a
   summary to Notion/Slack, use `bd-summary`. If the user gave custom windows, skip this
   phase unless they explicitly ask for the summary.
6. **Combine and report** (see Output).

## Output

Lead with the two windows covered, then a merged summary:

- **Past (window):** count logged, a short day-grouped list (**Org / Meeting — time**,
  ✓ notes added / — no notes), and anything skipped as a duplicate.
- **Upcoming (window):** count added, a day-by-day list (**Org / Meeting — time** with a
  one-line prep headline and whether prep came from **prior history** or **fresh research**),
  and — called out separately — meetings carrying **open action items** from last time
  ("don't drop the ball").
- Any new Organization / People pages created across both phases.
- Any borderline "outside team?" inclusions to eyeball.
- **On a default run, a Weekly Calls Summary** — the Phase 3 readout, split into **Past
  week** and **Upcoming week**, one line per call with open action items flagged.

Cite the BD Tracker calendar view under a `Sources:` line.

## Notes

- **Order matters:** run past before upcoming. Backfilling recent meetings first means the
  prep phase can draw on the freshest history (including notes just attached) when briefing
  upcoming calls with the same org.
- Re-running is safe because each phase dedupes against the tracker — but still let each
  phase run its own dedupe step; don't skip it.
- Related skills: `bd-calendar-past` and `bd-calendar-future` (the two phases
  this skill chains), `bd-call-prep` (per-call research, invoked inside the upcoming phase),
  `bd-call-notes` (log a single call), `bd-summary` (turn the refreshed tracker into the
  weekly report and publish it).
