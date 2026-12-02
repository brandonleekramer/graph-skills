# Output structure

Four files in `drafts/newsletters-monthly/`, using slug `<month>-<year>`:

| File | Purpose |
|---|---|
| `<slug>-goh-inventory.md` | Research layer: every item by topic, tagged with the calls it appeared on, plus "Not in the recap" with reasons. |
| `<slug>-blog.md` | Canonical text. Everything else is cut from it. |
| `<slug>-newsletter.md` | Email version. |
| `<slug>-socials.md` | Forum, X article, X amplifiers, Discord, Reddit, Telegram, LinkedIn. |

---

## Blog

Model: https://thegraph.com/blog/october-2026-in-review/ and `october-2026-blog.md`.

### Header block (above the post, for the CMS)

```markdown
# {Month Year} in Review

**TARGET LAUNCH DATE:** <first Tuesday of the next month, or as agreed>
**Owner:** BK / Product Marketing
**Blog post title (90 characters max):** {Month Year} in Review
**Blog post subtitle:** <one sentence, the month's top three moves>
**Social/SEO title:** {Month Year} in Review: The Graph
**Social/SEO subtitle:** <comma list of the sections>
**Suggested URL:** /blog/<slug>-in-review
**Author:** The Graph Foundation
**Image:** SEO Image Text (<40 characters): {Month Year} in Review
```

### Body

1. **Intro, three short paragraphs.** (a) Tie to the bigger plan or last month. (b) The month
   in three or four sentences. (c) "Every item below came up on Graph Office Hours, the
   weekly open call for Indexers, developers, Delegators and The Graph Foundation."
2. `* * *` between every section.
3. **Numbered sections**, `### **N. Title Case Is Fine Here**` as published. Each: what
   changed, who it affects, what to do (numbered steps when there is an action), then
   `Read more: [Title](url)` lines.
4. Recurring sections, in this default order (skip any with no news, and say so in the
   review block):
   - The month's headline move (migration, launch, rule change)
   - Rewards Eligibility Oracle / protocol economics
   - Chains: additions (registry-verified) and deprecations with dates
   - Substreams and Firehose
   - Releases Across the Stack (Studio, Explorer, indexer-agent, Graph Node, Gateway, Docs)
   - Ecosystem or AI spotlight
   - Foundation Initiatives in Progress (no dates on future work)
   - Graph Office Hours in {Month}: one line per call, `[GOH #N](youtube): topics`
5. **What to watch next**: 3 to 5 bullets. Next month's skill checks each one.
6. **About The Graph**: copy the approved boilerplate from `strategy/pillars.md` verbatim,
   then the follow line (X, LinkedIn, Instagram, Reddit, Telegram, Discord).
7. **Open items `[[O-##]]`**: each with what closes it.

Length: October ran about 1,900 words with eight sections. Stay in that range.

## Newsletter

Model: `october-2026-newsletter.md`. Review block (Settled / Still open table), then:
subject line, preview text, one-paragraph lede, "{Month Year} Highlights" (5 to 7 bold-led
bullets), "Community Updates" (the blog sections, tightened), recordings, and "Fresh
Content" (the month's blog posts). No day-level dates in the body. Plain destination URLs;
the email platform adds tracking.

## Channel copy

Model: `october-2026-socials.md`. Header block first: source, schedule (post on or after
the blog date), arc, voice rules, tagging, link placeholders, open items.

| Channel | Shape |
|---|---|
| Graph Forum | Title = blog title. Full recap with H3 per section, dates kept, links inline. Close with the GOH invite. |
| X native article | Title, cover text (<100 chars), condensed sections, no day-level dates. Ends `Read the full recap: {{blog}}{{utm}}`. |
| X amplifiers | 5 to 7 posts quoting the article, one per section, each with `[character count]` (links count 23, emoji 2). Two a day, 2+ hours apart, per `strategy/x-strategy.md`. |
| Discord #announcements | 📊 header, numbered one-liners with links, GOH invite, `Full recap ⬇️`. |
| Reddit r/thegraph | Descriptive title listing the top moves, ✅ bullets, ➕ "also in the recap", forum link. |
| Telegram | 📊 header, 5 to 6 ✅ lines, one link. |
| LinkedIn | 4 to 5 bold-led short paragraphs for a non-crypto reader, one link. |

Emoji: ⬇️ is the pointer. Never 📈📉💰🚀🤑🚨👇.
