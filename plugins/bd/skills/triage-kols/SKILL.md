---
name: triage-kols
description: >
  Triage an inbound pitch from a KOL, influencer, content creator, ambassador
  program, or KOL agency offering paid posts, threads, videos, AMAs, Spaces, or
  "campaign packages" to The Graph Foundation. Use when BK pastes one of these
  pitches and wants a short, final reply that says the Foundation is not
  prioritizing KOL or influencer campaigns right now and leaves little opening for
  follow-up. Triggers on "triage this KOL", "an influencer reached out",
  "KOL agency pitch", "draft a KOL decline", "respond to this creator", or
  /triage-kols.
version: 0.1.0
---

# Triage KOLs

Turn an inbound KOL or influencer pitch into a short, final decline BK can send.
The Foundation gets dozens of these each week and sees little ROI from them, so
the reply is brief, polite, and closed. It does not invite a follow-up.

**This skill drafts only. It does not send anything.** Return the reply in chat
for BK to review and send.

## Inputs to expect

BK pastes a message from an individual KOL, a creator, or an agency that manages
a KOL roster. Common asks: paid X posts or threads, YouTube or TikTok videos,
hosted AMAs or Spaces, Telegram or Discord shills, "ambassador" programs, rate
cards, and bundled campaign packages. The message can arrive by email, X DM,
Telegram, Discord, or LinkedIn. Default to the chat-app length unless the
message is clearly an email.

## The core position (do not deviate)

> The Graph Foundation is not prioritizing KOL or influencer campaigns at this
> time.

Hard rules:

1. **Keep it short.** Two to three sentences. Chat apps under ~40 words, email
   under ~60 words.
2. **Close the loop.** No "reach back out later," no "keep us posted," no "send
   your rate card," no "we'll keep you in mind." Do not ask a question.
3. **Give no reason that invites negotiation.** Do not mention budget, pricing,
   audience size, ROI, metrics, or fit. A stated reason gives the sender
   something to argue with or discount.
4. **Stay polite.** One line of thanks, then the position, then a sign-off. No
   apology and no praise of their audience or content.

## Workflow

1. **Parse the ask.** Note the sender, agency (if any), channel, and the
   service offered. A rate card or "special offer" does not change the reply.
2. **Check that it is a KOL pitch.** Flag to BK instead of drafting when the
   message is:
   - a real partnership, integration, or BD ask from a team that builds on
     The Graph,
   - a press or journalist request,
   - a known contact or a referral BK clearly knows,
   - a phishing or scam attempt (wallet signing, token-gated "verification,"
     requests for credentials or payment).
3. **Draft the reply.** Use the closest template in
   `references/reply-templates.md`.
4. **Self-check.**
   - [ ] States that the Foundation is not prioritizing KOL or influencer
         campaigns at this time.
   - [ ] No question, no invitation to follow up, no reason given.
   - [ ] Within the length limit.
   - [ ] No em dashes. "The Graph Foundation" or "The Graph," never "Graph"
         alone (see `STYLE.md`).

## Output to BK

- One line: sender, agency, channel, service offered.
- A flag, if step 2 applies. Otherwise, the drafted reply, marked as a draft.

## Edge cases

- **Second or third nudge.** Send the same position once more, shorter. If the
  sender continues after that, tell BK that no reply is needed.
- **"Free" or trial posts.** Decline the same way. Free content still requires
  review and coordination time.
- **Agency with a large roster.** Same reply. Do not ask for the roster.
