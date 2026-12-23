---
name: goh
description: >
  Run the weekly Graph Office Hours (GOH) workflow end to end. Before the call: build the
  slide deck from the house template and draft the 1h-before Discord announcement. After the
  call: make the GOH image with the right number and date (one image for YouTube, X, Reddit,
  and Telegram), write the YouTube title
  and description, write the long-form summary for The Graph Forum, draft the Discord, X,
  Telegram, and Reddit posts, and log them in a Notion Content Calendar entry made from the
  "GOH Posts @Today" template. Everything is saved to a dated folder in
  drafts/graph-office-hours/. Use when the user says "/goh", "/graph-office-hours", "make the GOH
  deck", "build this week's office hours deck", "prep the Graph Office Hours slides", "GOH
  recap", "post-GOH posts", "GOH thumbnail", "write the GOH forum summary", or asks for the
  weekly community-call presentation or its follow-up posts. NOT for a single launch's slides
  (that is the GTM workflow) or for the weekly X calendar (/gtm-socials, /weekly-socials).
---

# /goh: the weekly community call, before and after

Graph Office Hours is the weekly ecosystem call (Tuesdays, 17:00 UTC, Discord stage). This
skill covers both halves of the week's work:

- **Phase A, before the call:** the deck and the 1h-before Discord announcement.
- **Phase B, after the call:** the GOH image, the YouTube upload copy, the forum summary, the
  channel posts (Discord, X, Telegram, Reddit), and the Notion Content Calendar entry.

The deck is data-driven: content lives in a config file, styling lives in the generator.
Never hand-build slides or restyle. Edit the config and run the generator. The thumbnail
works the same way: run the script, never edit the image by hand.

## Which phase to run
- The user asks for the deck, agenda, or slides, or it is before 17:00 UTC on call day → Phase A.
- The user says the call is done, asks for the recap, thumbnail, forum summary, or posts, or
  gives a recording or transcript → Phase B.
- `/goh` with no other context → ask in one question which phase to run.
- Phase B can run on its own. It reads the deck from Phase A in the same dated folder.

## When NOT to use
- A single product or feature launch → the GTM workflow (`/gtm-brief` … `/gtm-socials`).
- The weekly X calendar → `/weekly-socials`. Launch social copy → `/gtm-socials`.

## Where everything is saved
All output for one call goes to one dated folder on the call date:

`drafts/graph-office-hours/<YYYY-MM-DD>/`

| File | Phase | What it is |
|---|---|---|
| `GOH <Mon D YYYY>.pptx` | A | The deck |
| `GOH <Mon D YYYY>.config.js` | A | The deck's content config (next week carries forward from it) |
| `GOH <Mon D YYYY> - discord-announcement.md` | A | The 1h-before announcement |
| `graph-office-hours-<MMDDYY>.png` | B | The GOH image for YouTube, X, Reddit, and Telegram, 1920x1080 |
| `GOH <Mon D YYYY> - youtube.md` | B | YouTube title, description, and chapters |
| `GOH <Mon D YYYY> - forum-summary.md` | B | Long-form summary for The Graph Forum |
| `GOH <Mon D YYYY> - posts.md` | B | Discord, X, Telegram, and Reddit posts |

Month names follow the existing files: `Sept` for September, otherwise the three-letter
abbreviation (`Oct`, `Nov`). Example: `drafts/graph-office-hours/2026-11-03/GOH Nov 3 2026.pptx`.
The OBS recording (`<YYYY-MM-DD> <HH-MM-SS>.mp4`) usually lands in the same folder.

Create the folder if it does not exist. Never write GOH output anywhere else in the repo.
When files are built in the sandbox, copy each one back to this folder before you finish.

## Inputs
- **The week's raw material:** what to carry forward and what is new (Phase A questions).
- **The call itself (Phase B):** a transcript if one exists, the user's notes, and the deck.
- **Links (Phase B):** the YouTube URL and the forum URL, when the user has them.
- **Templates (do not edit):**
  - `scripts/build-deck.js` (deck generator), `scripts/deck-config.example.js` (the Sept 8
    2026 deck as a worked example), `references/design-spec.md`.
  - `scripts/build-thumbnail.py` (thumbnail generator) and its base image,
    `drafts/graph-office-hours/templates/goh-thumbnail.png`.
  - Notion template page "📢 GOH Posts @Today" (template ID
    `<GOH_POSTS_TEMPLATE_ID>`) in The Graph Content Calendar data source
    (`collection://<XCAL_ANALYTICS_DATA_SOURCE_ID>`).
- **Last week:** the newest dated folder in `drafts/graph-office-hours/` before this one:
  its `.config.js`, `forum-summary.md`, and `posts.md` (older weeks use `recording-posts.md`).
  Use these for carry-forward topics, the GOH number, and the post format.
