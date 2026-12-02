---
name: bd-introduction
description: >
  Introduce The Graph Foundation's points of contact to a user relationship
  inherited from Edge & Node, and answer the questions they raise. Use when BK is
  reaching out to (or replying to) one of the 500+ users whose relationship the
  Foundation is taking over from Edge & Node, and wants a warm note that
  introduces BK, Pedro, and Orjan as the touch points — who to go to for what —
  reassures the user that their service continues unchanged, and addresses any
  additional questions in their message. Detects whether it is a proactive
  first-touch intro or a reply to an inbound note and drafts the right one.
  Triggers on "introduce the touch points", "draft an intro for an Edge & Node
  relationship", "this is one of the handed-over users", "intro BK/Pedro/Orjan",
  "reply to this inherited account", or /bd-introduction.
version: 0.1.0
---

# BD Introduction

The Graph Foundation is taking over 500+ user relationships that Edge & Node previously
managed. This skill turns that handoff into a clean, warm note BK can send: it introduces
the Foundation's three points of contact, makes clear who handles what, reassures the user
that nothing about their service changes, and answers any questions they raised.

**This skill drafts only. It does not send anything.** Return the note in chat for BK to
review, edit, and send himself.

## Two modes (pick by context)

- **Proactive first-touch intro.** BK is opening the relationship. There is no inbound
  message to answer — the note introduces the three contacts, gives the handoff line, and
  invites the user to reach out.
- **Reply to an inbound note.** The user has written in (a question, a reply to an earlier
  intro, a request). The note still introduces the three contacts and holds the continuity
  line, and it also **answers the specific questions they raised** (see routing below).

If it is ambiguous, look for a quoted or pasted inbound message. If one is present, treat
it as a **reply**; if BK only names the user or company, treat it as a **proactive intro**.
When genuinely unsure, draft the proactive intro and note that BK can point it at a
specific inbound message if he has one.

## The three touch points (the remit split)

Introduce all three, and make the split clear so the user knows who to reach for what. Use
these **functional remits**, and the **handles below as given** — do not invent additional
titles, emails, or handles:

- **BK (Brandon Kramer)** — the **main relationship contact**: go-to-market, commercial,
  and marketing. The default person to reach for anything about the relationship overall.
- **Pedro (@pedro_the_graph)** — **product and technical**: Subgraphs, Substreams, Token
  API, Amp, Horizon, integrations, chain support, and migrations. In the sent note, keep it
  short ("product and technical questions"); use the fuller list only to route internally.
- **Orjan (@Web3Slimchance)** — **ecosystem, community, and network**: Indexers, the wider
  community, and anything network- or protocol-side.

If BK wants to add direct emails alongside the handles, he supplies them; do not fabricate
them.

## What every note must land

In BK's warm, plain voice:

1. **The handoff line.** Attribute the change to **internal restructuring at Edge & Node**,
   in one brief, neutral sentence: the Foundation is taking over as the user's direct point
   of contact. Keep it factual and short.
2. **The continuity line.** Nothing about their service changes — same products, same
   access, nothing needed on their end. State this plainly and once.
3. **A clear introduction of the three contacts** and who to go to for what, using the
   remits and handles above. Keep the routing readable, not a directory dump.
4. **A simple next step.** Invite them to reply with anything they need, or offer a short
   call. One ask, not three. (A close is optional; do not pad.)

Hard rules:

1. **Keep the handoff framing brief and neutral.** One sentence: internal restructuring at
   Edge & Node, and the Foundation is now the direct point of contact. Edge & Node continues
   as a core development team in The Graph ecosystem. Do not embellish the reason, speculate
   beyond "internal restructuring," or say anything negative about Edge & Node.
2. **Reassure on continuity without overpromising.** It is true and safe to say their
   service continues and the same products are available. Do **not** invent specifics about
   pricing, contracts, SLAs, roadmap dates, or account details. If the user asks about any
   of those, route the question (below) and flag it for BK rather than guessing.
