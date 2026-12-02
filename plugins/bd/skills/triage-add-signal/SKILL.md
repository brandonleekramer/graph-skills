---
name: triage-add-signal
description: >
  Triage an inbound message from a developer whose published Subgraph is not
  syncing or not being indexed, when the likely cause is that the Subgraph has
  no signal (or too little signal) to attract Indexers. Use when BK pastes a
  "my subgraph won't sync / isn't indexing / has no Indexers / stuck at 0%"
  question and wants a clear, friendly reply that explains signal drives Indexer
  interest and recommends adding curation — at least 500 GRT, ideally 1,000+
  GRT — to get the Subgraph picked up. Triggers on "why isn't my subgraph
  syncing", "subgraph not indexing", "no indexers on my subgraph", "subgraph
  stuck", "triage this subgraph sync issue", "draft a signal reply", or
  /triage-add-signal.
version: 0.1.0
---

# Triage Add Signal

Turn a single "my Subgraph isn't syncing / isn't being indexed" question into a
clear, friendly reply BK can send. The most common cause of this on The Graph
Network is that the published Subgraph has **no signal, or too little signal**,
so no Indexer has an economic reason to pick it up. The default outcome is a
reply that explains that link and recommends the developer **signal at least 500
GRT, ideally 1,000+ GRT** (curation) on the Subgraph to attract Indexers.

**This skill drafts only. It does not send anything.** Return the reply in chat
for BK to review, edit, and send himself.

## The core explanation (the mechanism)

Every reply rests on one true relationship, straight from the repo's own
`GLOSSARY.md`:

> There is a positive correlation between the amount of GRT signaled on a
> Subgraph and the number of Indexers that index it.

In plain terms for the developer:

- Publishing a Subgraph to The Graph Network makes it **available** to Indexers,
  but it does not **guarantee** any Indexer will index it.
- Indexers choose which Subgraphs to index based on where the rewards are.
  Indexing rewards are distributed **proportional to the signal** on a Subgraph.
- **Signal** is GRT that a Curator (which can be the developer themselves)
  stakes on a Subgraph to mark it as worth indexing. A Subgraph with **no signal
  sends no economic signal to Indexers**, so it commonly sits unindexed and
  never finishes syncing on the network.
- Adding signal gives Indexers a reason to allocate to the Subgraph, and it
  starts syncing.

Per `products/subgraphs.md`: dedicated indexing on the decentralized network
**requires curation** (signaling GRT on a Subgraph).

## The recommendation (do not deviate on the numbers)

- Recommend the developer **signal at least 500 GRT** on the Subgraph as a
  floor to attract Indexer interest.
- Recommend **1,000+ GRT for better and faster pickup** — more signal generally
  means more Indexers and quicker, more reliable indexing.
- Frame these as practical guidance to get indexed, not as a fixed protocol fee
  or a guarantee. Note the 1% curation tax is burned on signal (from
  `GLOSSARY.md`) only if it's useful; don't overload the reply.

## Rule out the other common causes first (light touch)

Insufficient signal is the most common cause, but not the only one. Before
sending the signal explanation, sanity-check the pasted message for these, and
if one clearly applies, address that instead (or flag it to BK):

1. **Not actually published to the network.** If the Subgraph is only deployed
   to Subgraph Studio (the free dev endpoint) and never published on-chain, no
   Indexer can index it — signal is not the issue yet. It must be published
   first, then signaled.
2. **The Subgraph itself is failing.** If they mention a specific error, a
   handler that reverts, an "indexing error", a bad `startBlock`, an
   unsupported chain, or a deterministic failure, the fix is in the Subgraph,
   not signal. Flag it — this needs a technical debug, not curation.
3. **Chain not supported.** If they name a network, it must be verified against
   `networks-registry/` for Subgraph support before promising indexing. Never
   assert chain support from memory. If the chain isn't supported, that's the
   real answer.
4. **Very recently published / still ramping.** If it was published minutes ago
   and already has signal, it may just need time. Set expectations rather than
   telling them to add more signal.

If none of these clearly applies and the Subgraph is published with little or no
signal, the standard signal explanation is the right reply.

## Workflow

### 1. Parse the ask

