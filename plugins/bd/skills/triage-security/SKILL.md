---
name: triage-security
description: >
  Triage an inbound message from someone pitching a security, audit, pentest,
  bug-bounty, or smart-contract-auditing service to The Graph Foundation. Use when
  BK pastes a vendor pitch, cold outreach, or "can we audit / secure / review your
  contracts" ask and wants a polite reply that declines because the Foundation
  already has contracts with multiple security and auditing providers through the
  next year and is not interested at this time — while staying gracious and leaving
  the door open to revisit later. Triggers on "triage this security pitch",
  "a security vendor reached out", "an auditor is pitching us", "draft a security
  decline", "respond to this audit pitch", or /triage-security.
version: 0.1.0
---

# Triage Security

Turn a single inbound security- or audit-vendor pitch into a clean, on-brand reply
BK can send. The Foundation is **already contracted with multiple security and
auditing providers through the next year**, so the default outcome is a warm decline
that (a) makes clear coverage is already in place and (b) is not interested at this
time, while staying courteous and leaving a small opening to revisit down the line.

**This skill drafts only. It does not send anything.** Return the reply in chat for
BK to review, edit, and send himself.

## Inputs to expect

BK pastes a message from a vendor, agency, researcher, or salesperson pitching a
**security or auditing service**. Common shapes: a **smart-contract audit**, a
**penetration test**, a **security review or assessment**, a **bug-bounty program
or platform**, **managed security / monitoring**, **red-teaming**, or a
**compliance / certification** service. The message may arrive via email, LinkedIn,
Telegram, or Discord, and may or may not name a specific product, contract, or
protocol they want to review.

If the channel isn't obvious from what BK pastes, match the reply length to email by
default and note that he can trim it for a chat app.

## The core position (do not deviate)

The single message every reply must land:

> The Graph Foundation **already has contracts in place with multiple security and
> auditing providers through the next year**, so we're not looking to take on new
> security or audit engagements and aren't interested at this time.

Three hard rules govern how that's said:

1. **Lead with existing coverage.** The reason is simple and factual: the Foundation
   already works with **multiple** security and auditing providers, and that coverage
   is **contracted through the next year**. Do not imply the pitch was bad, that the
   vendor is unqualified, or that security isn't a priority — the opposite is true,
   which is exactly why the slate is full.
2. **Be clear it's a no for now.** State plainly that the Foundation is **not
   interested at this time** and isn't evaluating new providers. Don't leave false
   hope of an imminent engagement, and don't invite a sales follow-up sequence. It's
   fine to leave a light, non-committal opening to revisit in the future, but the
   default answer is a clean decline.
3. **Stay warm, brief, and appreciative.** Thank them for reaching out, be gracious
   about their work, keep it short. No over-apologizing, no long explanations, no
   sharing details about which providers the Foundation uses, contract terms, scope,
   timelines, or internal security posture.

## Workflow

### 1. Parse the ask

Pull out what's stated: the **service type** (smart-contract audit, pentest, bug
bounty, monitoring, red team, compliance, etc.), the **vendor/company name**, the
**sender's name and role**, the **channel**, and whether there's any **specific
product or contract** they're offering to review. Note any **deadline or urgency**
("limited availability," "confirm by…") and whether the sender claims a prior
connection or referral.

If the message is vague about the exact service, the reply can still decline on the
existing-coverage grounds — you do not need to resolve the ambiguity first.

### 2. Sanity-check for anything unusual (light touch)

If the message isn't actually a vendor pitch — e.g. it's a **legitimate vulnerability
disclosure**, a responsible-disclosure report, or someone flagging an active security
issue rather than selling a service — **do not** send the standard decline. Flag it to
BK instead, because that needs a real security response, not a sales brush-off. When in
doubt about whether something is a sales pitch versus a genuine disclosure, say so and
let BK decide.

Also flag anything that looks like a phishing or social-engineering attempt (requests
for credentials, wallet access, signing, or urgent payment) rather than replying.

### 3. Draft the reply

Write a short reply in BK's voice using the position and rules above. Pick the closest
shape from `references/reply-templates.md` and adapt it to the specifics you parsed.
Structure to aim for:

- **Thanks + a specific nod** to the vendor or the service (shows it was read, not
  auto-declined).
- **The position**, stated plainly and once: the Foundation already has contracts with
  multiple security and auditing providers through the next year, so it's not looking
  to take on new engagements and isn't interested at this time.
- **A warm close** — optionally a light, non-committal "feel free to reach back out down
  the line," with no promise and no invitation to a follow-up cadence.

Length: email under ~130 words; LinkedIn/Telegram/Discord under ~70. No bullet lists in
the reply itself — it should read like a person wrote it.

### 4. Self-check before returning

Run the draft against these, and fix anything that fails:

- [ ] States that coverage is already contracted with multiple providers through the
      next year, and that the Foundation isn't interested at this time.
- [ ] Does **not** disclose which providers, contract terms, scope, or internal security
      details.
- [ ] Does **not** disparage the vendor or imply security is a low priority.
- [ ] No false hope of an imminent engagement and no invitation to a sales follow-up
      sequence.
- [ ] Warm, appreciative, short.
- [ ] Terminology follows the repo: "The Graph Foundation," "The Graph" (never "Graph"
      alone). See `STYLE.md`.

## Output to BK

Return, compactly:

- A one-line read of the ask (vendor, service type, channel, any specific product named).
- Whether the standard "already covered / not interested" decline applies, or a flag if
  the message looks like a real disclosure or phishing attempt (per step 2).
- **The drafted reply**, clearly marked as a draft for him to review and send — plus a
  one-line note of anything he should confirm before sending.

## Notes and edge cases

- **Prior connection / referral.** If the sender claims a warm intro or BK indicates
  they're a known contact, warm the tone up, but hold the same line: coverage is in
  place through next year and it's a no for now.
- **"Free audit" / discounted or trial offers.** Decline anyway; the point is that the
  slate is already full, not the price. Do not let the reply imply cost was the factor.
- **Aggressive or repeated follow-ups.** Keep the same warmth and brevity; a tight
  deadline or a second nudge doesn't change the position. A single clear decline is
  enough.
- **Genuine vulnerability disclosures.** Never brush these off with the sales decline —
  flag to BK for a proper security response (per step 2).
- This skill **drafts and returns** — it never sends. BK sends replies himself.
- Reference shapes live in `references/reply-templates.md`.