- **Adjacent ecosystems slide:** the newest `crons/ecosystem-impacts/YYYY-MM-DD.md` (Monday run) has a ready "GOH slide: Adjacent ecosystems" block (Scheduled, Watch list, speaker notes). Run `/ecosystem-impacts` first if it is older than 4 days.
- **Repo sources for verification:** `networks-registry/` (chain support), `STYLE.md`,
  `GLOSSARY.md`, `strategy/products.md`, `strategy/roadmap.md`, `strategy/channels.md`
  (handles), `llms.txt`, and `forum.thegraph.com` / `thegraph.com/blog` for GIPs and figures.

## Set the call meta (both phases)

1. **Date.** Default to the upcoming Tuesday at 17:00 UTC on the Discord stage (Phase A), or
   the most recent Tuesday (Phase B). Use `date` to resolve it. Confirm the date if ambiguous.
2. **GOH number.** Read the number from last week's files (`Graph Office Hours #281` in the
   forum summary or posts title). Add one per weekly call since then. The reference point is
   **#281 = October 27, 2026**. If a week was skipped or the math disagrees with the files,
   ask the user. State the number you used in your first message so the user can correct it.
3. **Strings.** `meta.title` and `meta.footer` are `Graph Office Hours  ·  <Mon D, YYYY>`.
   Post and file titles are `Graph Office Hours #<n> (<Month D, YYYY>)`.

---

## Phase A: before the call

### A1. Load last week
Read last week's `.config.js` and list its slide topics. This gives the carry-forward options.

### A2. Ask the two questions (required: use AskUserQuestion, do not skip)
- **Q1, carry forward:** "Which topics from last week should carry forward?" `multiSelect`,
  options = last week's slide topics, plus "Fresh start (nothing)". For each carried item,
  ask in one follow-up what changed since last week (status moved, numbers updated, done).
- **Q2, new this week:** "What new content or announcements are happening this week?"
  `multiSelect` over categories: Product / protocol update, Chain deal, Governance / GIP,
  Ecosystem / hackathon / event, Team / ops, Other. Then gather the specifics for each
  selected category (what it is, status, any figures, whether it can be public).
Ask only what you need. One round of follow-ups is usually enough.

### A3. Verify every item against the repo (never fabricate)
This is the highest-risk step. The same rules apply to every Phase B file.
- **Chains and network support:** check `networks-registry/registry/{namespace}/{network}.json`
  `services`. Never assert or infer support from anywhere else. Forward-looking launches
  ("coming this week") are fine when the user has cleared them. Label them as upcoming.
- **Stats** (issuance, query volumes, TVL, counts, dates): confirm against the repo, the GIP,
  or the forum or blog. If a number is not verifiable, leave it out or flag the gap. Do not
  invent a specific to replace a vague phrase.
- **Product claims and framing:** use `llms.txt` and `strategy/products.md`. Liquid staking is
  a utility and accessibility improvement, **never** framed as a return. Keep the
  "informational only, not financial advice" note wherever it appears. Never write GRT with `$`.
- **Chain deals:** default to momentum. Give no counterparties or exact counts unless the
  user explicitly clears specifics. This is a public call.

### A4. Assemble the config
Copy `scripts/deck-config.example.js` to `GOH <Mon D YYYY>.config.js` in the dated folder and
edit the `slides` array. Keep the `title` opener (its `agenda` matches the content slides in
order) and the `closing` "Open floor" slide. Map each topic to a slide `type` (see
`references/design-spec.md`): parallel points → `cards` (3 or 4); now vs next → `twoCol`; a
headline number → `statCards`; a pipeline with dated items → `comingUp`; people → `team`.
Add per-slide `notes` (speaker notes) where useful.

### A5. Generate and QA
- Generate in the pptx skill sandbox, where pptxgenjs is available:
  `node scripts/build-deck.js "<week>.config.js" "GOH <Mon D YYYY>.pptx"`.
- QA per `references/design-spec.md`: `validate.py` passes; `markitdown | grep` finds no em
  or en dashes; render to images and check every slide for overflow, overlap, alignment, and
  contrast. Fix in the config or generator and rebuild. Never hand-edit the packed pptx.
- Save the `.pptx` and `.config.js` to the dated folder and present the deck.

### A6. Discord announcement
Write `GOH <Mon D YYYY> - discord-announcement.md` (post at ~16:00 UTC, one hour before):
the agenda highlights as bullets and any action items for Indexers, then the closing line
"Indexers, Builders, Delegators, and anyone curious about The Graph are all welcome. See you on
stage." (capital B in Builders). Never include read-ahead links, and never add the `@Indexer`
ping. Add a shorter variant below it with the same rules. Match last week's file for format, but
drop any read-ahead or `@Indexer` lines it has. Pre-call X and Telegram reminders follow the B5
rules: `🟣` bullets, plain text on Telegram, and the B2 image attached. If the user wants those
reminders, run B2 before the call and reuse the same file in Phase B.

