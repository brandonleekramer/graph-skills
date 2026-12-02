# Source map — where each section's facts come from

Two passes. **Local first**, because the repo is authoritative on chain support and often
holds announcement copy before it is public. **Web second**, for everything the repo cannot
see: published posts, forum activity, governance outcomes, events, metrics.

---

## Pass 1 — the graph-gtm-kit repo

### Canonical files, read every time

| Path | What it governs |
|---|---|
| `STYLE.md` | Voice, capitalization, banned emojis, the no-dates rule, GRT handling |
| `strategy/channels.md` | Handles for tagging, which core dev owns which product |
| `CLAUDE.md` | Repo conventions and precedence between the canonical files |
| `strategy/pillars.md` | Narrative codes (N1 Composable Standards, N2 AI-Native Data, N3 Verifiable Data) and the B2C/B2B split |
| `strategy/products.md` | Per-product "do not claim" lists. Check before writing any product line |
| `strategy/content-types.md` + `content/socials/x-calendar-*.md` | The content taxonomy and the recent weekly calendars, a good checklist against what actually shipped |
| `TODO.md` | What is `@blocked`. A blocked item is not a launch |

### Chain support — the only acceptable source

```bash
# per-chain services, verified one file at a time
cd context/networks-registry/registry
python3 -c "
import json
d = json.load(open('eip155/<chain>.json'))
print(d.get('shortName'), d.get('caip2Id'))
print({k: v for k, v in d.get('services', {}).items() if v})
"

# what changed in the window
cd context/networks-registry
git log --since=<start> --until=<end> --diff-filter=A --name-only \
  --pretty=format:'%ad|%s' --date=short -- registry/
git log --since=<start> --until=<end> --pretty=format:'%ad %s' --date=short \
  | grep -vi 'generate registry\|bump version'
```

An empty `services.subgraphs` array means Subgraphs are **not** supported on that chain, no
matter what a blog post says. Deprecations show up here too; the newsletter usually skips
them, but know they happened before someone asks.

### What shipped, from submodule history

```bash
cd context/substreams && git log --since=<start> --until=<end> \
  --pretty=format:'%ad %s' --date=short | grep -i 'prepare release'
cd context/substreams && sed -n '1,80p' docs/release-notes/change-log.md
```

`context/substreams/docs/` carries product documentation ahead of the marketing copy, which
is often the most precise description of a feature available anywhere.

### Where announcement copy hides

| Path | Typically holds |
|---|---|
| `drafts/` | Blog drafts, X post sets, announcement copy, often pre-publication |
| `context/<product>/` | Product overviews, playbooks, launch copy (`x.txt`, `discord-message.txt`) |
| `context/events/<event>/` | Hackathon winners, tracks, social copy packs, prize tiles |
| `context/developer-skills/*/` | Skill packs: `CHANGELOG.md` for what shipped, `EVAL.md` for defensible numbers |
| `context/collections/` | Curated Subgraph and Substreams collections |
| `case-studies/` | Published customer proof points |
| `crons/content/` | Scheduled agent output; useful for dating things |
| `internal/` | Git-ignored working material. Read it, but do not assume it is public |

### Repo-wide performance note

`context/substreams/` and `context/networks-registry/` are full clones. A repo-wide `grep`
across them will time out. Scope every search to specific directories.

---

## Pass 2 — the web

Hand this to a research subagent if one is available. The sourcing is broad and the
transcript is long; the main thread only needs the findings.

### The brief

Cover the confirmed window, with a source URL and a precise date for every item:

1. **Blog posts** on `thegraph.com/blog` — title, URL, one-line summary, date.
2. **Quarterly or community call** — recording, date, topics.
3. **Governance** — Graph Council meeting minutes, GIPs reviewed or approved, dispute
   threads (GDR-*), Horizon milestones. `forum.thegraph.com/c/governance-gips/17`.
4. **Core dev updates** — `forum.thegraph.com/c/core-team-updates/29`. Edge & Node,
   StreamingFast, GraphOps, Pinax, Semiotic Labs, The Guild, Wonderland, Geo. Note which
   teams did *not* post.
5. **Product launches** across Subgraphs, Substreams, Firehose, Token API, Amp, Tycho,
   Graph Horizon, MCP servers, agent skills, x402, ERC-8004.
6. **New chain integrations** — cross-check every one against the registry before publishing.
7. **Events** attended and upcoming.
8. **Metrics** — any published figure, with its exact wording and as-of date.
9. **Grants and ecosystem funding**, including pauses and programme changes.
10. **Anything else** — acquisitions, integrations, customer wins, case studies, notable
    community builds.

### Rules to hand the researcher

- Never fabricate. "No sources found" is a valid and useful answer.
- Every claim gets a URL.
- Separate VERIFIED from COULD NOT VERIFY explicitly, and end with the unverified list.
- Check dates hard; searches surface 2024 and 2025 content for 2026 queries.

### Adjacent sources worth a look

- `edgeandnode.com` — Edge & Node publish product and thought-leadership posts that belong
  in Fresh Content. Their index does not expose per-post URLs, so direct links need chasing.
- Community forum categories — some of the strongest ICYMI material is community-built and
  will never appear in an official channel.

---

## Mapping sources to sections

| Newsletter section | Primary sources |
|---|---|
| Highlights | Derived last, from the finished body |
| Community Updates | Forum governance + core dev updates, blog, events |
| Product Launches | Core dev updates, submodule changelogs, `drafts/`, `context/` |
| New Chain Integrations | `networks-registry/` only, cross-checked against announcements |
| Network Metrics | Published figures with as-of labels; internal numbers if the owner has them |
| Fresh Content | `thegraph.com/blog` + `edgeandnode.com` in the window |
| ICYMI | Community forum threads, community-built tools |
| Office Hours / Podcasts / DAOs | Carried forward from the previous issue, links regenerated |
| Core Developer Teams | `forum.thegraph.com/c/core-team-updates/29` |
| Events | Core dev updates and event sites. Not `thegraph.com/events`, which is stale |