Pull out: the **symptom** (won't sync, stuck at a %, 0 Indexers, "no one is
indexing"), whether it's **published on the network** or only in **Studio**,
the **chain** if named, any **error text**, the current **signal amount** if
mentioned, and the **channel** (email, Discord, Telegram, X). Note the
developer's apparent **experience level** — adjust how much you explain curation
from scratch.

Also pull out any **Subgraph ID or deployment ID** they include (see the
identifier guide below) — you'll turn it into an Explorer link in the reply.

### Explorer links (always include when an ID is provided)

If the developer gives an identifier, always add the matching Graph Explorer
link to the reply so they can check the Subgraph's signal and Indexer status in
one click. Match the identifier to the right link:

- **Subgraph ID** — a base58 string, ~46 characters, no `0x` or `Qm` prefix
  (e.g. `DZz4kDTdmzWLWsV373w2bSmoar3umKKH9y82SUKr5qmp`). Link directly to its
  Explorer page:
  `https://thegraph.com/explorer/subgraphs/{SubgraphID}?view=Overview`
  Add `&chain=arbitrum-one` when the network is known (The Graph Network's
  protocol runs on Arbitrum One).
- **Deployment ID / IPFS hash** — starts with `Qm...` (or a `0x...`
  deployment ID). This identifies a specific deployed version, not the published
  Subgraph, so there is no clean per-deployment Explorer URL. Do **not**
  fabricate one. Instead, point them to Graph Explorer to open the Subgraph:
  `https://thegraph.com/explorer` (they can search or open it from their
  Studio dashboard). If BK can supply the Subgraph ID for that deployment, use
  the direct `subgraphs/{SubgraphID}` link above instead.

Verify the identifier looks like the type you're treating it as before building
the link. Never invent an ID or guess one you weren't given.

### 2. Pick the outcome

- **Default:** published, little/no signal, no obvious error → signal
  explanation + the 500 / 1,000+ GRT recommendation.
- **Not published** → explain it must be published to the network first, then
  signaled.
- **Subgraph error / unsupported chain / still ramping** → address that cause,
  or flag to BK that this needs a technical look rather than a curation nudge.

### 3. Draft the reply

Write a short, friendly reply in BK's voice. Pick the closest shape from
`references/reply-templates.md` and adapt it. Structure to aim for:

- **A one-line empathetic read** of the symptom ("a published Subgraph that
  isn't getting indexed is almost always a signal question").
- **The mechanism**, stated simply: Indexers index where there's signal;
  indexing rewards scale with signal; no signal usually means no Indexers.
- **The recommendation**: signal at least 500 GRT, ideally 1,000+ GRT, to get
  picked up faster.
- **A warm close** offering to help if it still doesn't sync after signaling
  (which would point to a Subgraph-side issue worth debugging).

Length: email under ~150 words; Discord/Telegram/X under ~80. No bullet lists in
the reply itself unless the developer is clearly technical and wants steps — it
should read like a person wrote it.

### 4. Self-check before returning

Run the draft against these and fix anything that fails:

- [ ] Explains the signal → Indexer link correctly (more signal, more Indexers;
      rewards scale with signal). Does not overstate it as a guarantee.
- [ ] Recommends **at least 500 GRT**, and **1,000+ GRT** for better/faster
      pickup.
- [ ] If the developer provided a Subgraph ID, includes the direct Explorer
      link (`explorer/subgraphs/{id}`). If they gave a deployment ID / IPFS
      hash, points them to Graph Explorer without inventing a per-deployment URL.
- [ ] Rules out or flags the other causes when the message points to one (not
      published, Subgraph error, unsupported chain, still ramping).
- [ ] Does **not** fabricate query volumes, TVL, Indexer counts, or chain
      support. Chain support is verified against `networks-registry/`, never
      asserted from memory.
- [ ] Uses repo terminology: "Subgraph," "Indexer," "Curator," "signal,"
      "curation," "The Graph Network." Capitalize the roles. See `STYLE.md`.
- [ ] Warm, clear, short. No jargon left undefined for a non-expert.

## Output to BK

Return, compactly:

- A one-line read of the ask (symptom, published vs Studio, chain if named,
  current signal if known, channel).
- Which outcome applies (standard signal explanation, or a flag that it's a
  different cause needing a technical look).
- **The drafted reply**, clearly marked as a draft for him to review and send —
  plus a one-line note of anything he should confirm before sending (e.g.
  "confirm the Subgraph is actually published on the network").

## Notes and edge cases

- **Self-curation is fine.** The developer can signal on their own Subgraph;
  they don't need to wait for a third-party Curator. Say so if it helps.
- **They already signaled a small amount.** If they signaled below ~500 GRT and
  still see no Indexers, recommend increasing toward 1,000+ GRT rather than
  implying they did it wrong.
- **Curation tax.** Signaling carries a 1% curation tax that is burned
  (`GLOSSARY.md`). Mention it only if the developer asks about cost; don't lead
  with it.
- **Don't promise timelines.** Signaling attracts Indexers but pickup isn't
  instant. Avoid committing to an exact sync time.
- **Numbers are guidance, not protocol.** 500 / 1,000+ GRT are practical
  thresholds to get indexed, not a fixed fee. Frame them that way.
- This skill **drafts and returns** — it never sends. BK sends replies himself.
- Reference shapes live in `references/reply-templates.md`.
