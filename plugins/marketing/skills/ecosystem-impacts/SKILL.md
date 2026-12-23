---
name: ecosystem-impacts
description: >
  Track upstream changes that affect The Graph ecosystem and turn them into a dated news feed:
  chain upgrades and block-time changes (Ethereum Glamsterdam, Solana, Base, OP Stack, BNB
  Chain), application protocol migrations that break or fork Subgraphs (ENS v2, Aerodrome to
  Aero, Aave v4, Polymarket V2), and node or client releases Indexers must run (Nitro, op-reth,
  op-node, Geth, Erigon, Agave, Bor). Scopes every chain against the networks registry and
  ranks it with DefiLlama data, scores each item for Indexers, Subgraph developers, data
  consumers, and Substreams users, and writes a digest, a JSON item list, a living open-items
  ledger, and a ready-to-paste "Adjacent ecosystems" slide block for Graph Office Hours.
  Built to run Monday and Thursday as a scheduled task, or on demand. Use when the user says
  "/ecosystem-impacts", "adjacent ecosystems", "what changed upstream", "chain upgrade
  radar", "any hard forks coming", "client releases this week", "protocol migrations",
  "what do Indexers need to know", or asks for the GOH adjacent-ecosystems slide. NOT for
  The Graph's own releases (that is /repo-digest) or for marketing to one chain
  (/comarketing-chain-update).
version: 0.1.0
---

# /ecosystem-impacts: the upstream news feed

The Graph indexes other people's chains and other people's contracts. When those change,
Indexers need more disk or a new client, Subgraphs point at dead contracts, and Firehose needs
new block types. This skill finds those changes early, scores them, and writes them to one
folder so each run builds on the last.

Three kinds of change matter:

1. **Chain upgrades.** Hard forks, block-time or gas-limit changes, new transaction types,
   history expiry. Example: a shorter block time means more blocks per day, so Indexers need
   more storage and Graph Node ingests faster.
2. **Protocol migrations.** An app moves to new contracts or a new data model. Example: ENS v1
   to ENSv2, or Aerodrome liquidity moving to a new protocol. Existing Subgraphs keep indexing
   the old contracts.
3. **Nodes and clients.** Releases of the software Indexers run: `OffchainLabs/nitro`,
   `op-reth`, `op-node`, Geth, Erigon, Agave, Bor, and others. Some are mandatory before a fork.

## Cadence and window

- **Monday run:** covers Thursday to Monday. Its GOH slide block feeds Tuesday's Graph Office
  Hours (`/goh` Phase A).
- **Thursday run:** covers Monday to Thursday. Mid-week alerts and content leads.
- **On demand:** covers everything since the last run in `crons/ecosystem-impacts/state.json`.
  The user can pass a window ("since Nov 1") or a focus ("just Solana", "just protocols").

## Where everything is saved

One folder, every run: `crons/ecosystem-impacts/`

| File | Written by | What it is |
| --- | --- | --- |
| `YYYY-MM-DD.md` | You | The digest (template in `references/output-template.md`) |
| `YYYY-MM-DD.json` | You | One object per item, for downstream agents |
| `open-items.md` | You | The living ledger. Read first, rewrite last |
| `chain-priority.md` / `.json` | `scripts/chain_priority.py` | Supported chains ranked into tiers A, B, C |
| `releases-YYYY-MM-DD.json` | `scripts/scan_releases.py` | Client and registry releases since the last run |
| `state.json` | `scripts/scan_releases.py` | Last run date and run history |

Never write output anywhere else. When the run is interactive and the user asks for the GOH
slide, also copy the slide block into that week's `drafts/graph-office-hours/<date>/` folder as
`adjacent-ecosystems-<YYYY-MM-DD>.md`.

## References

All skill files live in the graph-gtm-kit repo at `skills/plugins/marketing/skills/ecosystem-impacts/`
(`references/` and `scripts/` below are relative to that folder).

- `references/watchlist.yml`: client repos per chain, upgrade-schedule pages, protocols to
  watch, news outlets, Discord channels. Edit this to add or drop sources.
- `references/impact-rubric.md`: categories, audiences, effects, severity (P0 to FYI),
  opportunity tags, and verification rules. Apply it to every item.
- `references/output-template.md`: the digest, JSON, and ledger formats.
- Repo: `STYLE.md` and `GLOSSARY.md` (all prose), `strategy/roadmap.md`,
  `crons/repo-tracker/` and `tracker/digests/latest.json` (Graph-side readiness),
  `data/defi-llama/` (chain and protocol rankings).

## Steps

Run from the graph-gtm-kit repo root. In a session linked to the user's computer, run the
scripts with `device_bash` in `$HOME/mnt/graph-gtm-kit`; the files land in the user's repo.

### 1. Load memory

Read `crons/ecosystem-impacts/open-items.md` and the newest `YYYY-MM-DD.md` in that folder.
These are the items you must re-check this run. If the folder is empty, this is the first run:
use a 7-day window and start the ledger.

### 2. Rank the chains

```bash
python3 skills/plugins/marketing/skills/ecosystem-impacts/scripts/chain_priority.py \
  --out crons/ecosystem-impacts/chain-priority.md --json crons/ecosystem-impacts/chain-priority.json
```

The script reads the live published registry (the `context/networks-registry` submodule is
often months stale) and the newest `data/defi-llama/*/defillama-chains.csv`. Only chains with a
live product count. Read the tier table: it decides how deep to go per chain.

- **Tier A:** check every upgrade page in `watchlist.yml` and every client release.
- **Tier B:** check for hard forks, mandatory releases, and block-time changes.
- **Tier C:** hard forks and support changes only.

If the script reports "No DefiLlama match" for a chain that matters, add an alias in the script.
If the DefiLlama export is older than 60 days, say so in the digest header and suggest a refresh.

