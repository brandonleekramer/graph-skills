---
name: newsletter-quarterly
description: >
  Produce The Graph's quarterly ecosystem newsletter end to end: scope the reporting window
  against the last issue, mine the graph-gtm-kit repo and its submodules for what actually
  shipped, research thegraph.com/blog and forum.thegraph.com for everything the repo cannot
  see, draft to the canonical section structure, and deliver with a review block that
  separates settled decisions from open questions. Use this whenever the user asks for "the
  quarterly newsletter", "the Q1/Q2/Q3/Q4 newsletter", "the ecosystem update", "the community
  newsletter", a recap of the quarter, or says something like "write the newsletter like last
  quarter's" and links a prior issue. Also use it for a monthly or ad-hoc ecosystem roundup,
  since the sourcing and verification work is identical and only the window changes. Reach for
  it even when the user frames the ask as simply "summarize what shipped" over a multi-week
  period, because the value here is the sourcing discipline, not the prose.
---

# /newsletter-quarterly — The Graph Quarterly Newsletter

The newsletter is an inventory, not an essay. Its job is to tell subscribers what actually
happened across the ecosystem in a period, with enough specificity that a developer can act
on it and enough honesty that an Indexer trusts it.

The writing is the easy part. The work is in two places: **finding out what genuinely
shipped**, which is scattered across a repo, a forum, a blog, several submodules and a
handful of core dev updates; and **being straight about what did not**, which is where most
newsletters quietly go wrong.

## When to use
- The user asks for a quarterly, monthly, or ad-hoc ecosystem newsletter or roundup.
- The user links a prior issue and says "like this one."

## When NOT to use
- A single product launch → that is `/gtm-blog` and `/gtm-socials` in `marketing`.
- A chain integration announcement → `/comarketing-chain`.
- BD or pipeline reporting → `research`.

---

## Step 1 — Pin the window before anything else

Newsletters slip. A letter labelled "Q1" can go out late and swallow events from the next
quarter, which means **the label on the last issue does not tell you where the last issue
actually stopped**. Getting this wrong is the single most expensive mistake here, because it
either duplicates content subscribers already read or drops a launch entirely.

So before researching:

1. **Read the previous issue in full.** Ask for it if it was not provided. Note the newest
   item in it, not the quarter it claims to cover. That newest item is your true floor.
2. **Confirm the window with the user**, naming both the calendar quarter and the spillover
   you propose to include. Say what you found: "the last letter was labelled Q1 but carries
   items through July, so this one starts from X."
3. **Check for overlap** once you have a content list. Anything already published in the
   prior issue is cut, or explicitly framed as an update rather than news.

Do not skip the confirmation even if the calendar quarter seems obvious. It takes one
question and it protects the whole draft.

## Step 2 — Mine the repo first, then the web

The repo knows things the web does not, and it is authoritative on the one thing that gets
published wrong most often: which chains are supported by which product. Work outward from
what you can verify locally.

Read `references/source-map.md` for the full list of paths, submodules and git commands.
The short version:

- **`context/networks-registry/`** is the only acceptable source for chain support. Read the
  per-chain JSON `services` field, per chain, every time.
- **Submodule git logs** (`context/substreams/`, `context/networks-registry/`, `docs/`) tell
  you what shipped and when, with no marketing spin.
- **`drafts/` and `context/`** hold announcement copy, blog drafts and product context that
  often predate the public post.
- **`STYLE.md`, `strategy/channels.md`, `strategy/`** govern voice, tagging and what is safe to claim.

Then research the web for what the repo cannot see: published blog posts, forum core dev
updates, governance minutes, GIP outcomes, events, and metrics. If a research subagent is
available, hand it the brief in `references/source-map.md` rather than searching inline; the
sourcing is broad and the transcript is long.

## Step 3 — Treat absences as findings

The instinct when a section has no news is to pad it or quietly drop it. Both are worse than
the truth, and the truth is usually more useful.

