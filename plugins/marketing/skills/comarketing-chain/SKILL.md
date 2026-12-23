---
name: comarketing-chain
description: >
  Build a co-marketing brief for a chain / network integration announcement with
  The Graph. Use this whenever a blockchain, L1, L2, rollup, appchain, or network
  is being announced as newly supported by (or integrated with) The Graph's product
  suite — subgraphs and substreams — and you need to plan the announcement. Trigger
  on requests like "co-marketing for <chain>", "we're announcing <chain> support",
  "<chain> just integrated subgraphs/substreams", "help me announce the <chain>
  integration", "draft the <chain> launch post", or any request to coordinate,
  research, or write a joint announcement about a chain now being indexable on The
  Graph. Use it even when the user only says "announce <chain>" without the words
  "co-marketing" — if a network integration is the subject, this is the skill.
version: 0.1.0
---

# Co-Marketing: Chain Integration Announcement

Help plan and draft a co-marketing announcement for a chain / network that is now
supported by The Graph. The deliverable is a single **co-marketing brief** that
gathers the facts, confirms support against canonical sources, spells out what the
integration unlocks for that chain's ecosystem, recommends the best channels, and
includes ready-to-edit copy for X and the other top channels.

Why a brief and not just copy: chain announcements go wrong when a post ships before
anyone confirmed the chain is actually live in the registry, or before we agreed
whether we're amplifying the partner's post or leading with our own. The brief front-
loads those decisions so the copy at the end is trustworthy, not just polished.

## How to work through this

Move through the sections below in order. Ask the questions marked **ASK** before
doing research — the answers change what you research. Don't batch every question into
one wall of text; ask the few that gate the next step, then proceed. If the user
already answered something in their opening message, don't re-ask it — reflect it back
and move on. If a session is unattended (scheduled or the user has stepped away), make
the most reasonable assumption, state it at the top of the brief, and keep going
rather than blocking.

### 1 — Gather the core facts (ASK)

These four are load-bearing; always confirm them:

- **Which product(s) are being enabled by this integration?** The canonical set to
  offer is **Subgraphs** and **Substreams** (a chain can be enabled for one or both).
  If the user names something else (Firehose, Token API, RPC), capture it too — see
  `references/products-and-registry.md` for how each maps to the registry.
- **What is the announcement date?** Note whether it's fixed or tentative — it drives
  the scheduling recommendation and whether there's time to coordinate with the partner.
- **Which channels do we plan to announce on?** Capture what the user already has in
  mind; you'll pressure-test and add to it in section 4. The Graph's core channels are
  X/Twitter, LinkedIn, Discord, and Reddit (see `references/products-and-registry.md`).
- **Is this also the announcement of the chain's initial launch (mainnet / network
  go-live)?** This matters because a "we now index Chain X" post lands very differently
  when Chain X *also* just went live that day (one unified moment) versus a chain that's
  been live for months (the story is "you can finally get data from X the easy way").
    - **If yes:** the announcement can lead with the joint launch moment.
    - **If no:** find out when the chain's mainnet launched — ask the user, and if they
      don't know, research it (web search the chain's mainnet / network launch date).
      Use it for framing ("live since <date>, now fully indexable on The Graph").

### 2 — Confirm support against canonical sources

Do not take "it's supported" on faith — verify, because the announcement's credibility
depends on it and a chain can be mid-integration. Check both:

1. **The networks-registry** (`github.com/graphprotocol/networks-registry`) — the
   machine-readable source of truth. Find the chain's entry (per-chain files live at
   `registry/<chain-id>.json` on `main`; a combined `TheGraphNetworksRegistry.json` is
   published per release) and read its `services` object. The keys tell you exactly what
   is supported: `subgraphs`, `substreams`, `firehose`. Ignore any `sps` key;
   Substreams-powered Subgraphs are no longer supported. Confirm the products the
   user named in section 1 actually appear there.
2. **The Graph docs** (`thegraph.com/docs/en/supported-networks/`) — the human-facing
   confirmation. Cross-check that the chain appears and that the listed support matches
   the registry.

Record the result plainly in the brief: what each source says, and flag any mismatch
(e.g. user says "substreams" but the registry only shows `subgraphs`). A mismatch is
not a blocker to the brief, but it *is* something to surface loudly so nobody announces
support that isn't live yet. See `references/products-and-registry.md` for the field
details and lookup tips.

