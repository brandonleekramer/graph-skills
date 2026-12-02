# Reference — Brand Assets & Writing Style

Skills MUST comply with the repo's canonical style and content rules. The repo-root files
are authoritative; this reference is a working summary of the highest-impact rules and a
map to the brand assets. **When anything here is thinner than the source, `STYLE.md` wins.**

## Canonical governance files (repo root)
- `STYLE.md` — full style guide (READ IT for anything nuanced). This file summarizes it.
- `CLAUDE.md` — terminology + hard content rules (never fabricate stats; verify chain
  support against `networks-registry/`; use `llms.txt` product descriptions as canonical).
- `GLOSSARY.md` — official terminology and definitions.
- `strategy/mission.md` / `strategy/roadmap.md` / `strategy/pillars.md` — mission, OKRs, 2026 roadmap, messaging pillars (align messaging).

## Referencing The Graph (from STYLE.md)
- Always "**The Graph**" — both words capitalized, every position, never "Graph" alone.
- "**The Graph Network**" is the brand name of the decentralized network; lowercase
  "decentralized network" mid-sentence.
- The Graph **is a protocol, not a platform.** Never brand it "The Graph Protocol" or
  "Graph Protocol." It may be *described as* a protocol; it is not *branded* one.
- Short descriptions: "the indexing and query layer of web3"; "a web3 protocol for indexing
  and querying blockchain data with GraphQL."

## Voice & pronouns (critical for social/blog)
- **Never use "we" or "our"** in The Graph's voice (e.g. @graphprotocol accounts). Use
  second person / imperative instead. *Exception:* official Foundation blog posts (not
  social) may use "we" for that team.
- Contributors work **on** The Graph, never **for** it. No one "works at" The Graph and
  there is no "The Graph team." Core devs: Edge & Node, Pinax, Geo, StreamingFast, The
  Guild, Semiotic Labs, GraphOps, Wonderland. Core subgraph dev: Messari.
- **The Graph Foundation ≠ The Graph.** The Foundation stewards the ecosystem, issues
  grants, supports the community.
- **No "partnership."** Nobody can partner with a permissionless protocol — say "integrate
  with" or "collaborate with."

## Roles & product names (capitalization)
- Capitalize the three core roles: **Indexers, Curators, Delegators** — but lowercase the
  verbs (indexing, curating, delegating). Also capitalize **Gateway Operator** and
  **Fisherman**. Rewards to Indexers = "**Indexing rewards**" (never "Indexer rewards").
- "subgraph developers" is NOT capitalized (it's a generalized job title).
- Products: **Subgraphs**, **Substreams** (always capitalized + pluralized),
  **Token API**, **Amp** (never "AMP"), **Tycho**,
  **Horizon**. **Subgraph Studio** and **Graph Explorer** are never preceded by "the."
  "the upgrade Indexer" is lowercase; "Graph Node" (or `graph-node` in technical writing).

## GRT (regulatory-sensitive)
- GRT is "the native work utility token of The Graph Network."
- **No `$` symbol.** GRT **≠** The Graph (not interchangeable). **Never** use "airdrop" for
  sending GRT. Avoid any price/speculation/asset framing.

## web3 terminology
- `web3` (lowercase), `dapp`/`dapps` (never "dApps"/"DApps"), `GraphQL`, `tokenomics`,
  `on-chain`/`off-chain` (with a dash).

## Dates
- **Never state a specific date** in external-facing comms (esp. launches). Keep it vague
  but avoid "coming soon." (Internal Notion `Post Date` scheduling is fine — this rule is
  about published copy.) Only exception: a date the whole company has aligned on.

## Social copy — emoji caveats (from STYLE.md)
- **Avoid:** 📈 📉 💰 🚀 🤑 🚨 (price/financial-advice/controversial), and 👇 or any
  finger-pointing (anthropomorphizes the protocol; rude in some cultures).
  Prefer 📊 / 🌱 for trends/growth, ⬇️ / ⤵️ instead of 👇, 🧑‍🚀 for a neutral person.
- Avoid gendered emojis (exception: a specific named person).
- **Never** position a web2 brand's web3 adoption as validating/legitimizing The Graph.

## Hard content rules (from CLAUDE.md)
- NEVER fabricate query volumes, TVL, chain counts, or user numbers.
- Chain/network support: verify against `networks-registry/registry/…` `services` field only.
- Never invent product features; use `llms.txt` / `products/<product>.md` as canonical.

## Brand assets — local repo (`graph-gtm-kit/design/`)
| Path | Contents |
|---|---|
| `design/logos/` | The Graph logo lockups + marks (SVG/PNG): wordmark, logomark, GRT symbol, light/dark. |
| `design/colors/` | Primary + Secondary palettes; `The Graph color palette.png`. |
| `design/typography/` | Euclid Circular A (official), Poppins (alternative). |
| `design/icons/` | Product glyphs: `icon-subgraphs.png`, `icon-substreams.png`, `icon-token-api.png`, `icon-amp.png`, `icon-tycho.png`, plus json-rpc. |
| `design/blog-headers/` | Example past blog headers (reference for style/dimensions). |
| `design/illustrations/` | Hero graphics + key art. |
| `design/web3icons/` | Chain/protocol icons. |
| `design/templates/` | Reusable source templates (currently sparse — add exports here). |
| `design/social/` | Channel social templates (currently sparse — outputs land here). |
| `design/brand-kit/the-graph-brand-kit.zip` | Full brand kit export. |
| `design/gds/` | Graph Design System submodule — canonical tokens, components, colors, typography. |

Also see `design/COLORS.md` and `product-colors.md` for hex values.

## Filename convention for new assets
Lowercase-hyphenated, descriptive: `the-graph-<topic>-<variant>-<light|dark>.<ext>`
(e.g. `horizon-data-services-header-dark.png`). Drop outputs into the matching
`design/` subfolder. Note licensing constraints (esp. fonts) in a `NOTES.md`.
