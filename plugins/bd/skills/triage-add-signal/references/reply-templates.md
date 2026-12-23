# Reply templates — triage-add-signal

Adapt these to the specifics BK parses. They are shapes, not scripts. Keep the
signal → Indexer mechanism correct, keep the 500 / 1,000+ GRT recommendation,
and keep it warm and short. Never fabricate numbers or chain support.

When the developer provides a Subgraph ID, drop the direct Explorer link into
the reply so they can check signal and Indexer status in one click:
`https://thegraph.com/explorer/subgraphs/{SubgraphID}?view=Overview`
(add `&chain=arbitrum-one` when the network is known). For a deployment ID /
IPFS hash, point to `https://thegraph.com/explorer` instead — don't invent a
per-deployment URL.

---

## 1. Standard — published, little/no signal (email)

> Hi [Name],
>
> Thanks for flagging this. When a published Subgraph won't finish syncing, it's
> almost always because there's no signal on it yet — and signal is what gives
> Indexers a reason to index it.
>
> On The Graph Network, Indexers choose which Subgraphs to index based on where
> the indexing rewards are, and those rewards scale with the amount of GRT
> signaled (curated) on a Subgraph. With little or no signal, most Indexers
> simply won't pick it up, so it stays unindexed.
>
> The fix is to add signal. I'd recommend at least 500 GRT to attract Indexers,
> and 1,000+ GRT if you want it picked up faster and by more of them. You can
> signal on your own Subgraph directly — no need to wait for anyone else.
>
> Once it's signaled, it should start indexing. If it still doesn't after that,
> ping me and we'll look at the Subgraph itself.
>
> Best,
> [BK]

---

## 2. Standard — short version (Discord / Telegram / X)

> Hey [Name] — a published Subgraph that isn't syncing usually just means it has
> no signal yet. Indexers index where there's signal (indexing rewards scale
> with the GRT curated on a Subgraph), so with none, no one picks it up.
>
> Add signal to get indexed — at least 500 GRT, ideally 1,000+ for faster
> pickup. You can signal on your own Subgraph. If it still won't sync after that,
> let me know and we'll check the Subgraph itself.

---

## 3. Standard — with a Subgraph ID (drop in the Explorer link)

> Hi [Name],
>
> Thanks for sending the ID — here's your Subgraph in Graph Explorer so you can
> see its signal and Indexer status:
> https://thegraph.com/explorer/subgraphs/DZz4kDTdmzWLWsV373w2bSmoar3umKKH9y82SUKr5qmp?view=Overview&chain=arbitrum-one
>
> A published Subgraph that isn't syncing almost always comes down to signal.
> Indexers index where the rewards are, and indexing rewards scale with the GRT
> signaled (curated) on a Subgraph — so with little or no signal, most Indexers
> won't pick it up.
>
> To get it indexed, add signal: at least 500 GRT, and 1,000+ GRT if you want
> faster pickup by more Indexers. You can signal on your own Subgraph directly.
> If it still won't sync after that, ping me and we'll look at the Subgraph
> itself.
>
> Best,
> [BK]

---

## 4. They already signaled a small amount

> Thanks [Name]. You're on the right track by signaling — the amount is likely
> just too low to attract Indexers yet. Indexing interest scales with signal, so
> a small amount often isn't enough to get picked up.
>
> I'd bump it toward 1,000+ GRT. 500 GRT is roughly the floor to attract
> Indexers; more signal means more Indexers and faster, more reliable indexing.
> If it still doesn't sync after that, it's worth a look at the Subgraph itself.

---

## 5. Deployed to Studio but not published to the network

> Hi [Name] — quick thing to check first: is the Subgraph published to The Graph
> Network, or only deployed in Subgraph Studio? Indexers can only index
> Subgraphs that are published on-chain — the Studio endpoint is just for
> development.
>
> Once it's published, the next step is to add signal so Indexers pick it up:
> at least 500 GRT, ideally 1,000+ for faster indexing. Happy to walk through
> either step.

---

## 6. Flag — looks like a Subgraph-side error (draft for BK, not to send as-is)

> [Internal note to BK] This one mentions [error / failing handler / bad
> startBlock / unsupported chain], so it may not be a signal problem — signaling
> won't fix a Subgraph that's failing to index. Recommend confirming whether
> it's published and whether there's an indexing error before sending the
> standard signal reply. If you want, I can draft a debug-oriented response
> instead.

---

## Do / don't

- **Do** say the developer can self-curate (signal on their own Subgraph).
- **Do** include the Explorer link whenever a Subgraph ID is provided.
- **Do** frame 500 / 1,000+ GRT as practical guidance to get indexed.
- **Don't** promise an exact sync time.
- **Don't** state or imply chain support without checking `networks-registry/`.
- **Don't** invent Indexer counts, query volumes, or reward figures.
- **Don't** lead with the 1% curation tax; mention it only if cost comes up.
