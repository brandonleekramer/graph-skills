---
name: triage-liquid-staking
description: >
  Triage an inbound message from someone interested in GRT liquid staking or the
  stGRT vault. Use when BK pastes a message from a GRT holder, delegator, fund,
  exchange, or institution asking about staking GRT, earning yield on GRT, the
  liquid staking vault, or stGRT — and wants a reply that directs them to the right
  path. Two paths: (1) if the sender mentions 1M+ GRT or is clearly institutional
  scale, offer a meeting to discuss; (2) otherwise, point them to the public vault
  at https://vault.thegraph.com/ with value props and legally compliant language.
  Triggers on "triage this staking ask", "someone wants to stake GRT", "liquid
  staking inquiry", "stGRT interest", "respond to this staking message", "vault
  inquiry", or /triage-liquid-staking.
version: 0.1.0
---

# Triage Liquid Staking

Turn a single inbound liquid staking inquiry into a clean, on-brand reply BK can
send. The vault is live in beta at **https://vault.thegraph.com/** and the skill
routes inquiries into one of two paths depending on scale.

**This skill drafts only. It does not send anything.** Return the reply in chat for
BK to review, edit, and send himself.

## Inputs to expect

BK pastes a message from someone interested in **GRT liquid staking, stGRT, or the
vault**. Common shapes: a **"how do I stake GRT?"** question, a **"tell me about
stGRT"** ask, a **fund or institution inquiring about large-scale participation**,
an **existing delegator exploring liquid staking**, or a **DeFi user asking about
yield on GRT**. The message may arrive via email, LinkedIn, Telegram, Discord, X,
or forum DM.

The single most important thing to detect: **does the message mention a specific
GRT amount of 1 million or more, or does the sender clearly represent institutional
scale** (fund, exchange, custodian, treasury, DAO with significant holdings)? That
determines which path the reply takes.

If the channel isn't obvious from what BK pastes, match the reply length to email by
default and note that he can trim it for a chat app.

## The two paths

### Path A: Standard (under 1M GRT or no amount mentioned)

Direct them to the public vault and highlight what makes liquid staking compelling.
The reply should:

1. **Point them to the vault.** Direct them to **https://vault.thegraph.com/** where
   they can stake GRT and receive stGRT through the beta interface.
2. **Outline value props** — adapt from the list below based on what seems most
   relevant to the sender's profile:
   - **Liquidity without sacrifice.** Stake GRT and receive stGRT, a liquid ERC-20
     that represents your staked position. No more choosing between earning and
     flexibility.
   - **Simplified staking.** A single-interface vault replaces the complexity of
     choosing individual Indexers or managing delegation across data services.
   - **DeFi composability.** stGRT is designed to be usable across DeFi — as
     collateral, in liquidity pools, and across yield strategies as integrations
     roll out.
   - **Foundation-managed delegation.** The Graph Foundation manages the staked GRT
     to support Indexers and data services across the network, so participants
     benefit from professional delegation.
   - **A named curator.** RockawayX/Statera/VMC curates and operates the vault. The Graph
     Foundation manages how it is curated, and The Graph Council owns the vault.
     (Avantgarde Finance, the first curator, has wound down. Do not name it.)
3. **Offer to answer follow-up questions.** Keep the door open for further
   conversation.

### Path B: Large holder (1M+ GRT mentioned or institutional scale)

Offer a meeting instead of just pointing to the vault. The reply should:

1. **Acknowledge the scale of interest.** Show that BK takes the inquiry seriously
   and that larger participants benefit from a direct conversation.
2. **Offer a meeting.** Propose a call to walk through the vault, the delegation
   strategy, the roadmap, and any specific questions — rather than just pointing to
   the URL.
3. **Briefly mention value props.** Include one or two of the value props from
   Path A to set context, but keep it short — the meeting is where the depth
   happens.
4. **Provide scheduling.** Ask them to suggest times, or offer to send a calendar
   link.

## Legal compliance (mandatory — do not deviate)

Every reply, regardless of path, must comply with these rules:

1. **Never guarantee yield, returns, or value.** Do not state or imply that staking
   will produce a specific APR, a guaranteed return, or any assured financial
   outcome. Yield is variable, depends on network conditions, and may be zero. If
   the sender asks about APR, say it is variable and depends on network conditions
   — do not quote a number.
2. **Never frame stGRT as an investment or financial product.** stGRT is a liquid
   representation of staked GRT, not a security, fund share, or investment vehicle.
   Do not use language like "invest," "returns," "profit," "financial product,"
   "guaranteed income," or anything that frames participation as an investment
   opportunity.
3. **Never promise liquidity.** Do not guarantee that stGRT will be tradable,
   redeemable, or liquid at any given time. Liquidity depends on market conditions
   and integrations and is not assured.
4. **Include the disclaimer.** Every reply must end with or incorporate the
   following (paraphrased naturally, not as a legal block): this is informational
   only, not financial, investment, legal, or tax advice. The sender should do
   their own research and consult their own advisors.
