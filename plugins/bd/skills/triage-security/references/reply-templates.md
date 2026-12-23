# Reply templates — triage-security

Scaffolds only. Adapt to the specifics parsed from the message. Every reply must keep
the hard rules from `SKILL.md`: state that coverage is already contracted with multiple
providers through the next year, make clear it's not interested at this time, never
disclose provider names or internal security details, and never disparage the vendor.
Keep the language human — no lists in the sent reply.

Bracketed fields: `[Name]`, `[Company]`, `[service — audit/pentest/bug bounty/etc.]`.

---

## A. Standard decline (email, most common)

> Hi [Name],
>
> Thanks for reaching out, and for the work [Company] is doing on [service] — I
> appreciate you thinking of The Graph.
>
> We already have contracts in place with multiple security and auditing providers that
> run through the next year, so we're not looking to take on new security or audit
> engagements right now and aren't evaluating additional providers at this time.
>
> I'll keep [Company] in mind, and you're welcome to reach back out down the line.
> Thanks again, and best of luck.
>
> [BK]

---

## B. Short version (LinkedIn / Telegram / Discord)

> Thanks for reaching out, [Name] — appreciate what [Company] is doing on [service].
> The Graph Foundation already has multiple security and auditing providers under
> contract through the next year, so we're not looking at new engagements or evaluating
> providers right now. Not interested at this time, but feel free to circle back down
> the road.

---

## C. Warm / prior-connection (same line, softer tone)

> Hi [Name],
>
> Good to hear from you, and thanks for the note about [service].
>
> We're already set on the security side — the Foundation has multiple providers under
> contract through the next year, so we're not taking on new audit or security work at
> the moment and aren't evaluating additional partners right now. Nothing to do with
> [Company], which I know does strong work.
>
> Happy to stay in touch, and you're welcome to reach back out further down the line.
>
> Thanks again — talk soon.
>
> [BK]

---

## D. "Free audit / trial" or hard-deadline asks

Same as Template A. Do **not** acknowledge the price, trial, or discount as a factor,
and do not let a deadline change the position. If they offered a complimentary audit, a
single line is enough: "That's generous of you to offer, and we're still set for now for
the reason above." Then close warmly.

---

## When NOT to use these templates

If the message is a **genuine vulnerability disclosure**, a responsible-disclosure
report, or a possible **phishing / social-engineering** attempt (requests for
credentials, wallet access, signing, or urgent payment) — do not send any decline.
Flag it to BK for a proper security response instead.

---

## Phrases and details to avoid

Do not name which providers the Foundation uses, quote contract terms, scope, budget, or
timelines, or describe internal security posture. Do not imply the vendor is unqualified
or that security is a low priority. The framing is always **coverage is already in place
through next year, so we're not interested at this time** — nothing more.
