# Overview

The `bd` plugin's skills, run against the Notion **BD Tracker**, **Google Calendar**, and
**Gmail**. Each subfolder here is a single `/slash` skill with its own `SKILL.md` (inputs,
outputs, and triggers). The skills fall into three groups: **Core BD** (the day-to-day
prep, logging, and reporting cadence), **Triage BD** (drafting on-brand replies to inbound
asks), and **Helper BD** (the calendar sync building blocks that the core skills build on).

For the plugin overview and install steps, see the [plugin README](../README.md).

## Core BD Skills

| Skill | What it does | Status |
|---|---|---|
| [`bd-call-prep`](bd-call-prep/SKILL.md) | Prepares a briefing for a single upcoming BD call using Google Calendar and Notion history, plus web research on the org. | ✅ Live |
| [`bd-call-notes`](bd-call-notes/SKILL.md) | Logs a single call from pasted notes, a transcript, or a file: creates the tracker entry (title, date, Organizations, Attendees), checks Gmail for related context, and writes a structured summary (key points, decisions, action items) into the page body. | ✅ Live |
| [`bd-calendar-prep`](bd-calendar-prep/SKILL.md) | Runs `bd-calendar-past` then `bd-calendar-future` back-to-back: closes out recent meetings (with Gmail notes), then logs and preps upcoming ones. On a default run it also summarizes the past and upcoming week's calls. One command for the full calendar refresh. | ✅ Live |
| [`bd-summary`](bd-summary/SKILL.md) | Writes a BD activity summary from the tracker and publishes it in one pass: a "Summary" page dated the last Friday of the period at 8pm ET that triggers a Slack notification. Defaults to the current week; also does month and quarter. | ✅ Live |

## Triage BD Skills

Draft-only replies; BK reviews and sends.

| Skill | What it does | Status |
|---|---|---|
| [`triage-events`](triage-events/SKILL.md) | Turns an inbound ask to sponsor, speak at, sit on a panel, staff a booth, judge, or attend an event into a polite reply that declines new commitments through Q3/Q4 2026, never citing budget or financial reasons, while keeping the door open for next year. | ✅ Live |
| [`triage-hiring`](triage-hiring/SKILL.md) | Turns an inbound job-seeker message into a warm reply that the Foundation is not currently hiring (nor, to BK's knowledge, other ecosystem teams), asks for a short background summary to pass along, and points to https://sailonchain.com/ for current blockchain job postings. | ✅ Live |
| [`triage-security`](triage-security/SKILL.md) | Turns an inbound security-, audit-, pentest-, or bug-bounty-vendor pitch into a gracious decline (the Foundation is already contracted with multiple providers through the next year), leaving the door open to revisit later. | ✅ Live |
| [`triage-kols`](triage-kols/SKILL.md) | Turns an inbound KOL, influencer, or KOL-agency pitch into a short, closed decline: the Foundation is not prioritizing KOL or influencer campaigns at this time. No reason given and no opening for follow-up. | ✅ Live |
| [`triage-seo`](triage-seo/SKILL.md) | Turns an inbound SEO, growth, PR, content, or other marketing-agency pitch into a courteous decline: the service looks valuable but is not a current need, so the Foundation is not interested at this time. | ✅ Live |
| [`triage-add-signal`](triage-add-signal/SKILL.md) | Turns a developer's "my Subgraph won't sync / isn't being indexed" question into a clear reply: explains that Indexer interest scales with signal, recommends adding curation (at least 500 GRT, ideally 1,000+) to get picked up, and drops in the Graph Explorer link when a Subgraph ID is provided. | ✅ Live |

## Helper BD Skills

The calendar-sync building blocks. Usable on their own, but usually driven by
`bd-calendar-prep`, which chains them.

| Skill | What it does | Status |
|---|---|---|
| [`bd-calendar-past`](bd-calendar-past/SKILL.md) | Pulls past external ("outside team") meetings from Google Calendar into the BD Tracker (date, time, Organizations, Attendees), then checks Gmail for call notes and appends them to each meeting's Notion page. Looks back over any window the user specifies; defaults to the start of last week. | ✅ Live |
| [`bd-calendar-future`](bd-calendar-future/SKILL.md) | Pulls upcoming external meetings into the BD Tracker and preps each one: pulls prior history with the org, and runs `bd-call-prep` when no notes exist yet. Looks ahead over any window the user specifies; defaults to the start of next week. | ✅ Live |
