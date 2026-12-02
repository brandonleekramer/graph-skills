# Reference — Notion Content Tracker

The **Notion Content Tracker** is one of the two canonical systems of record for this
workflow (the other is the local `graph-gtm-kit` repo for brand assets + docs). Every
scheduled or shipped piece of content gets one row here.

- **Database:** The Graph Content Tracker
- **Workspace:** `thegraphfoundation` (NOT the personal `bk` workspace). The Notion connector must be authorized for this workspace or every create/query returns a 404.
- **URL:** https://app.notion.com/p/thegraphfoundation/<XCAL_ANALYTICS_DB_ID>
- **Database ID:** `<CONTENT_CALENDAR_DB_ID>`
- **Data source (for create/update/query via the Notion MCP):** `collection://<XCAL_ANALYTICS_DATA_SOURCE_ID>`
- **Deprecated:** the old database `<MARKETING_TRACKER_PAGE_ID>` (data source `collection://<MARKETING_DATA_SOURCE_ID_B>`) is renamed **[OLD] The Graph Content Tracker** and must not be written to.

## Property schema

| Property | Type | Notes |
|---|---|---|
| `Name` | title | Content title. Convention: `<Product> — <hook>` (e.g. "Horizon — one-command data services"). |
| `Content DRI` | person | Directly responsible individual. Default: BK. |
| `Post Date` | date | Scheduled publish date/time (America/New_York). |
| `Post Channels` | multi_select | Where it goes. Options: `The Graph X`, `X article`, `Graph Devs X`, `Discord`, `Telegram`, `Farcaster`, `Instagram`, `Reddit`, `Blog`, `Email`, `Announcement`, `Newsletter`, `LinkedIn`, `Forum`, `PR`, `Presentation/Pitch`, `Docs`, `Event`, `HOW3 Telegram`, `HOW3 Newsletter`, `Market Across`, `Drip`, `None`. |
| `Content Status` | select | Workflow state — see gate mapping below. |
| `Design Status` | select | `No Asset Needed`, `❌ Not Requested`, `📥 Requested`, `🎨 Using MidJourney`, `🎨 In Progress`, `♻️ Recycling`, `✅ Completed`. |
| `Design Deadline` | date | When artwork is needed by. |
| `Content Doc` | url | Link to the campaign folder / draft doc (e.g. the `drafts/<slug>/` file or a Google Doc). |
| `Analytics` | text | Post-publish metrics note (impressions, saves, engagement). Left blank at scheduling. |
| `Claude Chat` | url | Link back to the Claude/Cowork session that produced the piece. |
| `GTM/Event` | relation | Links to the GTM/Event data source (`collection://<GTM_EVENT_DATA_SOURCE_ID>`). |
| `Product` | rollup | Read-only. Do not set. |

There is **no `Display` property** on this database (the old one had it). The Calendar view shows every row; do not try to set `Display`.

## `Content Status` → review-gate mapping

The status field IS the review-gate system. Map workflow state to these exact options:

| Workflow moment | `Content Status` value |
|---|---|
| Just created / planning | `💡Idea/Planning` |
| Being drafted | `🚧 In Progress` |
| Waiting on BK sign-off (message, blog+plan, schedule) | `⚠️ BK to Review` |
| Waiting on brand/legal check | `⚠️ Legal to Review` |
| Needs artwork before it can ship | `🎨 Needs Designs` |
| Waiting on another post to go first | `🖇️ Post Dependency` |
| Approved, queued to publish | `✅ Ready to Post` |
| Booked on the calendar | `📅 Scheduled` |
| Published | `🚢 Shipped` |
| Parked | `👊 Holding` / `❌ Blocked` / `🗄️ Archived` |

New-database status options (differ from the old one): added `🎨 Needs Designs` and `🖇️ Post Dependency`; `⚠️ Elizabeth to Review` is no longer a select option (an Elizabeth view still filters on it, but do not set it).

## Writing to the tracker (Notion MCP)

Create a row with `mcp__Notion__notion-create-pages`, parent =
`collection://<XCAL_ANALYTICS_DATA_SOURCE_ID>`. Update status/dates with
`mcp__Notion__notion-update-page`. Query the calendar with
`mcp__Notion__notion-query-data-sources` against the same data source.
Never write to `Product` (rollup, read-only). Always leave a review gate in
`⚠️ … to Review` state for a human rather than jumping straight to `✅ Ready to Post`.

## Views (for reference / linking)
Calendar (by `Post Date`), All, BK, Elizabeth, Protocol, per-product (Subgraphs,
Substreams, Token API, Amp, Hypergraph), and Shipped.
