# Output templates

All files go to `crons/ecosystem-impacts/`. Dates are the run date (`YYYY-MM-DD`).

## 1. The digest: `crons/ecosystem-impacts/YYYY-MM-DD.md`

```markdown
# Ecosystem impacts: <Mon D> to <Mon D, YYYY>

Run <Mon|Thu> <Mon D, YYYY>. Window: since the last run on <date>. Registry v<x.y.z>.
<One line on any assumption made in an unattended run, or on sources that could not be read.>

## Alerts
<Only P0 items. One short paragraph each: what, when (UTC), which chains, who must do what.
If none: "No P0 items this run.">

## Scheduled
| Date (UTC) | Item | Chains (tier) | Category | Audience | Severity | What changes |
| --- | --- | --- | --- | --- | --- | --- |

## Watch list
| Item | Status | Chains (tier) | Category | Audience | Last change |
| --- | --- | --- | --- | --- | --- |

## Chain upgrades
### <Upgrade name> (<chain>)
- **What:** <one or two sentences, from the source>
- **When:** <date and time UTC, or "no confirmed date", plus the source>
- **Impact:** <effect from impact-rubric.md; include numbers only if the source states them>
- **Graph-side readiness:** <Firehose / Graph Node support status from crons/repo-tracker/, or "not seen yet">
- **Source:** <links>

## Protocol migrations
### <Protocol>: <old> to <new>
- **What changes for Subgraphs:** <new contracts, schema, start block>
- **Affected Subgraphs:** <names or deployment IDs from the subgraph MCP, plus 30-day query counts if pulled>
- **When:** ...
- **Source:** ...

## Nodes and clients
| Client | Release | Date | Chains (tier) | Flags | Required? | Notes |
| --- | --- | --- | --- | --- | --- | --- |
<Only releases that matter: mandatory, hard-fork support, storage or RPC changes, security.
Routine patches go in the appendix.>

## Networks registry
<Releases since the last run and what changed: new networks, products added or removed.>

## Opportunities
| Tag | Item | Suggested asset | Route to |
| --- | --- | --- | --- |
<content / lead / docs / indexer-comms / partner. Name the asset and the skill to hand it to.>

## GOH slide: Adjacent ecosystems
**Scheduled** (max 5, soonest first)
- `<Mon D> · <Item>`: <one line, max 110 characters>

**Watch list** (max 3)
- `<Item> · <status>`: <one line, max 110 characters>

**Speaker notes**
<One paragraph with dates, sources, and caveats, in the style of the Nov 17 deck notes.>

## Appendix: routine releases
<Table of FYI client releases.>

## Sources
<Every link opened in this run, grouped by section.>
```

## 2. Machine-readable items: `crons/ecosystem-impacts/YYYY-MM-DD.json`

One object per item, for downstream agents (lead generation, `/weekly-socials`, `/goh`):

```json
{
  "run": "2026-11-23",
  "registry_version": "0.8.17",
  "items": [
    {
      "id": "eth-glamsterdam",
      "title": "Ethereum Glamsterdam",
      "category": "chain",
      "chains": ["mainnet"],
      "tier": "A",
      "audiences": ["IDX", "SS"],
      "effect": "mandatory upgrade",
      "severity": "P2",
      "status": "scheduled | watch | shipped | cancelled",
      "date_utc": null,
      "date_confidence": "confirmed | target | none",
      "summary": "One sentence.",
      "opportunities": [{"tag": "content", "asset": "Explainer", "route": "/gtm-brief"}],
      "sources": ["https://..."],
      "first_seen": "2026-11-17",
      "last_checked": "2026-11-23"
    }
  ]
}
```

## 3. The living ledger: `crons/ecosystem-impacts/open-items.md`

The carry-forward list. Every run reads it first, re-checks each open item, and rewrites it.

```markdown
# Open items

Last updated <date>. Items move to "Closed" when they ship, are cancelled, or go 6 weeks
with no news.

| ID | Item | Status | Date (UTC) | Chains | Severity | First seen | Last checked | Last change |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |

## Closed (last 30 days)
| ID | Item | Outcome | Closed |
| --- | --- | --- | --- |
```
