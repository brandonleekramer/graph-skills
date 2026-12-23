# Schema reconnaissance

How to profile a subgraph you have never seen and get to a story without dumping the
database into context.

## Step 1: classify entities by shape, not by name

Names vary by protocol. Shapes do not. Read the schema and sort every entity into one of
five buckets. Most subgraphs have three or four of them.

| Shape | How to spot it | What it gives you |
|---|---|---|
| **Global aggregate** | Singleton or near-singleton. Fields prefixed `total`, `count`, `cumulative`. Examples: `Factory`, `Protocol`, `GlobalStats`, `Registry`. | Lifetime totals. Your headline numbers and your reconciliation target. |
| **Time-series snapshot** | Name ends `DayData`, `HourData`, `Snapshot`, `DailySnapshot`. Has `date` or `periodStartUnix`. | The change over time. This is where stories live. |
| **Per-market** | One row per pool, market, collection, pair, vault, or proposal. Has its own lifetime totals plus a `createdAt` field. | Concentration, leaderboards, arrival dates. |
| **Per-actor** | One row per address: `User`, `Account`, `Holder`, `Delegator`, `Position`, `Owner`. | Distribution, cohorts, retention. Handle with care; see the privacy note. |
| **Raw event** | One row per log: `Swap`, `Transfer`, `Mint`, `Burn`, `Vote`, `Sale`, `Deposit`. Has a `timestamp` and a tx pointer. | Texture and examples. Almost never aggregate these yourself; use the snapshot entities. |

Write the mapping down before querying. It is the plan.

## Step 2: the reconnaissance set

Run these in order. Keep every response small. Stop when you have enough to form candidates.

**R1. Lifetime totals.** Query the global aggregate entity, all fields.
This is your reconciliation target for everything that follows.

```graphql
{ <aggregate>(first: 1) { <every scalar field> } }
```

**R2. Coverage.** First and last snapshot, and the record count.

```graphql
{
  first: <snapshot>(first: 1, orderBy: date, orderDirection: asc)  { date }
  last:  <snapshot>(first: 1, orderBy: date, orderDirection: desc) { date }
  tail:  <snapshot>(first: 5, skip: 800, orderBy: date, orderDirection: asc) { date }
}
```

Bisect on `skip` to find the exact count. Then check: is the series continuous, or do
inactive periods produce no record? Gaps change every average you compute.

**R3. Leaderboard.** Top 20 per-market entities by the primary volume metric, including
`createdAt`, the lifetime totals, and the current-state fields.

```graphql
{
  <markets>(first: 20, orderBy: <volumeField>, orderDirection: desc) {
    id createdAtTimestamp <volumeField> <feeField> <txField> <tvlField>
    <token0 { symbol }> <token1 { symbol }>
  }
}
```

Concentration usually announces itself here. If the top entity is 30-50% of the total, that
is a story on its own.

**R4. Asset-level totals.** If the schema has a token or asset entity, query it directly
rather than summing markets. It covers markets outside the top 20 and catches long tails.

```graphql
{ tokens(where: { symbol_in: [...] }) { symbol volumeUSD txCount totalValueLockedUSD } }
```

**R5. One full series.** Pull the complete snapshot history for the single most important
market, ascending, and only the fields you need. Use this to sanity-check granularity,
outliers, and whether cumulative fields are hiding in the data.

**R6. Predecessor check.** Before believing any "this arrived on date X" finding, query for
earlier instances of the same category.

```graphql
{ tokens(where: { symbol_in: ["tBTC","WBTC","uBTC"] }) { symbol volumeUSD } }
```

A near-zero predecessor still changes the sentence from "did not exist" to "existed at
negligible scale".

## Step 3: field-level checks before trusting anything

Run these against every field you plan to publish:

- **Is it cumulative or per-period?** Pull three consecutive snapshots. Monotonically rising
  means cumulative. Summing a cumulative field produces a large, confident, meaningless
  number. Derive per-period values as consecutive differences.
- **Does it return zero or null for everything?** Some fields are declared and never
  populated. Query a case where the value is obviously non-zero and confirm.
- **Is it double counted across a relationship?** In pair-based schemas, a fee is often
  attributed to both assets. Summing asset-level fees across a venue overstates by roughly
  2x. Use market-level fields for totals; use asset-level fields for per-asset shares.
- **Are USD values derived?** Most are, computed against whitelisted pricing markets. They
  are internally consistent and will not tie out to an exchange feed. Say so.
- **Is the last period partial?** It almost always is. Exclude it from charts, monthly
  comparisons, and any published CSV.

## Step 4: Token API pairing

The Token API answers a different question from a subgraph: cross-chain and venue-level
rather than inside-one-contract. Useful pairings:

| Need | Endpoint |
|---|---|
| Chain coverage | `getV1Networks` |
| Venue ranking on a chain | `getV1EvmDexes` / `getV1SvmDexes` / `getV1TvmDexes` |
| Pool metadata and OHLC | `getV1EvmPools`, `getV1EvmPoolsOhlc` |
| Swap-level detail | `getV1EvmSwaps` |
| Holder distribution | `getV1EvmHolders`, `getV1EvmBalances` |
| Transfers | `getV1EvmTransfers` |
| Perps and prediction markets | `getV1Hyperliquid*`, `getV1Polymarket*` |

Two cautions:

1. **Partial authorization is common.** Some endpoints answer while others return 401 in the
   same session. Test the ones you need early. Report failures to the user rather than
   working around them silently.
2. **A protocol's Token API entry and its subgraph often cover different venues.** A
   classic-AMM factory and a concentrated-liquidity factory are separate contracts. Their
   numbers are not supposed to reconcile. Say which is which, every time.

## Step 5: the privacy note on per-actor entities

Address-level entities are public data, but a post that profiles individual wallets reads
differently from one that describes a distribution. Aggregate to cohorts. Do not name or
characterize individual addresses, and do not build a narrative around one wallet's
behavior. The only exception is a specific reason and the user's agreement.

## Delegation pattern for large pulls

When a series will not fit, hand it to a subagent. A brief that works:

> Query `<entity>` for `<ids>`, one per call, `first: 1000`, ascending, requesting only
> `<fields>`. If a response is too large and gets written to a temp file, read that file in
> chunks and process it. Aggregate to `<monthly / cohort>` totals with a Python script, not
> by hand. Write `<file>.csv` to `<path>`. Reconcile your summed totals against the
> `<aggregate>` entity's lifetime values and report the percentage difference. Return only
> compact markdown tables. Accuracy is critical; these numbers will be published. If a query
> fails or a field is missing, say so explicitly rather than estimating.