### 3 — Advantages unlocked for the chain's ecosystem

The heart of the announcement. Frame the value from the perspective of a developer
*building on that chain* — what can they do now that they couldn't (easily) do before?
Draw on the chain's actual ecosystem: if it's a DeFi-heavy chain, lead with indexing
DEXs / lending / perps data; if it's a gaming or NFT chain, lead with that. Be concrete.

Generic-but-true advantages to draw from (make them specific to the chain, don't just
list them): open, decentralized access to the chain's data without running your own
infrastructure; fast, reliable queries for dapps and analytics; substreams for
high-throughput / real-time streaming and backfills; a path off brittle custom indexers
and RPC-scraping; joining an ecosystem of thousands of subgraphs and tooling. See
`references/products-and-registry.md` for canonical messaging to adapt.

### 4 — Recommend the best channels

Take the channels the user proposed in section 1 and turn them into a recommendation.
Consider the chain's own community (where does *their* audience live — a chain with a
big Discord or an active X presence changes the mix), the product (substreams skews to
a more technical, data-engineering audience; subgraphs to app developers), and the
announcement type (joint launch moment vs. steady-state support). Recommend a primary
channel and a supporting set, and say briefly why. Don't just echo the four defaults —
justify the ranking for *this* chain.

### 5 — Co-marketing coordination

Two things to settle, because "co-marketing" means someone else is posting too:

- **Which team did they do the integration with?** Chain integrations are usually built
  with one of The Graph's core developer teams or ecosystem partners (e.g. Edge & Node,
  StreamingFast, Pinax, Semiotic, GraphOps). Identify the team — ask if unclear — because
  they often want to be tagged / credited and may publish their own technical post.
- **Do we co-market *their* announcement?** Determine whether the chain (the partner) is
  also announcing, and if so, plan the amplification: are we quote-posting their launch,
  publishing in parallel with a shared time, tagging each other, cross-posting in
  Discords? Note the plan and any handles/links needed. If the partner isn't announcing,
  say so and treat this as a Graph-led post.

### 6 — Create the social design asset

Every chain announcement ships with a branded co-marketing image — the "<Partner> +
The Graph" card that goes out with the posts. **These cards are a blend, not a fixed
background:** the partner's brand (color + brand artwork) fills the **left / top-left**,
The Graph's deep-purple + circuit-line pattern fills the **right / bottom-right**, and the
two transition across the middle. The partner logo / `+` / The Graph lockup is centered.
Integrating the partner's brand on the left is the whole point — a card that's only The
Graph's pattern with a logo on top is wrong.

1. **Study the real cards first.** Open 3–4 in `design/comarketing/` (in the graph-gtm-kit
   repo) with different brand colors — e.g. `arbitrum.jpg`, `tron.jpg`, `stellar.jpg`,
   `katana.jpg` — to see how the partner's color and artwork own the left while The
   Graph's circuit owns the right. Read `references/design-asset-spec.md` for the full
   spec. (`partner-template.jpg` is only the blank Graph-side pattern plate — not a
   finished card on its own.)
2. **Get the partner's brand inputs.** From the partner's brand / press / media kit
   (search "<partner> brand kit", or try `/brand`, `/press`, `/media`), collect: **2–3
   brand hex colors** (a primary + a bright accent), the **logo** (white knockout
   preferred), and ideally a **brand texture / illustration / key visual** to use as the
   left-side artwork. Use WebFetch/WebSearch; if a source blocks automated fetching (e.g.
   Brandfetch 403s), fall back to the partner's newsroom/brand page or ask the user to
   drop the assets in — don't use other fetch methods. If the logo is a colored transparent
   PNG, run `scripts/recolor_white.py` to knock it out to white.
3. **Render the card** with the bundled blend template + script:

   ```bash
   python scripts/compose_card.py \
     --logo   "/path/to/partner-white-logo.png" \
     --out    "./<chain>.jpg" \
     --brand1 "#08140d" --brand2 "#0e3a22" --glow "#00C805" \   # partner colors: left, mid, glow
     --art    "/path/to/partner-brand-art.png"                  # optional; best parity with the set
   ```

   (Requires Playwright + Chromium.) The template already wires in The Graph's circuit
   layer (`assets/graph-circuit.png`) and lockup. Tune `--brand1/2/glow` to the partner's
   palette and `--logo-height` for balance; `--art` is optional but is what makes the card
   feel co-branded rather than color-only.
