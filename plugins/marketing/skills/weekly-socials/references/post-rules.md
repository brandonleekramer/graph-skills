# post-rules.md — hard rules for @graphprotocol short-form

Read before drafting. Everything here is enforced; `scripts/x_analytics.py validate`
catches the mechanical half, and the rest needs judgement.

Sources, all repo-root relative: `STYLE.md` · `strategy/pillars.md` ·
`strategy/products.md` · `strategy/content-types.md` · `strategy/x-strategy.md` · `CLAUDE.md`

---

## 1. Never publish

| Rule | Why |
|:--|:--|
| **No price talk of any kind** | No GRT price, market cap, FDV, valuation, ICO comparison, returns, "undervalued," "buy the dip," "bullish." No `$` on GRT, ever. No "airdrop." Regulatory risk, and STYLE.md is explicit. |
| **No em dashes** | STYLE.md. Use commas, parentheses, or semicolons. |
| **No "we" or "our"** | The Graph is a protocol, not an entity with a first person. Second person is fine. Foundation blogs are the only exception, and those are not social posts. |
| **No 📈 📉 💰 🚀 🤑 🚨 👇** | STYLE.md. 📊 and 🌱 are the approved substitutes; ⬇️ or ⏬ replace 👇. |
| **No specific dates on unreleased anything** | STYLE.md. "In development, announced when available." Applies to other chains' upgrades too, since those slip. |
| **No "partnership"** | "Integrate with" or "collaborate with." Permissionless protocol; nobody can partner with it. |
| **No named-competitor performance comparisons** | Invites an unwinnable benchmark war. Publish methodology and let readers compare. |
| **No unverified statistics** | Two independent sources for anything external. Chain support verified against the registry, never asserted from memory. |
| **No non-English copy** | `@graphprotocol` publishes English only. Translations go to regional partners for their own channels. |
| **No unbridged posts** | Every non-announcement post says what The Graph does about the thing it raises (the Bridge Test, §5). A post that ends on the external fact is not finished. |
| **No untagged posts** | Every post carries `CT# · B# · N#` on its meta line. The validator fails a missing CT tag, and a trend-jack type (CT5/CT9/CT10/CT16) missing a Bridge tag. |

## 2. Retired or blocked topics

| Topic | Status |
|:--|:--|
| **Amp** | Retired from marketing. No posts, no mentions, no replacement. |
| **Token API** | Only as a proof point that Pinax builds it on Substreams. Never marketed on its own. |
| **networks-registry** | Internal chain-support tracking. Never a marketing asset and never cited in a post. For chain support, link `thegraph.com/docs/en/supported-networks/`. |
| **Substreams latency / throughput numbers** | Blocked until the benchmark publishes with its harness. products.md calls this the highest-risk item in the plan. |
| **Hosted Stores, `foundational-store`** | Not ready to market. Removed repo-wide. |
| **"Substreams-powered Subgraphs"** | Removed repo-wide 2026-07-28. |
| **Horizon data services** | Horizon itself is fine. Never claim a specific data service has launched on it. |
| **Subgraph MCP positioning** | Shipped capability is fine to restate. Net-new positioning is blocked pending a Foundation / Edge & Node negotiation (TODO.md). |
| **Tycho** | Blocked pending negotiation. No availability or timing. |

## 3. Terminology

Capitalize: The Graph, The Graph Network, Subgraphs, Substreams, Firehose, Horizon,
Indexer, Delegator, Curator, Fisherman, Gateway Operator, Subgraph Studio, Graph Explorer.

Lowercase: web3, dapp, dapps, tokenomics, indexing, curating, delegating, subgraph
developers, the upgrade Indexer.

Never: "The Graph Protocol," "Graph Protocol," "the Subgraph Studio," "The Graph
Explorer," "Indexer rewards" (it is "Indexing rewards"), "hosted network," "AMP."

**Settled (2026-08-15):** always `on-chain`, hyphenated, per STYLE.md. Never `onchain`. If
the published roadmap or `llms.txt` still read `onchain`, that is legacy to be corrected, not
a competing standard. No per-calendar flag is needed anymore.

## 4. Voice

The audience is builder- and developer-heavy, not retail. It rewards specifics (code,
schemas, benchmarks, integration details) and penalizes hype. Raw virality is the wrong
target; depth of engagement from the right people beats impressions from the wrong ones.

Apply the ASD-STE100 and Zinsser rules from `CLAUDE.md`:
one term per concept, active voice, max ~20 words per instruction sentence, cut every
word doing no work.

