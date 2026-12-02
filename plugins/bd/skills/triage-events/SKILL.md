---
name: triage-events
description: >
  Triage an inbound message from someone trying to get The Graph Foundation to
  commit to an event (conference, panel, sponsorship, side event, booth, speaking
  slot, hackathon). Use when BK pastes an event invitation, sponsorship pitch, or
  "can The Graph join / speak / sponsor" ask and wants a polite reply that declines
  new commitments through Q3/Q4 2026 without citing budget or financial reasons,
  while keeping the door open for next year. Triggers on "triage this event",
  "someone's asking us to sponsor/speak/attend", "draft an event decline",
  "respond to this event invite", or /triage-events.
version: 0.1.0
---

# Triage Events

Turn a single inbound event ask into a clean, on-brand reply BK can send. The
Foundation is **limiting participation in new events through Q3/Q4 2026**, so the
default outcome is a warm decline that (a) never implies money is the reason and
(b) actively invites information about next year's edition and a follow-up in 2027.

**This skill drafts only. It does not send anything.** Return the reply in chat for
BK to review, edit, and send himself.

## Inputs to expect

BK pastes a message from an organizer, partner, agency, or community member asking
The Graph to commit to an event. The ask may be to **sponsor, speak, sit on a panel,
host a side event, staff a booth, judge a hackathon, or simply "attend."** The
message may arrive via email, LinkedIn, Telegram, or Discord, and may or may not name
the event, its date, its location, or what exactly is being requested.

If the channel isn't obvious from what BK pastes, match the reply length to email by
default and note that he can trim it for a chat app.

## The core position (do not deviate)

The single message every reply must land:

> The Graph Foundation is **limiting its participation in events through Q3 and Q4
> of 2026**, so we're not able to take on new event commitments in that window.

Three hard rules govern how that's said:

1. **Never attribute the pause to money.** Do not mention budget, funding, cost,
   spend, "tightening," runway, sponsorship fees, ROI, market conditions, or anything
   that reads as a financial or economic reason. The framing is about **focus and a
   deliberate limit on event participation this period** — a scheduling/prioritization
   decision, not an economic one. If the organizer offers a discount or a free slot,
   the answer is still a decline, and still not about money.
2. **Always invite next year.** Every reply must ask the sender to share whatever they
   can about **next year's event** (dates, location, themes, sponsorship prospectus,
   timelines) and/or explicitly invite them to **follow up with BK next year**. This is
   the part that keeps the relationship warm — it is not optional.
3. **Stay warm, brief, and appreciative.** Thank them, be genuinely gracious about the
   invitation, keep it short. No over-apologizing, no long explanations, no leaving
   false hope that this year might still work out.

## Workflow

### 1. Parse the ask

Pull out what's stated: the **event name**, **date/window**, **location**, and the
**specific commitment** requested (sponsor tier, speaking slot, panel, booth, side
event, judge, attend). Note the **sender's name and org**, the **channel**, and
whether there's a **deadline** ("confirm by…"). Flag anything missing you'd want the
organizer to fill in for next year.

If the message is vague about what's actually being asked, the reply can still decline
the current window while inviting next-year details — you do not need to resolve the
ambiguity first.

### 2. Sanity-check the date (light touch)

If the event date is clearly stated and it falls **outside** Q3/Q4 2026 (e.g. it's a
2027 event already, or an event that already passed), say so to BK rather than
mechanically declining — the standard pause may not apply, or the ask may already be
moot. When the date is unstated or lands in the Q3/Q4 2026 window (or is near enough
that a new commitment now would land in it), proceed with the standard decline.

Do not assert event dates you aren't sure of; if you looked one up, say where.

### 3. Draft the reply

Write a short reply in BK's voice using the position and rules above. Pick the closest
shape from `references/reply-templates.md` and adapt it to the specifics you parsed.
Structure to aim for:

- **Thanks + a specific nod** to the event or the invitation (shows it was read, not
  auto-declined).
- **The position**, stated plainly and once: the Foundation is limiting participation
  in events through Q3/Q4 2026, so it can't commit to new events in that window.
- **The next-year invitation**: ask them to send whatever they have on next year's
  edition, and/or invite them to circle back with BK in 2027.
- **A warm close.**

Length: email under ~150 words; LinkedIn/Telegram/Discord under ~80. No bullet lists
in the reply itself — it should read like a person wrote it.

### 4. Self-check before returning

Run the draft against these, and fix anything that fails:

- [ ] States the Q3/Q4 2026 participation limit clearly.
- [ ] **Zero** financial/economic framing — no budget, cost, funding, ROI, or market
      language, and nothing that could be *read* as "we can't afford it."
- [ ] Asks for next-year info **and/or** invites a next-year follow-up.
- [ ] Warm, appreciative, short; no false hope for this year.
- [ ] Terminology follows the repo: "The Graph Foundation," "The Graph" (never
      "Graph" alone). See `STYLE.md`.

## Output to BK

Return, compactly:

- A one-line read of the ask (event, what they wanted, date/window, channel).
- Whether the standard Q3/Q4 2026 decline applies, or a flag if the date falls outside
  it (per step 2).
- **The drafted reply**, clearly marked as a draft for him to review and send — plus a
  one-line note of anything he should confirm (e.g. an unstated date) before sending.

## Notes and edge cases

- **Repeat / high-value partners.** If BK indicates the sender is a close partner, warm
  the tone up and lean harder on the next-year invite (e.g. offer to be looped in early
  on the next cycle), but hold the same line on this year and the no-money rule.
- **"It's free" / discounted offers.** Decline anyway; the limit is on participation,
  not on paid participation. Do not let the reply imply the offer's price was the factor.
- **Requests to just "stop by" / attend informally.** Still a new commitment for the
  window — decline the formal ask, and it's fine to say BK may be in touch next year.
- **Pressure or short deadlines.** Keep the same warmth and brevity; a tight "confirm by"
  date doesn't change the position.
- This skill **drafts and returns** — it never sends. BK sends replies himself.
- Reference shapes live in `references/reply-templates.md`.
