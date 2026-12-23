---
name: triage-seo
description: >
  Triage an inbound pitch from an SEO agency, growth or performance-marketing
  shop, PR firm, content or link-building service, or any other outside
  marketing team offering services to The Graph Foundation. Use when BK pastes
  one of these pitches and wants a polite reply that says the service looks
  valuable but is not a current need, so the Foundation is not interested at
  this time. Triggers on "triage this SEO pitch", "a marketing agency reached
  out", "an agency is pitching us", "draft an agency decline", "respond to this
  growth/PR/SEO pitch", or /triage-seo.
version: 0.1.0
---

# Triage SEO

Turn an inbound pitch from an SEO agency or another outside marketing team into
a courteous decline BK can send. The reply acknowledges that the service looks
valuable, then states that it is not a current need, so the Foundation is not
interested at this time.

**This skill drafts only. It does not send anything.** Return the reply in chat
for BK to review and send.

## Inputs to expect

BK pastes a message from an agency, freelancer, or vendor that sells marketing
services. Common asks: SEO or AEO audits, link building, guest posts, content
production, PR and media placement, paid ads or growth management, community
management, web redesign, and "free audit" or "quick call" offers. The message
can arrive by email, LinkedIn, X, or Telegram. Default to email length.

For KOL and influencer pitches, use `/triage-kols`. For security or audit
vendors, use `/triage-security`. For event or sponsorship asks, use
`/triage-events`.

## The core position (do not deviate)

> The service looks valuable, but it is not a current need for The Graph
> Foundation, so we are not interested at this time.

Hard rules:

1. **Acknowledge value once.** One short, specific nod to the service. Do not
   over-praise and do not invent details about their work.
2. **State "not a current need" plainly.** Do not mention budget, pricing,
   existing vendors, in-house teams, or internal priorities.
3. **Do not reopen the door.** No request for a deck, a call, or a case study.
   A plain sign-off is fine. A soft "we'll keep you in mind" is the most
   opening allowed, and only if BK asks for a warmer tone.
4. **Keep it brief.** Email under ~80 words; chat apps under ~50 words.

## Workflow

1. **Parse the ask.** Note the sender, company, channel, and service offered.
2. **Check the category.** Route KOL, security, event, or hiring messages to the
   matching triage skill. Flag to BK instead of drafting when the message is a
   real partnership or BD ask, a press request, a known contact, or a phishing
   attempt.
3. **Draft the reply.** Use the closest template in
   `references/reply-templates.md`, adapted to the service named.
4. **Self-check.**
   - [ ] Says the service looks valuable and is not a current need.
   - [ ] Says the Foundation is not interested at this time.
   - [ ] No budget, vendor, or internal detail. No request for more material.
   - [ ] Within the length limit.
   - [ ] No em dashes. "The Graph Foundation" or "The Graph," never "Graph"
         alone (see `STYLE.md`).

## Output to BK

- One line: sender, company, channel, service offered.
- A flag or reroute, if step 2 applies. Otherwise, the drafted reply, marked as
  a draft.

## Edge cases

- **"Free audit" or attached report.** Decline the same way. Do not comment on
  the findings in the audit.
- **Repeated follow-ups.** Send one short restatement. After that, tell BK that
  no reply is needed.