4. **QA against the set.** Put your card next to 2–3 real ones and check the balance — the
   left clearly reads as the partner's brand, the right is The Graph's circuit/purple, the
   blend is smooth, and the logo stack is centered and crisp. Iterate on colors/artwork/
   sizing. Name it `<chain>.jpg`.

**For a higher-quality, more richly-branded card, hand it to Claude Design.** The scripted
template is the fast, automated route and nails the layout and the Graph side, but a color
gradient + logo can look flat on the partner (left) side versus cards built with the
partner's real brand artwork. Claude Design (Anthropic's design product) turns a prompt +
reference assets into a polished graphic and does the branded left side far better. When the
partner side needs to really sing, prepare a **submission package** instead of (or in
addition to) the scripted card: a short design brief with a ready-to-paste prompt, plus the
assets — partner white logo, partner brand-color logo/art + hex colors, The Graph circuit
pattern (`assets/graph-circuit.png`) and white lockup, 2–3 reference cards from
`design/comarketing/`, and the scripted draft as a starting point. Tell the user they can
drop that folder into Claude Design to generate the final image.

Deliver the image (and/or the Claude Design package) alongside the brief, and reference it in
the brief's **Design asset** section. If the partner brand assets couldn't be found, still
produce the brief and note the asset as a blocker under **Open questions**.

### 7 — Assemble the brief and write the copy

Produce the brief using the template below. The copy section is the payoff: include a
ready-to-edit **X/Twitter** post (or short thread) plus copy for the **other top
channel(s)** you recommended in section 4 — channel-native, not one post reflowed. Match
the products confirmed, the advantages from section 3, the launch framing from section 1,
and the partner coordination from section 5 (tags, links).

**Voice:** write the copy in the user's voice. If a `my-writing-style` profile / skill is
available, draft from it. If not, use a clear, confident, on-brand The Graph announcement
voice — concrete and developer-respecting, not hypey — and mention once that you can set
up a saved writing-style profile so future drafts sound like them. When the user edits the
copy or corrects the voice, offer once to save what changed to their `my-writing-style`
profile.

## Brief template

Use this structure. Keep it tight — this is a working doc, not a report.

```markdown
# Co-Marketing Brief: <Chain> × The Graph

## Snapshot
- **Products enabled:** <Subgraphs / Substreams / …>
- **Announcement date:** <date + fixed/tentative>
- **Also the chain's launch?** <yes → joint moment | no → mainnet live since <date>>
- **Integration team:** <Edge & Node / StreamingFast / Pinax / … >
- **Co-marketing the partner's post?** <yes: plan | no: Graph-led>

## Support check
- **networks-registry:** <chain-id found? services: subgraphs / substreams / firehose> ✅/⚠️
- **Docs (supported-networks):** <listed? matches?> ✅/⚠️
- **Flags:** <any mismatch or "not yet live" caveats — or "none">

## What this unlocks for the <Chain> ecosystem
<3–5 concrete, chain-specific advantages for developers building on this chain.>

## Recommended channels
- **Primary:** <channel> — <why>
- **Supporting:** <channels> — <why>
- **Coordination:** <tags, cross-posts, timing with partner>

## Design asset
- **File:** `<chain>.jpg` (1920×1080, matches design/comarketing library) — attached
- **Partner brand kit:** <source URL> — logo: <white/knockout variant used>, colors: <hex>
- **Status:** ✅ created / ⚠️ blocked (brand kit not found)

## Copy

### X / Twitter
<ready-to-edit post or short thread, in the user's voice, including tags/links>

### <Next top channel, e.g. LinkedIn / Discord>
<channel-native copy>

## Open questions
<anything unresolved the user needs to decide before publishing>
```

## Notes

- Deliver the brief as a markdown file (via SendUserFile) so the user can edit it, and,
  if they asked, write it back to their repo. Send it even in draft form so they can
  follow along.
- If the support check fails (chain not in the registry, or products don't match what the
  user claimed), do not silently proceed — put it under **Flags** and in **Open questions**.
  It's better to catch "we're about to announce support that isn't live" here than after
  the post ships.
- This skill is one of a family of co-marketing skills and is meant to be distributed as a
  plugin, so keep it self-contained and don't assume any org-specific tooling beyond the
  networks-registry, the docs, and (optionally) a writing-style profile.
