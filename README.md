# graph-skills

Public GTM skills for **The Graph**: installable Claude plugins for marketing and
business-development workflows.

> **This repo is auto-generated.** It's a sanitized mirror of a private source repo,
> published by a GitHub Action. Don't edit it directly; changes here are overwritten on
> the next sync. Notion database IDs, workspace slugs, and personal data are redacted and
> replaced with `<PLACEHOLDER>` tokens; fill in your own before using a skill.

## Install

In Claude Desktop: **Customize → Plugins → ＋ → Add marketplace**, then point it at this
repo (`brandonleekramer/graph-skills`). Install the plugin you want:

- **bd**: business development and inbound triage against a Notion BD Tracker, Google
  Calendar, and Gmail.
- **marketing**: a skill-orchestrated GTM launch loop plus co-marketing and newsletter skills.

In Claude Code: `/plugin marketplace add brandonleekramer/graph-skills` then
`/plugin install bd@graph-skills` (or `marketing@graph-skills`).

## Setup after install

These skills call external services and reference a workspace you must supply:

- Connect the relevant **connectors** (Notion, Google Calendar, Gmail) in your settings.
- Search each plugin's `SKILL.md` for `<...>` placeholders (e.g. `<BD_TRACKER_DB_ID>`) and
  replace them with the IDs of your own Notion databases/views.

## Plugins

| Plugin | What it does |
|---|---|
| [`bd`](plugins/bd) | BD cadence (calendar sync, call prep/notes, week/month/quarter summary) + inbound triage. |
| [`marketing`](plugins/marketing) | GTM launch loop, co-marketing, and quarterly newsletter skills. |

## License

Apache-2.0.
