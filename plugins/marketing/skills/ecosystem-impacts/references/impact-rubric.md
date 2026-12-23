# Impact rubric

Use this to decide whether an upstream change belongs in the digest, who it hits, and how
loud to be about it. Every item in the digest gets one **category**, one or more
**audiences**, one **effect**, a **severity**, and (when there is one) an **opportunity**.

## Categories

| Code | Category | Examples |
| --- | --- | --- |
| `chain` | Chain protocol upgrade or hard fork | Ethereum Glamsterdam, Solana Alpenglow, a Base or OP Stack network upgrade, BNB Chain Jenner, a Polygon fork |
| `protocol` | Application protocol migration | ENS v1 to ENSv2, Aerodrome to Aero, Aave v3 to v4, Polymarket V1 to V2, a Uniswap deployment on a new chain |
| `client` | Node or client release | `OffchainLabs/nitro`, `op-reth`, `op-node`, Geth, Erigon, Agave, Firedancer, Bor |
| `registry` | The Graph networks registry change | New network, product added or removed, Studio indexing stopped, rewards changed |
| `graph` | Graph-side readiness | Firehose, Graph Node, or launchpad support for an upstream change (from `crons/repo-tracker/`) |

## Audiences

| Code | Who | What they care about |
| --- | --- | --- |
| `IDX` | Indexers (infra) | Disk, bandwidth, CPU, mandatory upgrade deadlines, archive/trace RPC requirements, resync risk |
| `SG` | Subgraph developers | Contract addresses, ABIs, events, start blocks, new data sources, `graft` and redeploy needs |
| `DC` | Data consumers (apps querying Subgraphs) | Stale or split data, a new Subgraph to point at, a schema change, downtime around a fork |
| `SS` | Substreams and Firehose users | New block or transaction types, decoder changes, `firstStreamableBlock`, provider support |
| `TAPI` | Token API users | Token, DEX, or NFT coverage on the chain |

## Effects (pick the main one)

| Effect | What to check | Typical audience |
| --- | --- | --- |
| **Block time or throughput** | Shorter slots or blocks, higher gas limit, sub-second blocks. More blocks per day means faster chain-head growth, more Graph Node block ingestion, and more Firehose merged-blocks storage. State the old and new values when the source gives them | IDX, SS |
| **State or history growth** | Blob count increases, history expiry (EIP-4444 style), state-expiry, database format changes, required resync | IDX |
| **Mandatory upgrade** | A fork date or activation timestamp after which old clients stop following the chain | IDX |
| **New transaction or block type** | A new EIP or SIMD that changes what a block contains (account abstraction tx types, post-exec txs, new reward types) | SS, IDX (Firehose), SG (if events change) |
| **RPC change** | `debug_trace*`, `trace_*`, `eth_getLogs` limits, removed endpoints, new required flags. Graph Node depends on these | IDX |
| **Contract migration** | New contract addresses, a new factory, liquidity moved, old contracts paused. The old Subgraph keeps indexing a dead contract | SG, DC |
| **Schema or data-model change** | Same contracts, different events or semantics (a token rebrand, decimals, a fee-model change) | SG, DC |
| **Supply or balance event** | A recovery fork or admin action that changes balances with no transfer event. Balance Subgraphs need a manual fix | SG, DC, TAPI |
| **Support change** | A product added or removed for the chain in the registry | all |

## Severity

Score from the chain tier in `crons/ecosystem-impacts/chain-priority.md` and the time to impact.

| Severity | Rule |
| --- | --- |
| **P0: act now** | Mandatory or breaking, Tier A chain, impact within 14 days. Or a protocol migration on a top-queried Subgraph that is already live |
| **P1: this cycle** | Mandatory or breaking on a Tier B chain within 14 days, or Tier A within 15 to 45 days. Or a protocol migration announced with a date |
| **P2: watch** | Announced, no date yet, or a testnet date only. Optional client releases with notable performance or storage changes on Tier A |
| **FYI** | Routine patch releases, Tier C chains with no fork, rumors with one weak source |

Drop FYI items from the GOH slide block. Keep them in the digest's appendix table only.

## Opportunities

Tag an item when it can turn into work beyond the slide. Name the asset, not a vague idea.

| Tag | When | Example output |
| --- | --- | --- |
| `content` | The change is a story developers will search for | "What Glamsterdam means for your Subgraph" explainer; an X post when Firehose ships support |
| `lead` | A protocol or chain team must rebuild or re-index data | A protocol migrating contracts needs a new Subgraph or Substreams package: route to `/bd-call-prep` |
| `docs` | Our docs or the registry will be wrong after the change | A Supported Networks page, an Indexer guide, a chain's archive-node requirements |
| `indexer-comms` | Indexers need a heads-up | A Discord #indexers post or an Indexer Office Hours slide |
| `partner` | Co-marketing angle with the chain or protocol | Hand to `/comarketing-chain-update` |

## Verification rules

- **Dates:** use the project's own docs, governance post, or release notes. News coverage is
  a lead, not a source. When sources disagree, give both and say "no confirmed date".
- **Chain support:** only from the networks registry (live JSON first, the submodule second).
  Never infer support from a news article or a client repo.
- **Numbers:** quote block times, storage figures, and TVL only from a source you opened in
  this run. If the figure is missing, write "not stated" and flag it. Never estimate a
  storage increase.
- **Discord-only news:** say where it came from. If you could not read the channel, say the
  item is unverified.
