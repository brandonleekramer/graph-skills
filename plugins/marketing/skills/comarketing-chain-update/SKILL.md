---
name: comarketing-chain-update
description: >
  Market to the developers of a chain that ALREADY has product support on The Graph —
  ongoing ecosystem engagement, not the initial integration announcement. Use this when
  the goal is to catch the attention of builders in a supported chain's ecosystem and
  drive them to use subgraphs/substreams: research what's happening on that chain right
  now, find high-signal X posts to quote-tweet (QRT), back the pitch with DeFiLlama and
  on-chain usage data, and produce ready-to-post copy + a QRT hit-list. Trigger on
  requests like "market to <chain> developers", "developer engagement for <chain>",
  "what should we post about <chain> this week", "find QRT opportunities for <chain>",
  "<chain> ecosystem update", "re-engage builders on <chain>", or any request to drum up
  developer usage on a chain that is already live on The Graph. NOT for a brand-new
  integration announcement — that's `/comarketing-chain`.
version: 0.1.0
---

# Co-Marketing: Chain Developer Engagement (Update)

Help market The Graph to the developers of a chain that is **already supported** — the
ongoing, "what do we say about this ecosystem this week" motion, distinct from the
one-time integration announcement (`/comarketing-chain`). The deliverable is a single
**engagement brief**: where this chain's developers actually are, what's happening in the
ecosystem right now, the data-backed angles that earn a developer's attention, a
ready-to-use **QRT hit-list** (specific posts to quote-tweet with a Graph angle), and
channel-native copy.

Why a brief and not just posts: developer attention on an established chain is won with
*specificity* — "we index the top protocol you already use" beats "we support Chain X."
That specificity comes from research (the ecosystem's current moment, the real protocols,
the actual usage) done before any copy is written. This skill front-loads that research so
the copy lands as informed, not generic.

## How to work through this

Move through the sections in order. Ask the questions marked **ASK** before doing research —
the answers change what you research. Ask only the few that gate the next step, then
proceed; don't batch them into a wall of text. If the user already answered something,
reflect it back and move on. If the session is unattended (scheduled or the user stepped
away), make the most reasonable assumption, state it at the top of the brief, and keep
going rather than blocking.

### 1 — Gather the core facts (ASK)

- **Which chain?** The ecosystem we're marketing into.
- **What's the goal of this push?** Common ones: drive query volume / usage on subgraphs
  or substreams, recruit new builders onto the chain via The Graph, re-engage after the
  initial announcement went quiet, or ride a specific ecosystem moment (a chain upgrade, a
  big protocol launch, a hackathon). The goal decides the angle and the channel mix.
- **Which product are we leading with?** Subgraphs (app developers) vs Substreams (data /
  real-time, more technical). If unsure, decide after the usage research in section 6.
- **Any fixed moment to hit?** A hackathon, a conference, a chain release, a partner post —
  if there's a date, it drives timing and what to QRT.

### 2 — Confirm support and current footprint

Never market support you haven't verified. Confirm what's actually live, because the whole
pitch rests on it:

1. **networks-registry** (`github.com/graphprotocol/networks-registry`) — read the chain's
   `services` object (`subgraphs`, `substreams`, `firehose`; ignore any legacy `sps` key) to confirm exactly what
   is supported.
2. **The Graph docs** (`thegraph.com/docs/en/supported-networks/`) — cross-check the
   human-facing listing matches.

Field details, product definitions, and canonical messaging live in the sibling reference
[`../comarketing-chain/references/products-and-registry.md`](../comarketing-chain/references/products-and-registry.md).
Record what's confirmed and flag any gap (e.g. substreams not yet live) so we don't market
a capability that isn't there.

### 3 — Map where this chain's developers are

Find the surfaces where the chain's builders actually hang out — that's where engagement
has to happen. Research and record:

- The chain's **official developer channels**: X/dev-X handle, Discord (and the active
  dev/build channels within it), developer forum, Telegram, subreddit, GitHub org.
- **Ecosystem aggregators**: the chain's own ecosystem page / dapp directory, its grants or
  hackathon programs, its docs/dev-portal community links.
- **Where the conversation is loudest** — is this an X-native ecosystem, a Discord-native
  one, a forum-native one? Rank the surfaces by developer activity, not follower count.

Output a short ranked list of surfaces with links and why each matters. Weigh The Graph's
own core channels (X, LinkedIn, Discord, Reddit) against meeting developers *inside the
chain's* communities.

### 4 — Research the ecosystem's current moment on X (find QRT targets)

This is where attention is caught. Use X to research what's happening in the chain's
ecosystem right now and assemble a **QRT hit-list** — specific recent posts The Graph can
quote-tweet with a genuinely useful, data-backed angle.

- Pull recent posts from the **chain's official/dev account** and its **top ecosystem
  projects** (the protocols surfaced in sections 5–7): launches, upgrades, milestones,
  metrics posts, "we shipped X" announcements.
- For each candidate, note: the post link, who posted it, what it's about, and **the Graph
  angle** — the specific, non-generic thing we'd say when quoting it ("indexing this new
  contract is a 5-line subgraph," "here's the substreams module for these events,"
  "this dashboard is powered by a subgraph on <chain>"). A QRT with no added value is spam;
  each entry must carry a reason a developer would care.
- Prefer posts that are recent, high-engagement, and from accounts developers follow.
- Use WebSearch/WebFetch or Claude-in-Chrome for the research. This skill drafts the QRTs;
  it does not auto-post — deliver ready-to-send copy with the target link so the user posts.