---

## Phase B: after the call

### B1. Gather the call material
Ask once, in one AskUserQuestion round or a short message, for:
- **A transcript** (or a confirmation that none exists). With no transcript, write from the
  deck plus the user's notes and say so in each file's header. Never invent what was said:
  no quotes, no audience questions, and no decisions that are not in the source.
- **What changed on the call** compared with the deck (anything added, dropped, or corrected).
- **The YouTube URL and the forum URL**, if they are already live.
If the user has no links yet, use the slots `[YOUTUBE LINK]` and `[FORUM LINK]`. These are
the only placeholders allowed. List every slot left open in your final message, and offer to
fill them (in the files and in Notion) when the user sends the links.

### B2. GOH image (YouTube, X, Reddit, Telegram)
One image goes on all four channels: the YouTube thumbnail and the image attached to the X,
Reddit, and Telegram posts. Do not make a separate version for any channel. Run the generator.
It erases the subtitle on the template and redraws it in Poppins Regular:

```
python3 skills/plugins/marketing/skills/goh/scripts/build-thumbnail.py --number <n> --date <YYYY-MM-DD> \
  --out "drafts/graph-office-hours/<YYYY-MM-DD>/graph-office-hours-<MMDDYY>.png"
```

The subtitle reads `Episode #<n> · <Month D, YYYY> · 17:00 UTC · Discord` (full month name, for
example `Episode #290 · January 5, 2027 · 17:00 UTC · Discord`). Use `--time` or `--place` only
if the call moves. The script needs Pillow, numpy, and opencv-python. The user's computer has
all three and Poppins; run it there with the device shell when it is linked.

Open the PNG and check it: the number and date are right, the subtitle lines up with the left
edge of the title, and there are no smudges left from the old text. The file is 1920x1080 and
about 2.1 MB. Upload it to YouTube from a computer, because the phone limit is 2 MB. If the
template image ever changes, measure the geometry constants at the top of the script again.

Never use the older templates in `templates/v1/` or the drafts in `templates/v2-dev/`.

### B3. YouTube title and description
Write `GOH <Mon D YYYY> - youtube.md`:
- **Title:** `Graph Office Hours #<n> (<Month D, YYYY>)`.
- **Description:** a one-sentence lead with the two or three biggest items, an "In this
  session" bullet list that follows the deck agenda, key links, `Full recap on the forum:
  [FORUM LINK]`, and the standing line "Join Graph Office Hours every Tuesday at 17:00 UTC on
  The Graph Discord."
- **Chapters:** add timestamps only from a transcript or the user. Otherwise leave the note
  "(Add chapters here once you have timestamps.)".

### B4. Forum summary (long form)
Write `GOH <Mon D YYYY> - forum-summary.md` for The Graph Forum. Use last week's summary as
the format reference:
- Title `# Graph Office Hours #<n> (<Month D, YYYY>): Summary`, then the recording link and host.
- One `##` section per agenda topic, in deck order. Each section explains what changed, why
  it matters, and what readers must do. Put action items in bold and first in their section
  (for example "**Indexers: sync the ENSv2 Subgraph now**").
- Full links to releases, GIPs, docs, dashboards, and registry commits.
- More depth than the deck: the forum is the record of the call. Keep every fact verified
  (A3 rules) and keep the liquid staking disclaimer.
- End with the open floor and the standing line "Questions or feedback? Reply below, or join
  the next call on **Tuesday at 17:00 UTC** on the Discord stage."

### B5. Channel posts
Write `GOH <Mon D YYYY> - posts.md`. The user posts these after the video is on YouTube and
the summary is on the forum, so every post links to the recording, and the longer posts also
link to the forum recap. Use last week's posts as the format reference.

| Channel | Format |
|---|---|
| **Discord** | `📺 **Graph Office Hours #<n> is up.**` with the recording link, a "What we covered" bullet list (bold topic labels, action items first), "Read more" links in `<>` to stop embeds, the forum recap link, and the next-call line. |
| **X** (`@graphprotocol`) | One post, under 280 characters: `Graph Office Hours #<n> is up 📺`, four `🟣` highlights, `➕ Many more updates from The Graph ecosystem`, and the YouTube link. Count the characters and report the count. |
| **Telegram** (t.me/graphprotocol) | Plain text, no Markdown: no asterisks or other formatting marks anywhere, including the title line and labels. The X highlights, each starting with `🟣` and a short label and a colon, then `Watch:` (YouTube) and `Recap:` (forum). |
| **Reddit** (r/thegraph) | A title (`Graph Office Hours recap (<Mon D>): <top 2 or 3 items>`) and a body with the recording link, four or five `🟣` highlights of two or three sentences each, a `➕` line for the rest, the forum link, and the next-call line. |

