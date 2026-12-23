---
name: subgraph-story
description: >
  Turn any subgraph and/or Token API dataset into a verified, publish-ready data story.
  Resolves the data source (asks for a subgraph, or finds one by keyword and ranks
  candidates by 30-day query volume), profiles the schema, runs bounded reconnaissance
  queries, and surfaces 3-5 candidate stories with a real number attached to each. Stops
  for the user to pick the angle and scope, then writes the post against STYLE.md, builds
  charts, and runs a mandatory adversarial fact-check before handing it back. Use when the
  user says "/subgraph-story", "tell me a story about this subgraph", "find a story in the
  data", "what's interesting in <protocol>'s data", "write a blog post from this subgraph",
  "analyze this deployment", or names a protocol plus a wish for narrative. Works on any
  subgraph schema, not just DEX schemas. Ends at gate G1.
---

# /subgraph-story: Data story from a subgraph or the Token API

On-chain data does not hand you a story. It hands you totals. This skill finds the handful
of shapes in a dataset that are actually worth a paragraph, makes the user choose one, and
then writes it to a standard where every number survives a hostile re-check.

Two rules govern the whole thing:

1. **Never publish a number that was not recomputed from source.** Not from a summary, not
   from memory, not from a previous step in this same run.
2. **The user picks the story.** Surface candidates, quantify each, stop. Self-selecting the
   angle is the single fastest way to write a well-crafted post about the wrong thing.

## When to use
- The user has a subgraph, a protocol name, or a Token API-supported chain, and wants a
  narrative rather than a dashboard.
- A launch or ecosystem post needs a grounded data spine.
- Someone asks "is there anything interesting in X's data."

## When NOT to use
- A product or feature launch driven by code, not data → `/gtm-blog`.
- A one-off number for a tweet or a slide → just query it; skip the ceremony.
- Chain or network support claims → `networks-registry/` is canonical, never a subgraph.

## Inputs
- **Required:** a subgraph (IPFS hash, subgraph ID, or deployment ID), OR a protocol/chain
  name to search for, OR a Token API network plus asset.
- **Optional:** an angle the user already wants, a stance to avoid, target length, deadline,
  audience, whether it feeds the content calendar.

---

## Process

### 1. Resolve the data source

If the user named a deployment, use it. Otherwise ask which subgraph, and offer to find one.

To find one: `search_subgraphs_by_keyword` with the most generic protocol term, then
**always** `get_deployment_30day_query_counts` on every candidate IPFS hash before choosing.
This step is not optional. Present the candidates with their query counts and let the user
pick when more than one is plausible.

In parallel, check Token API coverage: `getV1Networks` for the chain, and `getV1EvmDexes` /
`getV1SvmDexes` / `getV1TvmDexes` for venue-level data. Note which Token API endpoints
actually respond. **Several return 401 when the connector is only partially authorized.
Record which ones failed and tell the user; do not quietly route around a dead endpoint and
do not fabricate what it would have said.**

Confirm out loud what the subgraph covers and, more importantly, what it does not. A
protocol usually has several deployments across versions and chains, and a subgraph for one
factory is not the protocol.

### 2. Profile the schema

Read the schema (`get_schema_by_ipfs_hash` / `_by_subgraph_id` / `_by_deployment_id`) and
classify the entities by shape rather than by name. See `references/schema-recon.md`. Every
subgraph reduces to some subset of: a global aggregate entity, time-series snapshots, per-
market entities, per-actor entities, and raw event entities. That mapping is what makes this
skill portable across schemas.

### 3. Reconnaissance

Run small, bounded queries against the shapes you found. See `references/schema-recon.md`
for the standard set. Keep every response small.

**Output-size discipline.** A query returning several hundred rows will exceed the tool
limit and be written to a temp file. When that happens, or when you need a long daily
series, delegate to a subagent and ask it to return **aggregates only**. Give it explicit
instructions to compute with a script rather than by hand. Never read a large result into
main context to eyeball it.

### 4. Find 3-5 candidate stories

Work through `references/story-archetypes.md`. Each candidate needs:

- a one-line claim in plain language,
- **one verified number** that makes the claim concrete,
- the entity and field it came from,
- an honest note on what would weaken it.

Reject anything you cannot quantify yet. Three strong candidates beat five padded ones.

