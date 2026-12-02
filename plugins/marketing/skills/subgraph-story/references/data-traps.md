# Data traps and the verification checklist

Every item here has produced a wrong published-ready number in practice. Run the checklist
before drafting, and hand it to the verification subagent afterwards.

---

## Part 1: traps in the data

**Cumulative fields disguised as periodic.**
A `txCount` on a daily snapshot entity is frequently cumulative. Summing it produces a huge,
confident, meaningless figure. Detect it by pulling three consecutive periods and checking
for monotonic increase. Derive per-period values as consecutive differences.

**Partial final period.**
The last day, hour, or month in any live subgraph is still filling. It drags trailing
averages down and makes "N consecutive months" off by one. Exclude it from charts, monthly
comparisons, and published CSVs, then say so in the caveats. Then check that the CSVs you
actually shipped honor that promise.

**Corrupt outliers.**
Indexing artifacts appear as values many orders of magnitude out of range, most often in
TVL. One bad row destroys a monthly average. Scan for values far outside the distribution,
exclude them explicitly, and name the date in the caveats.

**Declared but unpopulated fields.**
Some fields return 0 or null for every record regardless of reality. Test any field before
building a claim on it. Do not publish a zero you have not confirmed is real.

**Double counting across relationships.**
In pair-based schemas, a market's fee is attributed to both assets. Summing asset-level fees
across a venue overstates by roughly 2x. Use market-level fields for venue totals.

**Derived USD prices.**
Most USD figures are computed against whitelisted pricing markets inside the subgraph. They
are internally consistent and will not match an exchange feed. State this.

**Gaps from inactivity.**
Periods with no activity often produce no snapshot row. A mean over "all rows" is a mean
over active periods only. Count the missing rows per entity and disclose.

**Live values drift.**
TVL, current balances, holder counts, and unique-wallet counters change between requests.
Two figures pulled minutes apart will not agree to the cent. Round appropriately and add a
caveat rather than implying false precision.

**Fields whose semantics are unclear.**
If a metric produces implausible ratios across entities in the same response, do not build a
claim on it. Report the ambiguity instead. A unique-wallet count that implies thousands of
transactions per wallet on one venue and a handful on another is not measuring one thing.

**Rounding that flatters.**
Rounding a peak down or a floor up to reach a rounder range is a small lie that a reviewer
will catch. Round to significant figures, in the direction the data actually points.

---

## Part 2: traps in the claims

**"First" and "did not exist before".**
Query for predecessors. Something almost always came earlier at small scale.

**Superlatives.**
"Largest", "leading", "most active" need a source and a stated metric. If neither data
source can rank the field, cut the word. Check whether your own data contradicts it.

**Asymmetric comparisons.**
A group of four against one is fine if disclosed. Compute the symmetric version and report
what it does to the claim.

**Rank claims that ignore structural entities.**
In a venue where two assets are quoted against everything, those two will top any asset
leaderboard trivially. Say what the ranking excludes and why.

**Claims about who was paid.**
An accrual field records what a contract earned. Emissions, gauges, fee switches, and
governance decide who receives it. If the subgraph does not record the recipient, say so and
make no attribution.

**Counts attributed to the wrong scope.**
An asset-level transaction count includes every market that asset trades in, not the three
you named. Recompute at the scope you are describing.

**Elapsed-time arithmetic.**
Month-to-month spans are off by one when counted inclusively. September to November is
fourteen months later or two months later depending on the year; write it out and check.

**Ranges asserted over a period they do not cover.**
"Between $X and $Y a month for two years" fails if the first two months sit outside the
range. State the window the range actually holds for.

---

## Part 3: the verification brief

Launch a subagent. The brief must say **find errors, not confirm the piece**. A confirmatory
reviewer will pass a wrong post.

Give it: the post, `STYLE.md`, `CLAUDE.md`, the data files with their column layouts, source
access, and any derived totals used for percentages.

Require it to:

- Recompute every figure with a Python script, not by reading.
- Re-query the source independently rather than trusting the supplied extracts.
- Check every item in Parts 1 and 2 above.
- Validate that every query printed in the post actually runs and returns data.
- Flag rounding that moves in a flattering direction.
- Check the style list below.
- Return a numbered CORRECT / WRONG / UNVERIFIABLE verdict per claim, with the correct
  figure where wrong, plus anything new it found outside the assigned list.

**Run it twice.** The second pass reliably finds errors introduced by the first round of
fixes. Stop when a pass returns no blocking items.

---

## Part 4: the style checklist

From `STYLE.md`, restricted to what breaks most often in data writing:

- Em dashes anywhere. Zero tolerance.
- First-person "we" and "our".
- **"It's not X, it's Y", including the split-sentence version.** The most common failure in
  this genre. Contrasting two numbers pulls a writer straight into it. Expect three or four
  instances in any first draft and hunt them specifically.
- Rule of three on autopilot, especially bare adjective triples.
- Hollow intensifiers: real, genuinely, truly, actually, every single.
- Vague attribution: most people, nobody, usually described as, experts believe.
- "As of this writing" and other temporal hedges that read as model-limitation leaks.
- Significance inflation and generic closers.
- Throat-clearing openers before the real first sentence.
- Synonym cycling. One term per concept, held across the whole piece.
- Sentences over 25 words in explanatory prose.
- Title Case headings.
- Verbless fragments left behind by tightening edits.
- Mixed number style: spelled-out numbers next to numerals.
- Terminology: "The Graph" always both words capitalized; product names per `CLAUDE.md`;
  on-chain hyphenated; web3 and dapp lowercase; roles capitalized.

Two quick mechanical passes worth running before the subagent:

```bash
grep -n '—' post.md                                    # em dashes
grep -nEi '\b(we|our|leverage|robust|seamless|comprehensive|delve|utilize|unlock|pivotal|streamline|testament|realm|paradigm|landscape)\b' post.md
```

And a sentence-length scan, excluding code blocks, tables, and headings.
