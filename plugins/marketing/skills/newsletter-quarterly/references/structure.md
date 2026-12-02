# Newsletter structure

The canonical section order, and the house pattern inside each. Mirror the previous issue
rather than improving on it. Subscribers navigate by shape.

---

## Section order

1. Title and opening paragraph
2. `### Q<n> <year> Highlights` — bulleted
3. `### Community Updates` — prose blocks with CTAs
4. `### ✨ Product Launches, New Features & Improvements` — bulleted
5. `### ⛓️ New Chain Integrations`
6. `### 📊 Network Metrics`
7. `### 📖 Fresh Content`
8. `**ICYMI**`
9. `### 📺 Community Events and Office Hours`
10. `### 🎙️ Podcasts and Newsletters`
11. `### ✨ Core Developer Teams`
12. `### 🌍 Events`
13. `### 🌐 Community and Ecosystem DAOs`
14. Closing line and sign-off

Sections 9, 10 and 13 are largely evergreen and carry forward, with links regenerated.

---

## 1. Title and opening

A thematic title naming the quarter's throughline, not "Q2 Newsletter". Two short paragraphs:
the first says what the quarter was about and names three or four concrete things; the second
finds the non-obvious observation.

The second paragraph is where the letter earns attention. Look for the thing that was not
planned: independent teams converging on one architecture, the community shipping something
nobody assigned, a pattern across unrelated launches.

> **Example**
>
> *Payments, Agents, and the Data Services Layer*
>
> The Graph spent Q2 turning the 2026 roadmap into shipped infrastructure. Machine-native
> payments went live at the gateway with x402. The four governance proposals behind Indexing
> Payments cleared the Council. [...]
>
> The clearest signal of the quarter is what the ecosystem did with all of it without being
> asked: community data services on Horizon, an independent x402 adoption study, and ten
> hackathon projects that independently converged on the same architecture.

## 2. Highlights

Six to nine bullets, each **bolded lead** then one clause of substance. Write these last,
pulled from the finished body. Order by significance, not chronology. Every bullet must be a
thing that happened, not a thing in progress.

## 3. Community Updates

Three to six prose blocks. Each is a bolded heading, two or three short paragraphs, and a
`[Read more →](url)` CTA. This is the only section with room to explain, so use it on the
items that need context: governance outcomes, a payments primitive, a programme change.

Include an events block covering conferences and hackathons in the window.

Handle unwelcome news here too. State it plainly, link the source, do not editorialize, and
mark the block in the review header so the owner can decide whether to cut it.

## 4. Product Launches, New Features & Improvements

One line of framing, then bullets. **Bolded product or version name**, then what it does and
why it matters. Include version numbers where they exist. Link to docs or the announcement.

Order roughly by audience size: things most developers touch first, infrastructure operators
last. Small operational improvements are worth including when they are load-bearing (a
release that cuts sync time, a correctness fix in a reorg path); Indexers read this section
closely.

## 5. New Chain Integrations

A table: chain, and which products now support it. Then a sentence on who operates the
endpoints, and any infrastructure work that is not a new chain.

Every row comes from `networks-registry/`. Include the line telling the reader the registry
is canonical, and a note in the header block warning against editing these rows without
re-checking it.

| Chain | Support added |
|---|---|
| **X Layer** | Subgraphs, Firehose and Substreams |
| **MegaETH** | Firehose and Substreams |

## 6. Network Metrics

If an external research report covers the quarter, build on it as prior issues did. If none
exists, say so in a callout, then use figures The Graph published itself, each with its own
as-of label, and tell the owner to swap in internal numbers.

Never present a figure reused across several posts as a fresh measurement. If three posts all
say "1.27 trillion queries as of early 2026", that is one measurement quoted three times.

An honest, unflattering data point beats no data point, as long as it comes with context and
a link. A baseline the next issue can be measured against is worth more than a round number.

## 7. Fresh Content

Every blog post published in the window: linked title on one line, one-sentence summary on
the next, blank line between. Chronological.

Add a **From Edge & Node** subsection for their posts in the window, and a
**Publishing shortly** note for drafted-but-unpublished pieces, so the owner can decide
whether to hold them for the next issue.

Post titles are quoted verbatim, including spellings that differ from house style.

## 8. ICYMI

Community-built projects, tools and initiatives. Bulleted, each with a one-line description
and a forum link. This section is usually the most under-served and the most appreciated;
the material is on the forum and nowhere else.

## 9-10. Office Hours, Podcasts and Newsletters

Evergreen. Carry forward from the previous issue, refresh cadence and times, and add a line
on what recent sessions covered where you know it. Regenerate every tracking link.

## 11. Core Developer Teams

One line pointing at the forum category, then a bulleted list of each team with month-linked
updates. Note in the review header which teams did not post, so the owner can chase them.

Add a governance line covering Council meetings in the window, with each meeting linked.

## 12. Events

Past events in the window as a bullet list. Then upcoming events, only where confirmed.

`thegraph.com/events` has been unreliable. Do not link it or take dates from it.

## 13. DAOs

Evergreen. BuildersDAO and InfraDAO, one paragraph each. Regenerate join links.

## 14. Closing

The standing sign-off, unchanged from the previous issue, then **The Graph Foundation**.

---

## Header block

Above the letter, and stripped before sending.

```markdown
> **Draft for review.** Covers <window>. <why that window>
>
> **Style:** <the house rules applied>
>
> ### ✅ Settled in review
> - **<decision>** <reasoning, so it is not relitigated next quarter>
>
> ### ⚠️ Still open
> | # | Item | Why |
> |---|---|---|
> | 1 | <specific, actionable> | <enough context to resolve it> |
>
> **Chain support** verified file by file against `context/networks-registry/registry/`.
```

Start with everything in **Still open**. As the user answers, move each line to **Settled**
with the reasoning attached. By send time, Still open should be short and genuinely blocking.

## Appendix

```markdown
## Appendix: items researched but not published

| Item | Why it is not in the draft |
|---|---|
| <item> | <weak sourcing / not launched / already ran / decision to hold> |
```

Include: things that did not launch despite prep work, stories with one source too few,
items already published in the prior issue, community criticism surfaced but not addressed,
and any research trap that cost time. This appendix is what stops the next quarter
re-researching the same dead ends.