### 5. Pitch and stop

Present the candidates in the chat, recommend one, and say why. Then use
**AskUserQuestion** to get:

- **Angle.** Which candidate, or a combination.
- **Format.** Post only, post plus charts, technical case study with queries inline, or
  social thread.
- **Framing.** Any stance to take or avoid. Ask this explicitly. Data stories about live
  protocols can drift into market commentary, wash-trading accusations, or price talk
  without anyone intending it, and the user may have a relationship with the protocol.

Do not start writing before the answers land.

### 6. Deep pull

Now pull the full series the chosen angle needs. Delegate anything large to a subagent, and
require it to reconcile its extract against the source: summed daily values must reproduce
the aggregate entity's lifetime totals. Have it write CSVs next to the post so the numbers
are auditable after the fact.

### 7. Charts

Follow `references/charts.md` for palette, layout, and the matplotlib template. Render each
chart and **look at it** with the Read tool before moving on. Overlapping titles, clipped
labels, and mathtext eating dollar signs are all invisible until you view the file.

### 8. Draft

Write against `STYLE.md`, in full. The rules that break most often on data stories:

- No em dashes. No "we" or "our".
- No "It's not X, it's Y", including the split-sentence form. This construction is almost
  irresistible when contrasting two numbers, and it will appear three or four times in a
  first draft unless actively suppressed.
- Sentence case headings. Sentences under 25 words in explanatory prose.
- One term per concept. Pick "liquidity" or "TVL", "volume" or "flow", and keep it.
- No vague attribution ("most people think", "nobody is counting", "usually described as").
- No superlative the data cannot carry. "Largest X on Y" needs a source or it gets cut.

Structure that works: totals stated flatly and dismissed, then the change inside them, then
one concrete anchor, then the overlooked corner, then the queries. Put the method and
caveats section at the end and make it real; it is what separates this from a thread.

### 9. Adversarial verification (mandatory)

Launch a subagent with an explicit brief to **find errors, not confirm the piece**. Give it
the post, `STYLE.md`, `CLAUDE.md`, the data files, and source access. Require it to recompute
every figure with a script. Use `references/data-traps.md` as the checklist.

Fix everything it finds, then **run it again**. The second pass consistently finds new
errors, including ones introduced by the first round of fixes. Do not skip it.

Tell the user what was caught. A corrections list is evidence the numbers are good.

### 10. File and hand back

Write to `content/<slug>/`:

```
content/<slug>/
  <slug>.md
  charts/01-*.png, 02-*.png, …
  *.csv                      # the series behind every chart
```

Present the post and charts with `present_files`. Summarize the outcome, the corrections
caught in verification, and any data source that was unavailable.

If the story is going into the content calendar, follow `references/review-gates.md`: set
Notion `Content Status = ⚠️ BK to Review` and stop at **G1**.

---

## Guardrails

- **Every number recomputed from source.** Aggregates from an earlier step in the same
  conversation are not a source.
- **Never fabricate a specific to replace a vague phrase.** Flag the gap. This is the
  highest-risk failure mode in this repo.
- **Chain and network support comes from `networks-registry/`**, never from a subgraph and
  never from inference.
- **Comparison bases must be symmetric.** Comparing a four-pool group against one pool is
  fine only if the post says so. Check whether the claim survives the fair version.
- **"First ever" and "did not exist before" claims need a predecessor check.** Query for
  earlier instances before asserting a beginning.
- **Protocol mechanics the subgraph cannot see stay out.** A fees field records accrual, not
  who was paid. If routing, emissions, or governance decide the answer, say the subgraph
  does not record it.
- **No price talk, no yield framing, no financial advice.** Report accrual and let the
  reader do the arithmetic. Follow the GRT and emoji caveats in `STYLE.md` even in captions.
- Stop at G1 when the post is calendar-bound. Never publish unattended.

## References
- `references/schema-recon.md`: profiling any schema; the reconnaissance query set
- `references/story-archetypes.md`: the nine shapes worth writing about
- `references/data-traps.md`: the verification checklist
- `references/charts.md`: palette, layout, matplotlib template

## Next
On G1 approval → `/marketing:gtm-socials` for distribution, `/design:blog-header` for the
header set, `/marketing:gtm-distribute` to ship it.