### 3. Scan client and registry releases

```bash
python3 skills/plugins/marketing/skills/ecosystem-impacts/scripts/scan_releases.py \
  --out-dir crons/ecosystem-impacts
```

This reads `watchlist.yml`, skips repos whose chains have no live product, and flags release
notes for `hard-fork`, `mandatory`, `breaking`, `storage`, `rpc`, `security`, and `block-time`.
The flags are a keyword filter and over-match: open the release (the `url` field) for every
Tier A or B release flagged `hard-fork` or `mandatory`, and read what the notes say. A release
that only "supports" a fork is not the fork; find the fork's activation time.

Without a GitHub token the API allows 60 calls an hour, which covers one run. If it rate-limits,
say which repos were not checked.

### 4. Check Graph-side readiness

Read the newest `crons/repo-tracker/weekly-*.md` and daily digests since the last run (or
`tracker/digests/latest.json`). Note any `firehose-ethereum`, `firehose-solana`,
`firehose-core`, `graph-node`, or `launchpad-charts` change that adds support for an upstream
upgrade. If the newest local digest is older than the last run (the repo was not pulled), read
those repos' GitHub releases directly instead. This is the "Graph-side readiness" line for each
chain item. Do not re-summarize The
Graph's own releases here; that belongs to `/repo-digest`.

### 5. Research chain upgrades

For each Tier A chain, open its `upgrade_trackers` pages. For Tier B and C, search
`<chain> hard fork`, `<chain> network upgrade`, `<chain> mainnet upgrade <month year>`. Re-check
every open chain item in the ledger. For each upgrade, record: name, testnet and mainnet dates
(UTC, plus source), the EIPs or SIMDs that change block time, gas limit, transaction types,
history, or RPCs, and whether a client upgrade is mandatory.

Use WebSearch and WebFetch. Firecrawl tools (if connected) help with JS-heavy docs pages. When
a date only appears in news coverage, mark it "reported, not confirmed".

### 6. Research protocol migrations

1. Start from `protocols` in `watchlist.yml` and re-check open protocol items in the ledger.
2. Find what consumers actually query. Use the DefiLlama protocol CSVs in `data/defi-llama/`
   (DEX volume, lending, liquid staking) to rank protocols. With the subgraph MCP, call
   `search_subgraphs_by_keyword` for each protocol, and `get_top_subgraph_deployments` with a
   protocol's main contract address and chain to find the Subgraphs that index it.
3. Search news and governance forums for `<protocol> migration`, `<protocol> v2|v3|v4`,
   `sunset`, `deprecate`, `new contracts`, `liquidity migration`, for the run window.
4. For each migration, name the affected Subgraphs and pull `get_deployment_30day_query_counts`.
   If every count comes back 0, treat the tool as unavailable: name the Subgraphs without counts
   and say so in the digest header. Never report "0 queries" from an all-zero response.
5. A protocol team that must rebuild its data is a `lead`. Say so in Opportunities.

### 7. Sweep news and community

Search each outlet in `news` for the window using "upgrade", "hard fork", "migration",
"mainnet", "exploit" (an exploit often pauses or redeploys contracts). Discord announcement
channels in `community` need a signed-in session: if the built-in browser is available and
signed in, read them; otherwise rely on the mirrored X, forum, or docs post and mark Discord-only
items unverified. Never ask the user for Discord credentials.

### 8. Score and write

Apply `references/impact-rubric.md` to every item. Then write, in this order:

1. `crons/ecosystem-impacts/YYYY-MM-DD.md` from the digest template.
2. `crons/ecosystem-impacts/YYYY-MM-DD.json` with every item, including FYI.
3. `crons/ecosystem-impacts/open-items.md`: update status, date, and last-checked for every
   open item; add new P0 to P2 items; close items that shipped, were cancelled, or had no news
   for 6 weeks.
4. Record the run:
   ```bash
   python3 skills/plugins/marketing/skills/ecosystem-impacts/scripts/scan_releases.py \
     --out-dir crons/ecosystem-impacts --mark-run
   ```

Writing rules: follow `STYLE.md` (no em dashes, short sentences, active voice, capitalized
Indexer, Subgraphs, Substreams). Every date, block time, and figure needs a source opened in
this run. Never fabricate a specific to fill a gap; write "not stated" and flag it. Chain
support comes only from the registry.

### 9. Deliver

- **Interactive:** reply with the Alerts (or "no P0 items"), the top 3 Scheduled items, and the
  number of new opportunities. Point to the digest path. Offer one next step: drop the slide
  block into this week's GOH deck (`/goh`), draft an Indexer heads-up, or route a lead to
  `/bd-call-prep`.
- **Scheduled (unattended):** do not ask questions. Put any assumption in the digest header.
  Send one `SendUserMessage` with the Alerts and the digest path. If there is a P0 item and a
  push tool is available, send one short push notification naming it.

## Using the output elsewhere

- **`/goh`:** the Monday digest's "GOH slide: Adjacent ecosystems" block maps to the deck's
  Adjacent ecosystems slide (Scheduled on the left, Watch list on the right, speaker notes).
- **`/weekly-socials` and `/gtm-brief`:** items tagged `content`.
- **`/bd-call-prep` and lead-generation agents:** items tagged `lead`, read from the JSON.
- **`/comarketing-chain-update`:** items tagged `partner`.
- **Indexer Office Hours and Discord #indexers:** items tagged `indexer-comms`.

## When NOT to use

- The Graph's own releases (Graph Node, Substreams, gateway): `/repo-digest`.
- A new chain integration announcement: `/comarketing-chain`.
- A marketing push to one chain's developers: `/comarketing-chain-update`.
