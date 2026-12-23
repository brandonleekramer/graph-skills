# Story archetypes

Nine shapes that recur across on-chain datasets. Each one lists what to look for, the query
that finds it, the number that proves it, and the way it fails.

Work the list in order against the reconnaissance results. Aim for three to five candidates
that each survive their own failure mode.

---

## 1. Arrival

Something that did not exist at the start of the series is now material.

**Find it:** sort per-market entities by `createdAt` descending and check lifetime totals.
Anything created recently with a large total is a candidate. Or take a known asset launch
date and measure share before and after.

**The number:** share of total at the end of the series, plus the date of first activity.

**How it fails:** there was a predecessor. Run the R6 predecessor check before writing
"did not exist". Near-zero predecessors turn "arrived" into "arrived at scale", which is a
smaller but honest claim.

---

## 2. Crossover

Two series trade places and stay traded.

**Find it:** build two monthly series and list every month where the ranking flips.

**The number:** the month the flip became permanent, and the count of consecutive periods
since.

**How it fails, three ways:**
- An earlier one-off flip exists that you missed. Check the whole series, not the tail. The
  honest sentence is "first pulled ahead in <early month>, then held the lead from <month>".
- You counted a partial final period as a full one.
- The comparison basis is asymmetric. A group of four against one is a real comparison only
  if the post says so. Test the fair version and report what happens to the claim.

---

## 3. Concentration

A small number of entities carry most of the activity.

**Find it:** leaderboard, cumulative share by rank.

**The number:** "the top N of M account for X%".

**How it fails:** concentration by count is not concentration by value, and vice versa. Say
which you measured. Half the pools containing neither base asset can still be 0.4% of volume.

---

## 4. Stability under load

One series swings wildly while a related series does not.

**Find it:** for the same entity over the same window, compute the max/min ratio of an
activity metric and of a capital metric.

**The number:** the two ratios side by side. "47x versus 1.27x" carries the whole idea.

**How it fails:** the window is cherry-picked. Use a fixed, stated window such as the last
90 completed periods, and disclose the boundaries.

---

## 5. Efficiency ratio

Output per unit of committed capital, or per unit of anything scarce.

**Find it:** period volume divided by mean period TVL. Turnover, velocity, utilization.

**The number:** turns per period, or the ratio expressed as a percentage.

**How it fails:** it becomes a yield claim. The subgraph records accrual to a contract, not
a payment to a person. Protocol mechanics (gauges, emissions, fee switches, governance
routing) decide who is actually paid, and the subgraph cannot see them. Report the accrual,
state that recipients are not recorded, and never annualize into an APR.

---

## 6. The overlooked corner

A segment that is small next to the headline but substantial in its own category.

**Find it:** scan the leaderboard below the top five for a coherent theme: a currency, a
region, a token standard, an asset class.

**The number:** the segment's lifetime total and its monthly range.

**How it fails:** you claim nobody covers it. That is vague attribution. Describe the thing
and let the reader conclude, or cite a specific absence.

---

## 7. Pricing structure

Two markets for the same underlying, priced differently and producing different outcomes.

**Find it:** group markets by underlying pair, compare fee tier against volume and fees.

**The number:** the inversion. Less volume, more fees, and the multiples for both.

**How it fails:** it does not. This is the most reliable archetype in AMM data, because
both figures come from the same entity and cannot drift apart.

---

## 8. Cohort divergence

Entities that started together behaved differently.

**Find it:** bucket per-market or per-actor entities by creation period, then track each
bucket's activity forward.

**The number:** retention or activity of the earliest cohort versus the most recent.

**How it fails:** survivorship. Entities with no activity produce no snapshot rows, so a
naive average silently drops the dead ones and flatters the cohort. Count the missing.

---

## 9. Composition shift

The mix inside a stable total changed even though the total did not.

**Find it:** stacked monthly shares by category. Look for a total that is flat while the
components rotate.

**The number:** the share of the largest component at the start and at the end.

**How it fails:** the total was not actually flat, and you are describing a decline in one
component rather than a rotation. Show both the absolute and the share series before
committing to the framing.

---

## Framing discipline

Several archetypes can be written as decline. Crossover is also "the old leader shrank".
Composition shift is also "the core business fell off". Which framing is honest depends on
the absolute numbers, and which framing is appropriate depends on the user's relationship
with the protocol.

Ask. Do not decide silently, and do not write a decline story into a launch slot or a
growth story onto a chart that plainly falls.

Two things never go in regardless of framing:

- **Wash trading, manipulation, or sybil accusations** inferred from volume or transaction
  patterns. A subgraph cannot establish intent. If the user wants that analysis, it needs
  address-level methodology, a stated confidence level, and their explicit sign-off.
- **Price talk, yield projections, or anything a reader could take as financial advice.**
  See `STYLE.md` on GRT and on emoji choices; the same caution applies to third-party
  protocols.
