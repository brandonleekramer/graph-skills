# Reference — Review Gates

**BK owns and leads every review gate** across all phases (per the workflow's v1
decisions). Automation graduates to unattended only after a step has proven out over
several runs. Until then, every gate stops for a human.

## The gates, in order

| # | Gate | Owner | Skill hands off after | Notion `Content Status` |
|---|---|---|---|---|
| G0 | Message approved? | BK | `gtm-brief` → `brief.md` | `⚠️ BK to Review` |
| G1 | Plan + blog approved? | BK | `gtm-campaign` + `gtm-blog` | `⚠️ BK to Review` |
| G2 | Brand / legal check | BK (+ Legal) | `gtm-designs` (+ any claims) | `⚠️ Legal to Review` |
| GDOC | Docs edits approved? | BK | `gtm-docs` → `docs-plan.md` | `⚠️ BK to Review` |
| G3 | Schedule approved? | BK | `gtm-schedule` → calendar | `⚠️ BK to Review` |

## How a skill honors a gate
1. Produce the artifact (file in the campaign folder; row/updates in Notion).
2. Set the relevant Notion `Content Status` to the `⚠️ … to Review` value.
3. **Stop and surface the artifact for BK.** Summarize what was produced, what decision
   is needed, and what happens next. Do NOT advance to the next skill automatically.
4. Only proceed once BK approves. On approval, advance status (e.g. `✅ Ready to Post`,
   `📅 Scheduled`) and continue.

## Unattended runs
If the session is running unattended (scheduled task, user away), do NOT skip the gate.
Complete all work up to the gate, set the review status, and leave a clear written
summary of the pending decision. Never publish, commit to a protected branch, or push to
a live channel without an approval on record.
