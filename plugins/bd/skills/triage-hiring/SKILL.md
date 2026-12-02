---
name: triage-hiring
description: >
  Triage an inbound message from someone looking for a job or role at The Graph
  Foundation or in The Graph ecosystem. Use when BK pastes a candidate's note —
  a cold outreach, a "are you hiring / any openings" ask, a referral, or a
  resume/portfolio drop — and wants a warm reply that makes clear the Foundation
  is not currently hiring and, to BK's knowledge, no other ecosystem teams are
  hiring right now either. If the candidate did not already share their background,
  the reply asks for a short high-level summary BK can pass along if he hears of an
  opening; if they already shared details, the reply thanks them and says he'll keep
  them in mind. Always points them to https://sailonchain.com/ for current blockchain
  job postings. Triggers on "triage this candidate", "someone's asking about jobs",
  "a candidate reached out", "draft a hiring reply", "respond to this job seeker",
  or /triage-hiring.
version: 0.1.0
---

# Triage Hiring

Turn a single inbound job-seeker message into a clean, on-brand reply BK can send. The
Foundation is **not currently hiring**, and to BK's knowledge **no other teams in The
Graph ecosystem are hiring right now either** — so the default outcome is a warm, honest
decline that keeps the door open, gathers a little information in case something opens up,
and points the candidate to a useful jobs board.

**This skill drafts only. It does not send anything.** Return the reply in chat for BK to
review, edit, and send himself.

## Inputs to expect

BK pastes a message from someone interested in **working at The Graph Foundation or in The
Graph ecosystem**. Common shapes: a **cold "are you hiring / any open roles?"** note, an
**intro with a resume, CV, portfolio, or GitHub attached**, a **referral or warm intro**,
a **specific role interest** (engineering, DevRel, BD, marketing, research, etc.), or a
**general "I'd love to contribute to The Graph"** message. It may arrive via email,
LinkedIn, Telegram, Discord, or X.

The single most important thing to detect: **did the candidate already share their
background** — resume, CV, portfolio link, or a substantive description of their
experience and what they're looking for? That determines which branch of the reply to use
(see the workflow).

If the channel isn't obvious from what BK pastes, match the reply length to email by
default and note that he can trim it for a chat app.

## The core position (do not deviate)

Every reply must land three things, in BK's warm and honest voice:

> The Graph Foundation is **not currently hiring for any positions**, and to BK's
> knowledge **no other teams in the ecosystem are hiring right now either**. He's happy to
> keep the candidate in mind if that changes, and points them to **https://sailonchain.com/**
> for current openings across top blockchain companies.

Hard rules for how that's said:

1. **Be honest and clear about the no.** State plainly that the Foundation isn't hiring at
   the moment, and that as far as BK knows other ecosystem teams aren't hiring right now
   either. Don't invent openings, waitlists, or a hiring timeline, and don't imply a role
   is likely soon. The ecosystem line is BK's honest read — phrase it as "to the best of
   my knowledge," not as a definitive statement about every team.
2. **Match the ask to the right follow-up.**
   - If the candidate **did not** share a resume or background details, **ask them for a
     short, high-level summary** (background, what they're looking for, links) that BK can
     **pass along to others in the ecosystem if he hears of an opening**.
   - If the candidate **already** shared a resume, portfolio, or clear background,
     **thank them** for including it and **assure them BK will keep them in mind** if
     something comes up. Don't ask them to resend what they already sent.
3. **Always point them to the jobs board.** Recommend **https://sailonchain.com/** for the
   latest job postings from other top blockchain companies, framed as a genuinely useful
   resource while they look.
4. **Stay warm, encouraging, and brief.** Thank them for their interest in The Graph, be
   gracious and human, keep it short. No over-apologizing, no false hope, and no promises
   about specific roles or timelines.

## Workflow

### 1. Parse the ask

Pull out what's stated: the **candidate's name**, their **background or role interest** (if
given), the **channel**, and — critically — **whether they already provided a resume, CV,
portfolio, links, or a substantive description of their experience**. Note whether it's a
**cold message or a warm intro/referral**, and any **specific team or role** they named.

### 2. Pick the branch

Decide which follow-up applies:

- **No background shared yet** → the reply asks for a short high-level summary BK can pass
  along if he hears of an opening.
- **Background already shared** → the reply thanks them for it and assures them BK will
  keep them in mind.

If it's genuinely ambiguous whether they shared enough (e.g. a vague one-liner about their
experience but no resume or links), lean toward **asking for a short summary** — but
acknowledge what they did mention so it doesn't read as if BK ignored it.

### 3. Draft the reply

Write a short reply in BK's voice using the position and rules above. Pick the closest
shape from `references/reply-templates.md` and adapt it. Structure to aim for:

- **Thanks + a specific nod** to their interest in The Graph (and to their background if
  they shared it) — shows it was read, not auto-declined.
- **The position**, stated plainly and once: the Foundation isn't currently hiring, and to
  BK's knowledge no other ecosystem teams are hiring right now either.
- **The right follow-up** for the branch — either a request for a short high-level summary
  to pass along, or a thank-you and a "I'll keep you in mind."
- **The resource** — a recommendation to check https://sailonchain.com/ for current
  blockchain job postings.
- **A warm, encouraging close.**

Length: email under ~150 words; LinkedIn/Telegram/Discord/X under ~80. No bullet lists in
the reply itself — it should read like a person wrote it.

### 4. Self-check before returning

Run the draft against these, and fix anything that fails:

- [ ] States clearly that the Foundation is not currently hiring.
- [ ] Says that, to the best of BK's knowledge, no other ecosystem teams are hiring right
      now either — phrased as his honest read, not a definitive claim.
- [ ] Uses the **correct branch**: asks for a high-level summary **only if** no background
      was shared; otherwise thanks them and says BK will keep them in mind.
- [ ] Recommends https://sailonchain.com/ for current job postings.
- [ ] No invented openings, timelines, or false hope; no promise of a specific role.
- [ ] Warm, encouraging, short.
- [ ] Terminology follows the repo: "The Graph Foundation," "The Graph," "The Graph
      ecosystem" (never "Graph" alone). See `STYLE.md`.

## Output to BK

Return, compactly:

- A one-line read of the ask (candidate name, role interest, channel, and **whether they
  already shared a resume/background**).
- Which branch was used (ask-for-summary vs. thank-and-keep-in-mind).
- **The drafted reply**, clearly marked as a draft for him to review and send — plus a
  one-line note of anything he should confirm before sending.

## Notes and edge cases

- **Warm intro / referral.** Warm the tone up and acknowledge the connection, but hold the
  same line: not hiring right now, and no known ecosystem openings.
- **They shared some but not all.** If they gave a role interest but no resume/links, treat
  it as "no background shared" for the follow-up (ask for a short summary), while nodding to
  what they did mention.
- **Very junior / career-changer / student.** Keep it encouraging; the jobs-board pointer and
  the offer to pass along a summary are especially useful here. Don't be discouraging about
  their prospects.
- **Specific team named.** BK can't speak for every team, so keep the ecosystem line as "to
  the best of my knowledge" rather than confirming or denying that specific team's hiring.
- This skill **drafts and returns** — it never sends. BK sends replies himself.
- Reference shapes live in `references/reply-templates.md`.
