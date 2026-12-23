---
name: gtm-roadmap-update
description: >
  Update one component of the Notion Ecosystem GTM Roadmap (Subgraphs, Substreams, Token API,
  liquid staking, Horizon, chains, and others) so its umbrella parent page and its phase or
  subcomponent child pages match the local drafts/<component>/ folder. Rebuilds the parent as a
  shareable 1 to 2 page roadmap with the roadmap visual at the top, rebuilds each child as an
  execution playbook, applies the product color to headings, keeps old content in an Appendix
  toggle, and links Content Tracker items to the right pages. Use when the user says
  "/gtm-roadmap-update", "update the roadmap for <component>", "sync the <component> roadmap
  in Notion", "make the Notion roadmap match drafts/", or "clean up the <component> GTM pages".
---

# /gtm-roadmap-update: sync a GTM Roadmap component with drafts/

One component of the **Ecosystem GTM Roadmap** in Notion is a family of pages:

- **(a) Parent page:** the umbrella roadmap for the component. Anyone in the internal ecosystem can read it.
- **(b) Child pages:** one per phase or subcomponent. These are the product marketing manager's execution playbooks.
- **(c) Local folder:** `drafts/<component>/` in graph-gtm-kit. This folder is the working source: plans, decisions, dates, analysis, and roadmap visuals.

This skill makes the three agree and keeps them agreeing over time.

## When to use
- A component's dates, phases, or plan changed in `drafts/` and Notion is behind.
- A component's parent or child pages are stale, messy, or styled inconsistently.
- A first pass to bring a component into the standard layout.

## When NOT to use
- Logging individual posts or assets in the Content Tracker. Use `/gtm-schedule`.
- Writing the plan itself. Use `/gtm-brief` and `/gtm-campaign`. This skill syncs plans that already exist.

## Color map

Apply the color to every `##` heading (and `##` toggle headings) as a background. Every `###` heading (and `###` toggle headings) is `gray_bg`.

| Component | `##` headings | `###` headings |
|---|---|---|
| Subgraphs (includes REO and Subgraph Service) | `purple_bg` | `gray_bg` |
| Substreams | `blue_bg` | `gray_bg` |
| Token API, liquid staking, Horizon, chains | `pink_bg` | `gray_bg` |
| Anything else | Ask the user before starting | `gray_bg` |

Notion has no white text color. A `*_bg` heading shows white text in dark mode, which is what the user sees and wants. Do not try to force white text with spans. If the user asks for "white text on X background", use `X_bg` and say why in one line.

Use only H2 and H3 headings. No H1, no H4.

## Notion facts

| Thing | Value |
|---|---|
| Ecosystem GTM Roadmap page | `<GTM_ROADMAP_PAGE_ID>` |
| GTM Campaigns data source (parent and child pages live here) | `collection://<GTM_EVENT_DATA_SOURCE_ID>` |
| Content Calendar data source (The Graph Content Tracker) | `collection://<XCAL_ANALYTICS_DATA_SOURCE_ID>` |
| Parent to children relation | `Children GTMs` on the parent, `Parent GTM` on each child |
| GTM page to content items | `Marketing Calendar` on GTM pages, paired with `GTM/Event` on Content Calendar items. Set one side; Notion fills in the other |
| Last-updated date | Fetch the schema first. It was `BK Last Updated` and is now `Last Updated` |

Property names change. Always fetch the data source schema before writing properties.

## Inputs
- **Required:** the component name, or its parent page URL.
- **Optional:** the local folder (default: find it under `drafts/`), the color (default: the color map), and any decisions the user has already made.

## Process

### 1. Gather (read only)
1. Load Notion tools in one ToolSearch call: `notion-fetch`, `notion-search`, `notion-update-page`, `notion-query-data-sources`, `notion-create-file-upload`, `notion-delete-pages`. Load `device_bash` for the local folder.
2. Fetch the parent page. Read `Children GTMs` and fetch every child. Read `notion://docs/notion-flavored-markdown-spec` once before writing.
3. Search Notion for duplicate roadmap pages for the same component, such as memos in BK Strategy Hub / Internal Strategy Memos. List them.
4. Read the local folder. Start with any `*-CONTEXT.md` file, then the newest GTM plan, the decisions log, and any local copy of a Notion page. Find the roadmap visual (`*roadmap*.png`) and its source script (for example `roadmap-src/build.py`). The dates in the script are the visual's source of truth.
5. Query the Content Calendar for the component's items (names, dates, current `GTM/Event` values).

### 2. Reconcile and check in (stop here for approval)
Compare every date and step across the local folder, the visual's source script, the parent, the children, and the Content Calendar. Then send the user one short findings message and ask with AskUserQuestion. Always cover:

- **Date mismatches**, each with its sources. Never pick a date silently.
- **Audience for the parent:** does the parent show internal-only items (future steps, freezes, unannounced dates) with or without an "Internal" callout?
- **Content Tracker linking rule.** The default: link each item to its phase and to the parent; link pre-launch and archived items to the parent only; never remove existing links.
- **Duplicate pages:** make the parent the source of truth and link or delete the duplicate. Delete only on explicit user instruction.
- Anything in the plan marked "confirm" or "open".

Do not write to Notion until the user answers.

### 3. Rebuild the parent (the shareable roadmap)
Use `replace_content`. Order:

