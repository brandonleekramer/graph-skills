# Sources for a monthly recap

Paths are relative to the `graph-gtm-kit` repo root.

## 1. Graph Office Hours (primary)

`drafts/graph-office-hours/YYYY-MM-DD/`, one folder per Tuesday call.

| File | Use |
|---|---|
| `GOH <Mon D YYYY> - forum-summary.md` | Fullest written account of the call. Start here. |
| `GOH <Mon D YYYY> - posts.md` | Discord, X, Telegram, Reddit copy that went out. Confirms what was public. |
| `GOH <Mon D YYYY> - youtube.md` | GOH number, title, description, chapter list. |
| `GOH <Mon D YYYY> - discord-announcement.md` | Pre-call agenda. Lowest priority. |
| `GOH <Mon D YYYY>.pdf` / `.pptx` | Slide text and speaker notes. Extract with `pdftotext -layout` or the pptx skill. |
| `repo-updates-YYYY-MM-DD.md` | Release slide source for that week. |
| `adjacent-ecosystems-YYYY-MM-DD.md` | Upstream chain upgrades (from `/ecosystem-impacts`). |

Ignore `.mkv`, `.mp4`, `.mov` and thumbnails. File names vary slightly week to week
(for example `GOH_Dec_1_2026.pptx`), so glob rather than hardcode.

List the month's folders:

```bash
ls -d drafts/graph-office-hours/2026-11-*/
```

Recording links: the summaries often carry `[YOUTUBE LINK]` placeholders because they were
written before upload. Get the real link from the `/goh` log in the Notion Content Tracker,
the YouTube channel, or ask the user. Never guess a video ID.

## 2. thegraph.com/blog

- Index: https://thegraph.com/blog/ (scrape with `formats: ["links"]`).
- Open each candidate post and read its "Published" date at the foot of the page. The index
  is not sorted strictly by date, and a post dated on the 1st of the next month belongs to
  the next issue unless the user says otherwise.
- Record the live URL from the index, not from a draft. Slugs change at publish time.

## 3. Notion Content Tracker

- Page: https://app.notion.com/p/thegraphfoundation/The-Graph-Content-Tracker-280b6eecd57980c198b1ce9420ca560b
- Inline database "The Graph Marketing Calendar":
  `collection://<XCAL_ANALYTICS_DATA_SOURCE_ID>`. Schema and status values:
  `skills/plugins/marketing/references/content-tracker.md`.
- Workspace must be `thegraphfoundation`, or queries return 404.
- Query: `Post Date` within the month. Keep `🚢 Shipped`, plus past-dated `📅 Scheduled` and
  `✅ Ready to Post` rows (confirm those went out before using them). Read `Content Doc` for
  the source draft.

## 4. Repo tracker

`crons/repo-tracker/`:
- `weekly-YYYY-MM-DD.md`: weekly roll-ups with Subgraphs, Firehose/Substreams and
  Competitors tables. Read every weekly that overlaps the month.
- `YYYY-MM-DD.md`: daily digests with full release notes. Use only to fill gaps.
- Topic files such as `substreams-YYYY-MM-DD.md` for one-off deep dives.

Overlap with GOH "Repo updates" slides is expected. Use the tracker for exact version
numbers and release URLs. Drop the Competitors section entirely.

## 5. Verification sources

- Chain support: `networks-registry/registry/<namespace>/<chain>.json`, `services` field.
- Products and claims: `llms.txt`, `strategy/products.md` (per-product do-not-claim lists).
- Boilerplate: `strategy/pillars.md`. Handles: `strategy/channels.md`. Voice: `STYLE.md`.