3. **Answer what you safely can; route the rest.** For a reply, address the questions
   raised. Continuity and "who do I contact" questions can be answered directly. Product and
   technical questions get a helpful pointer to Pedro. Commercial or relationship questions
   sit with BK. Network, Indexer, and community questions go to Orjan. When a question needs
   a fact the skill does not have, say BK will follow up and flag it in the output.
4. **Stay warm, human, and brief.** No over-explaining, no corporate throat-clearing, no
   bullet lists in the sent note. No em dashes (see `STYLE.md`).

## Workflow

### 1. Parse the input

Pull out: the **user's name** and **company** (if given), **which product(s)** they use (if
stated — do not assume), the **channel** (email vs chat app), whether there is an **inbound
message**, and, if so, **every question or concern** it raises. Note their tone (routine,
warm, confused, worried about the change).

### 2. Pick the mode

Inbound message present → **reply**. Only a name/company → **proactive intro**. Match the
length to the channel: email up to ~160 words; LinkedIn / Telegram / Discord under ~90.

### 3. Draft the note

Write in BK's voice using the points and rules above. Pick the closest shape from
`references/reply-templates.md` and adapt it. Structure to aim for:

- **A warm open** — a nod to the relationship (and, for a reply, to what they wrote).
- **The handoff line** (internal restructuring at Edge & Node) and the **continuity line**,
  each stated once.
- **The three contacts and their remits**, with handles, phrased so the user can tell who to
  reach for what without it reading like a form.
- **For a reply: the answers** to their questions, each either addressed on-brand or routed
  to the right person, with any unknowns flagged for BK.
- **One clear next step** (optional short close), and a warm sign-off.

### 4. Self-check before returning

Run the draft against these, and fix anything that fails:

- [ ] Introduces **all three** contacts with the **correct remit split** (BK = commercial/GTM,
      Pedro = product/technical, Orjan = ecosystem/community/network) and the **handles**
      `@pedro_the_graph` and `@Web3Slimchance`.
- [ ] Gives the **handoff line**: internal restructuring at Edge & Node, Foundation now the
      direct contact — one neutral sentence, nothing negative, no speculation.
- [ ] Holds the **continuity line**: service unchanged, same products, no action needed.
- [ ] For a reply: **every question** is either answered or routed, with unknowns flagged —
      nothing invented about pricing, contracts, SLAs, or roadmap.
- [ ] **No fabricated titles, emails, or handles** beyond the two given.
- [ ] Warm, plain, within length for the channel; no bullet lists in the sent note; no em
      dashes.
- [ ] Terminology follows the repo: "The Graph Foundation," "The Graph," "The Graph
      ecosystem" (never "Graph" alone); product names and Indexer/Delegator/Curator
      capitalized. See `STYLE.md`.

## Output to BK

Return, compactly:

- A one-line read of the input (user/company, product if known, channel, and **intro vs
  reply**).
- Which mode was used.
- **The drafted note**, clearly marked as a draft for him to review and send — plus a
  short list of anything he must confirm or fill in before sending (routed/flagged
  questions, optional direct emails).

## Notes and edge cases

- **Unknown product.** If the user's product is not stated, keep the note product-agnostic
  and let the remit split carry the routing. Do not guess what they use.
- **User seems worried about the change.** Lead harder on continuity: same products, same
  access, the Foundation is simply their direct line now, and the three contacts are here to
  help. Keep it calm and short.
- **Question the skill cannot answer** (pricing, invoice, contract, a specific roadmap date).
  Route it to the right person (commercial → BK, product → Pedro, network → Orjan), say BK
  will follow up with specifics, and **flag it in the output** so BK knows to supply them.
- **Warm / long-standing relationship.** Warm the open up and acknowledge the history; hold
  the same handoff and continuity lines and the contact split.
- **Chat channel.** Trim to the short template; keep the three contacts, the handoff line,
  and the continuity line; drop the longer pleasantries.
- **Tense.** For a first-touch intro, "will be taking over" reads naturally; for a reply
  after the handoff is known, "is now your direct point of contact" fits. Match the moment.
- This skill **drafts and returns** — it never sends. BK sends notes himself.
- Reference shapes live in `references/reply-templates.md`.