If the previous issue had a quarterly call recording and this quarter had no call, that is
worth knowing. If the metrics section used to lean on an external research report that no
longer exists, the newsletter owner needs to decide what replaces it, and they can only do
that if you surface it. If no new Council members were appointed, saying so costs nothing
and prevents someone hunting for a link that was never going to exist.

Carry every absence into the review block as an explicit line. Never leave a section silently
thinner than last time without saying why.

## Step 4 — Draft to the canonical structure

Read `references/structure.md` for the section order, the house patterns within each section,
and worked examples. Mirror the previous issue's structure rather than improving on it;
subscribers navigate by shape, and a redesign is a separate conversation.

Voice, per `STYLE.md`:

- **Third person throughout.** The Foundation exception permitting "we" exists, but the
  newsletter has not used it, so do not introduce it.
- The Graph always capitalized, both words. Subgraphs, Substreams, Indexers, Curators,
  Delegators, Gateway Operator capitalized. `web3` and `dapps` lowercase.
- `on-chain` and `off-chain` hyphenated. Blog titles keep their published spelling verbatim
  even when it differs, because a title is a citation.
- No em dashes. No `$` on GRT and no price framing. No specific dates for anything
  forward-looking. Avoid 📈📉💰🚀🤑🚨👇.
- "Integrate with" or "collaborate with", never "partner with".

## Step 5 — Ship the review block, not just the draft

The deliverable is a markdown file in `drafts/newsletters/` with a header block above the
letter. That block is what makes the draft usable by someone who was not in the research, and
it has two parts:

**Settled in review** — decisions already made, recorded so nobody relitigates them next
quarter. This section grows as the user answers questions; each answer moves a line from open
to settled with the reasoning attached.

**Still open** — the specific things a human must resolve before sending, each with enough
context to act on. Keep it short and genuinely blocking. A twelve-item list gets skimmed; a
four-item list gets done.

Then an **appendix of researched-but-not-published items**, each with the reason it was cut.
This is the part people are surprised by and then come to rely on. It stops the same weak
story being re-researched every quarter, it flags the ones that would be publishable with one
more source, and it records the traps (see `references/verification.md`) that cost time.

Deliver the file, and if the repo is mounted, save it to `drafts/newsletters/`.

---

## Verification, in one place

Read `references/verification.md` before drafting. It carries the hard rules and, more
usefully, the specific traps this workflow has already hit: forum listing dates that are not
creation dates, an old post that resurfaces with a recent date, a stale events page, blog
pagination that 404s, and per-campaign tracking links that must never be copied forward.

The three rules that matter most:

1. **Chain support comes from `networks-registry/` and nowhere else.** Not from a blog post,
   not from a forum update, not from memory.
2. **No number ships without a source and an as-of label.** A figure reused across three blog
   posts is one measurement quoted three times, not a fresh one; label it as of when it was
   measured.
3. **Every claim carries its URL** into the draft or the appendix, so the next person can
   re-check it without redoing the search.

## Output

`drafts/newsletters/<qN>-<year>-newsletter.md`, structured as:

```markdown
# The Graph <Qn> <Year> Newsletter

> Draft for review. Covers <window>. <one line on why that window>
> Style: <the house rules being applied>
>
> ### ✅ Settled in review
> - <decision, with the reasoning>
>
> ### ⚠️ Still open
> | # | Item | Why |
>
> Chain support verified against context/networks-registry/registry/.

<the letter itself, per references/structure.md>

## Appendix: items researched but not published
| Item | Why it is not in the draft |
```

## Guardrails
- Nothing ships with an unverified number, and nothing about chain support ships without the
  registry open.
- Absences get stated, not hidden.
- Community criticism of the protocol that is live on the forum is worth knowing about, but
  the newsletter is not where the Foundation answers it. Surface it in the appendix and let a
  human decide.
- Tracking links from the previous issue are per-campaign. Flag them for regeneration; never
  copy them forward.
- Stop at the review block. The newsletter goes out from a human, not from here.

## Next
Once the letter is approved, the same research feeds `/gtm-socials` for the derivative posts
and the monthly X recap article. Nothing gathered here should only be used once.