### 5 — Pull the data angle (DeFiLlama)

Data makes the pitch concrete. Use DeFiLlama data to profile the chain's economy and name
the protocols worth targeting:

- **Source:** prefer local exports in the repo's **`data/` folder** (DeFiLlama pulls kept
  there). If the needed data isn't present, fetch it from DeFiLlama (web) or ask the user to
  drop the export in — don't fabricate figures.
- Extract: **top protocols by TVL**, **chain fees / revenue**, notable **volume** (DEXs,
  perps, lending), and any recent growth or trend worth citing.
- Turn this into talking points: the biggest protocols on the chain are the ones whose
  developers (and whose data consumers) most need indexing — they're both the QRT targets
  and the "look who's already here / who should be" list.

### 6 — Pull on-chain usage (Network / QoS subgraph)

Ground the pitch in how the chain is actually used on The Graph today. Use the **subgraph
MCP tools** (search the registry, read the schema, run GraphQL) to query:

- **The Graph Network subgraph** — subgraphs deployed for this chain, their query volume,
  signal, and curation. Shows what's already indexed and what's getting queried.
- **The QoS (quality-of-service) subgraph** — query volumes, served vs. failed, latency for
  the chain's subgraphs. Shows real developer demand and where service is strong.

Practically: use `search_subgraphs_by_keyword` to locate the network and QoS subgraphs, read
the schema, then query for this chain's deployments and query counts. Record concrete numbers
(e.g. "N subgraphs on <chain>, ~X queries/month") — these are the most credible attention-
grabbers a developer will see, and they tell you whether to lead with "usage is booming, join
it" or "this data is underserved, be first."

### 7 — Cross-reference: top protocols already on The Graph

Bridge sections 5 and 6. For the chain's top protocols (from DeFiLlama), determine which
**already have subgraphs / are queried on The Graph Network** and which don't:

- **Already on The Graph** → social proof and QRT fuel ("<top protocol> already runs on a
  subgraph — here's the data").
- **Not yet / underserved** → the target list: the highest-value protocols whose developers
  we should reach, and the concrete "you could index this in an afternoon" pitch.

This gap map is the spine of the engagement plan: it says exactly who to talk to and what to
say to each.

### 8 — Assemble the engagement brief and write the copy

Produce the brief using the template below. The copy is the payoff: a **QRT hit-list** with
ready-to-send quote-tweets, plus channel-native posts for the top surfaces from section 3.
Every piece must be specific — tie it to a named protocol, a real number, or a live post,
never "The Graph supports <chain>."

**Voice:** write in the user's voice. If a `my-writing-style` profile/skill is available,
draft from it. If not, use a clear, confident, developer-respecting The Graph voice —
concrete, not hypey — and mention once that a saved writing-style profile would make future
drafts sound like them. When the user edits the copy, offer once to save what changed to
their `my-writing-style` profile.

## Engagement brief template

Keep it tight — a working doc, not a report.

```markdown
# Chain Developer Engagement: <Chain> × The Graph

## Snapshot
- **Chain:** <chain>
- **Goal of this push:** <drive usage / recruit builders / re-engage / ride a moment>
- **Leading product:** <Subgraphs / Substreams — and why>
- **Timing hook:** <hackathon / release / partner post / none>

## Support check
- **networks-registry:** <services: subgraphs / substreams / firehose> ✅/⚠️
- **Docs (supported-networks):** <matches?> ✅/⚠️

## Where the developers are (ranked)
- **<surface>** — <link> — <why it matters / activity level>

## Ecosystem moment (from X research)
<2–4 sentences: what's happening on this chain right now that we can ride.>

## Data profile (DeFiLlama)
- **Top protocols (TVL):** <list w/ figures>
- **Fees / revenue / volume:** <figures + trend>
- **Source:** <data/ export | DeFiLlama pull date>

## Usage on The Graph (Network / QoS subgraph)
- **Subgraphs on <chain>:** <count> — **queries:** <~volume> — **QoS:** <served/failed, latency>
- **Read:** <"usage booming, join it" | "underserved, be first">

## Top-protocol gap map
| Protocol | TVL | On The Graph? | Angle |
|---|---|---|---|
| <name> | <tvl> | ✅ subgraph / ⚠️ none | <QRT fuel / target pitch> |

## QRT hit-list (ready to send — user posts)
1. **Target:** <@account, post link> — **about:** <what> — **QRT copy:** <ready-to-send quote>
2. …

## Channel copy
### <Primary surface, e.g. Dev X / Discord>
<channel-native post, in the user's voice>

### <Next surface>
<channel-native copy>

## Open questions
<anything unresolved before posting — missing data, unconfirmed support, handles needed>
```

## Notes

- Deliver the brief as a markdown file (via SendUserFile) so the user can edit it and, if
  asked, write it back to the repo. Send it in draft form so they can follow along.
- This skill **drafts** QRTs and posts; it does not auto-publish. Always include the target
  post link so the user can quote-tweet it themselves.
- Never fabricate metrics. DeFiLlama figures come from the `data/` folder or a real pull;
  usage figures come from the subgraph MCP. If a source is unavailable, note it under **Open
  questions** rather than guessing.
- Distinct from `/comarketing-chain` (the initial integration announcement). If the chain is
  being announced as newly supported, use that skill instead.
- This is one of a family of co-marketing skills meant to ship as a plugin — keep it
  self-contained; don't assume org tooling beyond the networks-registry, the docs, DeFiLlama
  data, the subgraph MCP, and (optionally) a writing-style profile.
