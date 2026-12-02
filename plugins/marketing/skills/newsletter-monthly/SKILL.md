---
name: newsletter-monthly
description: >
  Produce The Graph's "{Month Year} in Review" package for the month that just ended: a GOH
  content inventory, the blog post, the email newsletter, and the channel copy (Graph Forum,
  X article plus amplifier posts, Discord, Reddit, Telegram, LinkedIn). Sources are the
  weekly Graph Office Hours folders, the repo-tracker digests, the Notion Content Tracker,
  and thegraph.com/blog, with chain support checked against the networks registry. Use when
  the user says "/newsletter-monthly", "November in Review", "write the monthly recap", "the
  month in review", "monthly newsletter", or "recap last month on The Graph". For a quarter,
  use /newsletter-quarterly. For a single launch, use /gtm-blog and /gtm-socials.
---

# /newsletter-monthly: {Month Year} in Review

One month, four files, one set of facts. The blog is the canonical text. The newsletter and
the channel copy are cut from it, so a fact changes in one place and flows to the rest.

This is the monthly sibling of `/newsletter-quarterly`. It shares that skill's sourcing
discipline (read `../newsletter-quarterly/references/verification.md` too), but the window is
one calendar month and the main source is Graph Office Hours, not the whole repo.

Published examples to match:
- Blog: https://thegraph.com/blog/october-2026-in-review/
- Drafts: `drafts/newsletters-monthly/october-2026-{goh-inventory,blog,newsletter,socials}.md`

## When to use
- The user asks for a month's recap, newsletter, or "in Review" post.
- Run it in the first days of the following month, after the last GOH of the month.

## When NOT to use
- A quarter → `/newsletter-quarterly`. A single launch → `/gtm-blog`, `/gtm-socials`.
- The weekly GOH assets themselves → `/goh`.

---

## Step 0: Pin the window and the slug

1. **Month** = the calendar month the user names, or the month that just ended.
   Slug: `<month>-<year>` in lowercase (`november-2026`). Title: `November 2026 in Review`.
2. **GOH calls in scope** = every Tuesday folder in `drafts/graph-office-hours/` dated inside
   the month. A call on the 1st of the next month is out of scope, but its deck often recaps
   the last days of the month: read it for facts dated inside the window, and nothing else.
3. **Read the previous month's blog** (live URL, or `drafts/newsletters-monthly/`). Note what
   it already covered and what it promised under "What to watch next". Every promised item
   gets either an update in this issue or an explicit line in the open items.
4. Tell the user the window, the GOH numbers in scope, and the previous issue you read.
   Then proceed without waiting unless something is ambiguous.

## Step 1: Build the GOH inventory first

Read `references/sources.md` for paths and commands. For each GOH folder in the window:

- `GOH <Mon D YYYY> - forum-summary.md`: the fullest text version of the call. Main source.
- `GOH <Mon D YYYY> - posts.md` and `- youtube.md`: what actually went out, the GOH number,
  and the YouTube link (replace any `[YOUTUBE LINK]` placeholder from the live channel or ask).
- `GOH <Mon D YYYY>.pdf` or `.pptx`: slide text and speaker notes, for anything the summary
  dropped. Use the pptx skill or `pdftotext` to extract.
- `repo-updates-*.md` and `adjacent-ecosystems-*.md`: the release and upstream slides.

Write `drafts/newsletters-monthly/<slug>-goh-inventory.md` in the October inventory's shape:
a call table (number, date, recording), then items **by topic, not by week**, each tagged
with the calls where it appeared (`[Nov 10, 17]`). When a figure changes across weeks,
keep the latest figure and note the earlier one.

## Step 2: Fill the gaps from the other three sources

- **thegraph.com/blog**: list every post published in the month. Open each one to confirm
  its published date and live URL. Each post is either a section's "Read more" link or its
  own item. Firecrawl `firecrawl_scrape` with `formats: ["links"]` on the index, then scrape
  each candidate.
- **Notion Content Tracker** (data source `collection://<XCAL_ANALYTICS_DATA_SOURCE_ID>`,
  schema in `../../references/content-tracker.md`): query rows with `Post Date` inside the
  month and `Content Status` = `🚢 Shipped` (also look at `📅 Scheduled` rows dated in the
  past, which often shipped without a status update). This catches launches, co-marketing
  posts, X articles and announcements that never reached a GOH slide.