5. **Do not promise specific DeFi integrations.** When mentioning DeFi use cases
   (collateral, LPing, lending), always qualify with "as integrations roll out" or
   "subject to integrations and governance." Do not state that a specific protocol
   or venue supports stGRT unless BK has confirmed it.

**Phrases to avoid** (they imply guaranteed outcomes or investment framing):
"guaranteed yield," "guaranteed APR," "risk-free," "passive income," "returns on
your investment," "profit from staking," "earn X%," "assured liquidity," "can't
lose," "investment opportunity," "financial product." Also avoid specific APR
numbers unless BK explicitly provides one and approves its use.

## Workflow

### 1. Parse the ask

Pull out what's stated: the **sender's name and org** (if given), the **channel**,
what they're asking about (general staking, stGRT, vault access, yield, DeFi use
cases), and — critically — **whether they mention a GRT amount of 1M+ or represent
institutional scale**.

Signals for institutional scale (use Path B):
- Explicit mention of 1,000,000+ GRT (or dollar-equivalent suggesting that scale)
- Sender identifies as a fund, exchange, custodian, DAO treasury, or institutional
  desk
- Language like "on behalf of," "our fund," "treasury management," "institutional
  participation"
- BK indicates the sender is a large holder

When in doubt about scale and no amount is mentioned, default to **Path A** — it's
easy for BK to escalate to a meeting if needed.

### 2. Pick the path

- **Path A** (standard): no amount mentioned, or amount is under 1M GRT, or the
  sender appears to be an individual holder, delegator, or DeFi user.
- **Path B** (large holder): 1M+ GRT mentioned, or the sender clearly represents
  institutional scale.

### 3. Draft the reply

Write a short reply in BK's voice using the appropriate path. Pick the closest
shape from `references/reply-templates.md` and adapt it. Structure to aim for:

**Path A:**
- **Thanks + acknowledgment** of their interest in GRT liquid staking.
- **The vault link** — https://vault.thegraph.com/ — as the clear next step.
- **Two to three value props** selected for relevance to the sender.
- **An offer to answer follow-ups.**
- **The disclaimer**, woven naturally into the close.

**Path B:**
- **Thanks + acknowledgment** of their interest and the scale.
- **A meeting offer** as the primary next step.
- **One to two value props** as brief context.
- **Scheduling logistics** — ask for times or offer to send a link.
- **The disclaimer**, woven naturally into the close.

Length: email under ~150 words; LinkedIn/Telegram/Discord under ~80. No bullet
lists in the reply itself — it should read like a person wrote it.

### 4. Self-check before returning

Run the draft against these, and fix anything that fails:

- [ ] Correct path chosen (A for standard, B for 1M+ or institutional).
- [ ] **Path A:** includes vault link (https://vault.thegraph.com/).
- [ ] **Path B:** includes a clear meeting offer.
- [ ] **Zero** guaranteed-yield or investment framing — no specific APR, no
      "guaranteed," no "returns," no "investment opportunity."
- [ ] DeFi use cases qualified with "as integrations roll out" or similar.
- [ ] Disclaimer present — informational only, not financial/investment/legal/tax
      advice, do your own research.
- [ ] No promises about liquidity being assured.
- [ ] Warm, clear, short; sounds like BK wrote it.
- [ ] Terminology follows the repo: "The Graph Foundation," "The Graph," "stGRT,"
      "GRT" (never "Graph" alone). See `STYLE.md`.

## Output to BK

Return, compactly:

- A one-line read of the ask (sender, what they want, channel, and **whether this
  is Path A or Path B**).
- Why that path was chosen (amount mentioned, institutional signals, or default).
- **The drafted reply**, clearly marked as a draft for him to review and send —
  plus a one-line note of anything he should confirm before sending (e.g. whether
  a specific integration is live, or whether to share a calendar link).

## Notes and edge cases

- **Sender asks about specific APR.** Do not quote a number. Say yield is variable
  and depends on network conditions, and offer to discuss further (or in a meeting
  for Path B senders).
- **Sender asks about redemption or unbonding.** Keep it factual: stGRT can be
  redeemed through the vault, but do not promise instant liquidity or specific
  timelines. If unsure of current mechanics, flag it for BK to confirm.
- **Sender is an existing delegator.** Acknowledge their existing participation
  warmly. Note that liquid staking offers a simplified alternative to direct
  delegation with added liquidity.
- **Sender asks about stGRT on specific DeFi protocols.** Do not confirm
  integration unless BK has verified it. Say integrations are rolling out and
  offer to share updates as they go live.
- **Borderline scale (e.g. "a few hundred thousand GRT").** Default to Path A but
  mention that BK is happy to jump on a call if they'd like to discuss further —
  a soft bridge to Path B without over-committing.
- **Sender asks about risks.** Be honest: yield is variable and may be zero,
  liquidity depends on market conditions, smart contract risk exists as with any
  DeFi protocol. Do not minimize risks and do not provide risk assessments — point
  them to their own advisors.
- This skill **drafts and returns** — it never sends. BK sends replies himself.
- Reference shapes live in `references/reply-templates.md`.