**Image:** attach `graph-office-hours-<MMDDYY>.png` (B2) to the X, Telegram, and Reddit posts. Put
an `**Image:**` line that names the file above each of those three posts in `posts.md`. On
Telegram the post is the photo caption, so keep it under 1,024 characters. On Reddit, put the
image at the top of the body. Discord needs no image, because the recording link shows the
YouTube thumbnail.

Highlight bullets on X, Telegram, and Reddit always start with `🟣`. Never use `✅` or any other
check mark in posts.

Rules for every post: verified facts only (A3), the STYLE.md rules below, handles from
`strategy/channels.md`, and the same top items in the same order across channels.

### B6. Notion Content Calendar entry
Create one entry in The Graph Content Calendar for the call and put the posts in it.
1. **Check for an existing entry first.** Search the data source for a GOH entry on the call
   date. If the user already made one, update it instead of making a second one.
2. **Create the page from the template.** Use `notion-create-pages` with parent
   `data_source_id: <XCAL_ANALYTICS_DATA_SOURCE_ID>` and
   `template_id: <GOH_POSTS_TEMPLATE_ID>` (do not pass `content`). Properties:
   - `Name`: `GOH #<n>` followed by a date mention of the call date (the same style as
     earlier entries, such as "GOH @Oct 27, 2026"). Read `notion://docs/notion-flavored-markdown-spec`
     for the mention syntax. If the mention is not accepted, use `GOH #<n> (<Mon D, YYYY>)`.
   - `date:Post Date:start`: `<YYYY-MM-DD>T17:00:00.000Z`, and `date:Post Date:is_datetime`: 1.
   - `Post Channels`: `["Video", "Forum", "Discord", "The Graph X", "Telegram", "Reddit"]`.
   - `Content Status`: `⚠️ BK to Review`. `Design Status`: `✅ Completed` (the GOH image).
   - Leave `Content DRI` and `Content Doc` as the template sets them.
3. **Wait for the template.** The template applies after the page is created. Fetch the page
   until its checklist (GOH Content Prep, GOH Reminder, Post-GOH Posts) is there. Do not
   write content before that, or the template content can land in the wrong place.
4. **Append the posts** with `notion-update-page` `insert_content` at the end: a `---`
   divider, then one heading per channel in this order: YouTube (title and description),
   Discord, X, Telegram, Reddit. Put each post body in a code block so it copies cleanly.
   Name the image file above the YouTube, X, Telegram, and Reddit blocks.
   Then add links to the image and forum summary paths in the repo. Do not tick any
   checklist items. The user ticks them as they post.
5. Give the user the page link.

### B7. Final check
Before you finish, check every Phase B file:
- `grep -nE "—|–"` across the new `.md` files returns nothing.
- The GOH number and date match in the thumbnail, every file title, and the Notion entry.
- Every fact traces back to the deck, the transcript, the user, or a verified source.
- The X post is under 280 characters, and the Telegram post is under 1,024.
- The X, Telegram, and Reddit posts each name the B2 image.
- The only open placeholders are `[YOUTUBE LINK]` and `[FORUM LINK]`, and they are listed for the user.
Then send the thumbnail and list the saved files.

---

## Style and content rules (enforced on every file)
- Deck: Poppins everywhere; **no italics**; dark Graph-brand palette (`references/design-spec.md`).
- Follow `STYLE.md`: no em dashes, no AI tells; capitalize Indexer, Delegator, Curator,
  Fisherman; always "The Graph" and "The Graph Network"; product names Subgraphs, Substreams,
  Token API, Amp, Tycho, Horizon.
- Never fabricate statistics or chain support. Verify against `networks-registry/` and the
  source docs. Never invent product features.
- Keep the deck tight: one idea per card, short bodies, plenty of dark space. The forum
  summary is the place for depth.

## Output
In `drafts/graph-office-hours/<YYYY-MM-DD>/`:
- Phase A: `GOH <Mon D YYYY>.pptx`, `GOH <Mon D YYYY>.config.js`,
  `GOH <Mon D YYYY> - discord-announcement.md`.
- Phase B: `graph-office-hours-<MMDDYY>.png`, `GOH <Mon D YYYY> - youtube.md`,
  `GOH <Mon D YYYY> - forum-summary.md`, `GOH <Mon D YYYY> - posts.md`.
- In Notion: one Content Calendar entry for the call, made from "📢 GOH Posts @Today". Append
  the posts to it.