1. **Roadmap visual** at the top with a caption naming its source folder. Upload it with the steps in "Uploading the roadmap image".
2. `## Summary`: what the component is, in 3 to 5 sentences, plus the one-line message in a callout with the same color background.
3. `## Roadmap at a glance`: one table of every phase and step with dates (announce, go live, full effect, or the component's equivalents). Then one line with any rules that apply to every step.
4. `## <Phase or subcomponent name> (<dates>)`: one section per child. Give 3 to 5 key facts and the status, then "Execution details:" with a page mention of the child.
5. `## How each step runs`: the repeatable sequence, if the component has one.
6. `## Resources`: GIPs, repos, docs, dashboards, blogs, the local folder path, and a note that assets live in the Content Tracker through `Marketing Calendar`.
7. `## Appendix` as a toggle heading, containing `###` toggles. Every piece of old content that is still useful goes here, as close to verbatim as possible: earlier summaries, old comms lists, raw notes, inline databases, and the content of any duplicate page you are about to delete. Label each toggle with where it came from and its era.

Keep it to about 1 to 2 printed pages above the Appendix. Update the `Description` and the last-updated date properties.

### 4. Rebuild each child (the execution playbook)
Use `replace_content`. Sections, in this order where they apply:

1. `## Overview`: what this phase does, status, dates, links to the parent and to the previous and next child, owner, local source files, and where assets are tracked.
2. `## Steps` or `## The rule`: the dates table and the rule.
3. `## Messaging`: thesis, key figures marked safe or not safe for public copy, and a say / do-not-say table.
4. `## How to run each step` or `## Execution by beat`: numbered step-by-step instructions with channels and owners. Add an assets-per-beat table (date, beat, channels, owner, status) and a checklist of upcoming beats.
5. `## Go and no-go checks`, `## Projected impact` or `## Results`, `## Risks`, `## Open questions`, `## Lessons` (for finished phases).
6. `## Resources`.
7. `## Appendix` toggle with the page's previous content, if anything would otherwise be lost.

A finished phase is an execution record plus lessons. An active phase is a working playbook. Keep everything the old page had: rework it or move it to the Appendix, never drop it.

### 5. Link Content Tracker items
For more than about 10 items, hand this to a background subagent with the linking rule the user approved, the three target page URLs, and the item list. Tell it:
- Fetch each item's current `GTM/Event` value and write the union, because relation updates replace the whole array.
- Never remove a link unless the user names it.
- List GOH or multi-topic items it is unsure about instead of linking them.
- Verify by reading `Marketing Calendar` on every target page.

Pass on its findings and ask the user about the unsure items. Do not backfill missing past items unless asked.

### 6. Delete duplicates (only if the user said so)
Move the duplicate's content into the parent's Appendix first, then call `notion-delete-pages` with `user_confirmed: true`. Tell the user it is in Trash and can be restored, and mention any relations the deleted page had.

### 7. Sync the local folder
Update the local copy of the Notion page, if one exists, and the context file's open items so both point to the parent page URL as the source of truth. Add one line saying how to update the roadmap next time (edit the visual's source script, rebuild the PNG, update the parent table, the child tables, and the Content Calendar).

### 8. Verify
Fetch each page once. Check for:
- empty headings
- headings without the right color
- tables with dates that differ from the local source
- a missing image
- missing child mentions

Fix what you find, then report in a few lines: what changed per page, the mismatches you resolved and how, and anything still open.

## Uploading the roadmap image
Notion's tools cannot swap an existing image block, but they can upload a new one:

1. `notion-create-file-upload` with the PNG filename.
2. In `device_bash` (the image is on the user's computer), run `curl -sS -X POST "<upload_url>" -H "authorization: <header from upload_headers>" -F "file=@<path>.png;type=image/png"`. The response needs `"status":"uploaded"`.
3. Put `<image source="file-upload://<id>">caption</image>` as the first block of the parent. The upload link expires in about 30 minutes, so upload right before writing the page.

## Pitfalls (learned on REO)
- **A number at the start of a heading becomes a list.** `### 1. Launch` turns into an empty heading plus a numbered list. Write `### Beat 1: Launch`.
- **Bare filenames become links.** `roadmap.md` in text autolinks to `http://roadmap.md`. Put file paths in `<code>`.
- **`replace_content` must keep `<database>` and `<page>` tags.** Otherwise the call fails, or child content is deleted. Move inline databases into the Appendix with their exact tags.
- **Comments on rewritten text can lose their anchor.** If the old page has discussions, tell the user.
- **Color changes:** use `update_content` with `replace_all_matches: true` on the exact tag strings (`<h2 color="...">`, `<h3 color="...">`, `<toggle heading="h2" color="...">`, `<toggle heading="h3" color="...">`).
- **Multi-source SQL** needs a Notion Business plan. Use single-source SQL or rows mode.
- **Dashboard and blog URLs drift.** Check the drafts for the current URL, such as a relaunched dashboard, before writing links.

## Writing rules
Follow CLAUDE.md and STYLE.md:
- ASD-STE100 and no em dashes
- "The Graph", and capitalized Indexer, Delegator, and Curator
- no price, return, or token-value framing
- no fabricated numbers: every figure comes from the local folder or an existing Notion page

Chain-support claims are checked against `networks-registry/`. Short sentences, active voice, dates as "Nov 17, 2026" in tables.