Strip AI tells. Replace on sight: delve→explore, leverage→use, robust→reliable,
seamless→smooth, comprehensive→thorough, cutting-edge→latest, harness→use, empower→let,
streamline→simplify, utilize→use, in order to→to. Avoid "it's not X, it's Y," rhetorical
question openers, Moreover/Furthermore/Additionally, hollow intensifiers, and automatic
rule-of-three phrasing. Vary sentence length; structural uniformity is a stronger tell
than vocabulary.

**Never fabricate a specific to replace a vague phrase.** Flag the gap instead. This is
the highest-risk failure mode in this repo.

## 5. The spine

From pillars.md §5: *The Graph shows its work, and asks the market why nobody else does.*

Three habits that should show up in the week's posts:

1. **Publish methodology with every number.** Including the results where The Graph does not win.
2. **Prefer reproducible claims to superlative ones.** "Here is the harness" beats "the fastest."
3. **Do the subtraction publicly.** When a headline RWA, stablecoin, or agent-payment number is inflated, The Graph is credible saying so.

The spine only holds if The Graph's own numbers meet the same standard. One repeated
fake number collapses it.

**The Bridge Test (content-types.md §2).** Every non-announcement post must complete this
sentence inside the post: *"…which is why [a named Graph product] gives [a named persona] [a
concrete capability]."* Pick the bridge mechanism first, then admit the external hook only
because it lands on that mechanism:

| # | External hook | Bridge mechanism | Lands on |
|:--|:--|:--|:--|
| **B1** | A chain upgrade, new token standard, or event-structure change | "This changes what the data looks like, so here is what it takes to index it" | Subgraphs, Substreams indexing |
| **B2** | An institution, regulator, or RWA/stablecoin trust headline | "The question is whose record is right, and that is a verifiability problem" | Determinism, reorg correctness, Proof of Indexing, Fisherman |
| **B3** | A data provider acquired, shut down, or rug-migrated | "Teams on an open standard keep running; provider choice belongs to the team" | Portability, no lock-in, open standard |
| **B4** | A chain hitting new throughput, or a multi-chain expansion | "Scaling the data strategy across chains without re-architecting" | Substreams throughput, one GraphQL interface |
| **B5** | An AI/agent story: MCP, agent payments, agent failure modes | "Agents are only as good as the data they can find and pay for" | Subgraph MCP, Substreams Skills, x402 |
| **B6** | Cross-protocol metrics disagree, or a headline number looks inflated | "Definitions diverge; standardized schemas compute the metric the same way everywhere" | Messari standardized schemas, composability, the spine |

B2 and B6 are the spine made literal. A news item that maps to none of the six is not a
Graph post this week, no matter how large the headline. The Bridge Test does not license
repeating a bad number; it licenses reframing a real one onto a Graph capability.

## 6. Narratives

| Code | Narrative | Motion | Core message | Hero proof |
|:--|:--|:--|:--|:--|
| **N1** | Composable Standards | Both | Data shaped the same way everywhere | Messari standardized schemas, portability across providers, composable Subgraphs |
| **N2** | AI-Native Data | B2C | Agents get data they can act on | Substreams Skills + EVAL, Subgraph MCP, Hosted Sinks, x402 |
| **N3** | Verifiable Data | B2B | Prove the data is right, don't just fetch it | Deterministic execution, reorg correctness, Proof of Indexing, Fisherman disputes |

Target share of output: N1 ~30%, N2 ~40%, N3 ~30%. Codes follow pillars.md §6–§8.

**Product news reality:** Subgraphs are widely deployed and feature news is thin, so lean
on the installed base and the standard. Substreams is where the launches are. Manufacturing
Subgraph launch news reads as thin.

## 7. Formats, ranked by observed performance

Re-derive each run from `analyze`, but as of mid-August 2026:

1. **"X vs Y" boundary explainers** — highest reach of any non-announcement. Subgraphs vs Substreams, extraction vs verification, the verifiability taxonomy.
2. **"Here's a number, here's what you missed"** — a stat, then the reframe in the second half. The reframe does the work, not the stat.
3. **Agent / MCP / x402 posts** — highest engagement *rate* on the account, consistently above 3%.
4. **Named-feature lists** — the underused Subgraph features, the Skills list. Concrete and saveable.
5. **Reply bait** — a real question with a small answer space. Lowest reach, best replies.

