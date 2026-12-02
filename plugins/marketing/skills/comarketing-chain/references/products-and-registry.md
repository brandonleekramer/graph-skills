# Products, Registry Fields & Messaging Reference

Load this when you need the exact registry fields, product definitions, or canonical
advantage messaging for a chain co-marketing brief. Keeps the SKILL.md body lean.

## The Graph products a chain can be enabled for

The canonical set to ask about is **Subgraphs** and **Substreams**. Both may apply.

- **Subgraphs** — open APIs that index and organize blockchain data so dapps and
  analytics can query it with GraphQL, without running custom indexing infrastructure.
  This is the primary "you can now build on <chain> and get its data easily" story.
- **Substreams** — a high-throughput streaming engine for extracting and transforming
  blockchain data in parallel; strong for real-time pipelines, large backfills, and
  data-engineering use cases. Skews to a more technical audience than subgraphs.

Adjacent products the user might mention (capture if they do, but not the default set):

- **Firehose** — the low-level, high-performance block extraction layer substreams and
  fast subgraph syncing are built on.
- **Token API / RPC** — higher-level data products; note them if the user says the
  integration enables them, but confirm against current docs since coverage varies.

## networks-registry lookup

Repo: `github.com/graphprotocol/networks-registry`

- Per-chain definitions live at `registry/<chain-id>.json` on `main` (filename matches
  the chain id, e.g. `arbitrum-one.json`, `mainnet.json`).
- A combined registry is published per release as `TheGraphNetworksRegistry.json`.
- Look up the chain by `id`, `shortName`, `fullName`, or `aliases`.

The **`services` object** on a network entry is the source of truth for what's supported.
Keys map to products:

| registry key | means |
|---|---|
| `subgraphs` | Studio support for subgraphs on this chain |
| `sps` | Legacy key. Substreams-powered Subgraphs are no longer supported; ignore it |
| `substreams` | Substreams support / endpoints |
| `firehose` | Firehose support / endpoints |

If a product the user claims is being announced is absent from `services`, flag it — the
integration may be in progress and not yet live. Cross-check
`thegraph.com/docs/en/supported-networks/` for the human-facing listing.

## Canonical advantages to adapt (make them chain-specific)

Don't paste these verbatim — they're raw material. Pick the ones that fit the chain's
ecosystem and make them concrete (name the actual dapps / data / use cases on that chain).

- **No infrastructure to run.** Developers get the chain's data through open APIs instead
  of running and maintaining their own indexers, archive nodes, or RPC-scraping scripts.
- **Fast, reliable queries.** Powering dapp frontends, dashboards, and analytics with
  performant GraphQL instead of brittle custom backends.
- **Real-time + historical at scale (substreams).** Stream new blocks as they land and
  backfill full history quickly for data-heavy or analytics use cases.
- **Off brittle custom indexers.** A maintained, standard path replaces one-off indexing
  code that breaks on reorgs and schema changes.
- **Ecosystem gravity.** Joining thousands of existing subgraphs, tooling, and a developer
  community — the chain's data becomes reachable by tools developers already use.
- **Faster time-to-first-integration.** For a chain, easy indexing lowers the barrier for
  teams choosing where to build; "the data layer is already here" is an ecosystem selling
  point, not just a Graph one.

## The Graph's core announcement channels

Default channel set (v1): **X/Twitter, LinkedIn, Discord, Reddit.** Farcaster and others
are deferred. When recommending, weigh the chain's own community footprint and the
product's audience (substreams → more technical) rather than defaulting to all four.

## Common integration teams / ecosystem partners

Chain integrations are typically built with one of The Graph's core developer teams or
ecosystem partners. Identify which, so they can be credited/tagged and their own post
amplified: **Edge & Node, StreamingFast, Pinax, Semiotic, GraphOps.** Ask if unclear.
