# Research Workflows

> **Renamed from `reporting-workflows`.** This plugin now holds a single skill,
> [`x-calendar-analytics`](skills/x-calendar-analytics/SKILL.md). The BD reporting
> **skills**, the `/meeting-notes` command, and the archived `legacy/` drafts that used
> to live here all ship in the [`bd`](../bd) plugin now.

Where things went:

| Was here (`reporting-workflows/`) | Now |
|---|---|
| `skills/write-weekly-report` | [`bd` › `bd-summary`](../bd/skills/bd-summary/SKILL.md) (merged) |
| `skills/send-weekly-report` | [`bd` › `bd-summary`](../bd/skills/bd-summary/SKILL.md) (merged) |
| `skills/call-prep` | [`bd` › `bd-call-prep`](../bd/skills/bd-call-prep/SKILL.md) (renamed) |
| `commands/meeting-notes` | [`bd` › `commands/meeting-notes`](../bd/commands/meeting-notes.md); prefer the richer [`bd-call-notes`](../bd/skills/bd-call-notes/SKILL.md) skill |
| `legacy/` drafts | [`bd/legacy/`](../bd/legacy) |

## What's here

### Skills

- `x-calendar-analytics`: X/social calendar analytics. See [`skills/x-calendar-analytics/SKILL.md`](skills/x-calendar-analytics/SKILL.md).

## Setup

`x-calendar-analytics` reads the X analytics export from the repo. No connectors or
environment variables are required.

For BD summaries, call prep, and meeting-note logging, see the [`bd`](../bd) plugin.

> **Consolidation note:** with the command and legacy drafts moved out, this plugin
> holds one skill. It may be folded into another plugin in a future pass.