- **`crons/repo-tracker/`**: read the `weekly-*.md` digests for the month first, then the
  daily `YYYY-MM-DD.md` files only for releases the weeklies and GOH decks missed. Expect
  heavy overlap with GOH "Repo updates" slides; GOH wins on framing, the tracker wins on
  version numbers and release links. Competitor rows never go into the recap.

Add anything new to the inventory with its source. Mark items that appear in only one
source so the reviewer knows which are thinly sourced.

## Step 3: Pick the story and the sections

Write one sentence for the month's arc ("October was the month the Q3 plan started to show
results on The Graph Network"). Every section should support it. Then choose 5 to 8
numbered sections from the inventory, ordered by impact on data consumers and Indexers, not
by date. `references/structure.md` lists the recurring sections and their order.

Leave out: prep work presented as a launch, competitor activity, single-call asides with no
follow-up, and anything the Foundation has said it is not ready to market. Park each cut
item in the inventory's "Not in the recap" list with the reason.

## Step 4: Draft the blog

`drafts/newsletters-monthly/<slug>-blog.md`, in the shape in `references/structure.md`:
the metadata header (title `{Month Year} in Review`, subtitle, SEO fields, suggested URL
`/blog/<slug>-in-review`), the three-paragraph intro, numbered sections each ending with
"Read more:" links, the GOH recordings section, "What to watch next", and the approved
boilerplate from `strategy/pillars.md`. Mark every unresolved fact inline as `[[O-##]]` and
list them at the end.

Style is enforced by `STYLE.md` and the repo CLAUDE.md. For this format specifically:
- Third person. No "we" or "our" outside GOH channel posts that already use it.
- No em dashes. No `$` on GRT, no price framing. `$0.01 in USDC` per query is a cost, fine.
- Specific past dates are fine in the blog and forum post (Indexers act on them). The email,
  X, LinkedIn and Telegram copy drops day-level dates. Never put a date on future work.
- Chain support claims cite `networks-registry/registry/<namespace>/<chain>.json`.
- Figures carry their as-of date and source. Copy figures from the source doc verbatim; a
  rounded or recomputed number is a new claim.

Run the `anti-ai-writing` skill over the draft before moving on.

## Step 5: Cut the newsletter and the channel copy from the blog

Only after the blog draft is complete. Same facts, same section order.

- `<slug>-newsletter.md`: email version with subject line, preview text, a highlights
  list, and the community updates. Review block at the top (Settled / Still open).
- `<slug>-socials.md`: a header block (source, schedule, arc, voice, tagging, `{{blog}}`,
  `{{forum}}`, `{{utm}}` placeholders, open items), then Forum, X article, X amplifier
  posts with character counts, Discord, Reddit, Telegram, LinkedIn. Shapes and lengths are
  in `references/structure.md`. Tagging comes from `strategy/channels.md`; only tag handles
  that are verified there.

Use `{{utm}}` placeholders with campaign slug `<slug>-recap` and hand off to `/gtm-utmlinks`.
Never copy a tracking link forward from last month.

## Step 6: Review block, then stop

Report back with:
1. The four file paths (send them to the user if the repo is not mounted).
2. The `[[O-##]]` open items, each with what is needed to close it.
3. Last month's "What to watch next" items and where each landed.
4. Gaps found as absences: a week with no GOH, a section that went quiet, a blog post that
   shipped with no GOH mention.

Offer next steps, but do not take them without a yes: `/design:blog-header` for the three
header images (`thegraph-<slug>-in-review-*`), `/gtm-schedule` to log the blog, newsletter
and each channel post in the Notion Content Tracker as `⚠️ BK to Review`, and `/gtm-utmlinks`.

## Guardrails
- Every fact traces to a GOH file, a live blog post, a Notion row, a release page, or the
  registry. If it does not, it goes in the open items, not the copy.
- Never fill a vague source phrase with an invented specific. Flag the gap.
- Nothing publishes from here. Posting, emailing and scheduling are human steps.