**Underperforming:** winner threads and list threads. High effort, low return, and they
spend the day's whole thread budget on the lowest-yield content type (x-strategy §3.3, §6).
Thread replies collapse to 200 to 1,100 impressions after a strong opener. Post standalone
and link instead.

## 8. Verification ledger

Facts cleared for use, with their source. Re-check anything older than a month.

| Claim | Value | Source |
|:--|:--|:--|
| Subgraphs published and queryable | 15,000+ | `llms.txt` |
| Queries served | 1.27 trillion, to 75,000+ projects | `llms.txt` |
| Subgraph query pricing | 100,000/month free, then $2 per 100,000; card or GRT | `products/subgraphs.md`, `pricing.md` |
| Substreams Skills | Ten `substreams-` prefixed skills | `streamingfast/substreams-skills` CHANGELOG v1.5.0 |
| x402 on Subgraph Gateways | Live since May 2026 | Confirmed by BK; announced May 18 |
| Composable Subgraphs | `kind: subgraph`, specVersion 1.3.0+ | `products/subgraphs.md` |
| Horizon | Launched Dec 2025, settles on Arbitrum One | `products/horizon.md` |
| Firehose beacon data | Ethereum and Gnosis consensus layers | `products/firehose.md` + registry |
| Verification mechanism | Proof of Indexing + Fisherman disputes | `products/subgraphs.md` |
| Substreams sinks | Postgres, ClickHouse, MongoDB, S3, Kafka, gRPC, Subgraphs | `products/substreams.md` |
| Hosted Sinks | Postgres or ClickHouse; credentials in HashiCorp Vault; promotional period free | `drafts/substreams-hosted-sinks/` |

**Known stale in-repo:** `products/substreams.md` and `strategy/products.md` both say seven
Substreams Skills. It is ten. Fix when convenient.

## 9. Geo notes

`@graphprotocol` posts English only. Geo targeting is done with **timing and framing**,
not language.

**Korea** (Tiger Research, `context/tiger-research/`). The Korean community grew 21% in Q1
while Solana, Cosmos, Avalanche, Filecoin and Chainlink Korea all shrank. What works:
"regulation-friendly, institutional-grade, enterprise-focused." Signals that land: World
Economic Forum, DTCC, the Robinhood listing, CLARITY Act. Product-wise, x402 and ERC-8004
carry the most weight; `AI 에이전트` is a top-rising Naver keyword. The Korean framework is
built on pre-emptive regulation, so "is this institutionally legitimate" is a heavier
question there than in the US or EU.

> **Standing conflict.** Tiger's KOL playbook runs explicit price talk (FDV ranges,
> "undervalued gem," "buy the dip"). The official account cannot echo any of it. Run the
> institutional-legitimacy and real-usage lever instead, and connect to GRT strictly as
> work utility. Re-flag this in each calendar until it is settled.

**Europe.** Turkey, Germany, the Netherlands, France, the UK and Spain have been top-10
growth geographies. Aim at developers, not holders. What resonates: self-hosting and
jurisdictional control (Graph Node and Firehose are open source), Ethereum core and
consensus-layer infrastructure, open-source and public-goods framing. **Do not name a
country in the copy.** Pandering reads worse than relevance.

## 10. Tagging, amplification, and measurement

**Tag every post.** The meta line beneath each post carries `CT# · B# · N#` next to the
`` `N chars` `` label: the content type (CT1–CT20, content-types.md §3), the bridge
mechanism (B1–B6, §5), and the narrative (N1–N3, §6). The validator fails a post with no CT
tag, and a trend-jack type (CT5, CT9, CT10, CT16) with no Bridge tag.

**The amplification pod is two accounts:** BK (`@brandonlkramer`) and Nick
(`@TwentyTwoNode`). The individual posts a take or a reply in their own voice,
`@graphprotocol` quote-tweets it, and the other amplifies. Replies (CT12) and POV takes
(CT13) run from these accounts, not from the brand calendar. Keep the pod at two until there
is capacity to widen it.

**Measure saves, not likes.** For a builder audience a save (bookmark) is the strongest
signal a post did its job, and the `analyze` script now reports it. Track saves per post as
the primary engagement metric for the saveable types (CT1, CT2, CT7, CT8, CT15). Impressions
and follower count are reported, not optimized (pillars.md §12).

**Case studies are cleared.** All nine studies in `content/case-studies/` may name the team
publicly, so CT6 can draw from them directly without a per-post check.
