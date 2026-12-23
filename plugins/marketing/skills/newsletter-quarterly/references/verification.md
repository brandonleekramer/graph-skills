# Verification rules and known traps

The newsletter goes to the whole ecosystem, including Indexers who will notice a wrong claim
about their own infrastructure. Assume every number will be checked by someone who knows
better.

---

## The rules

### Chain support comes from the registry

`context/networks-registry/registry/<namespace>/<chain>.json`, read per chain, every time.
The `services` field lists which products support that chain. An empty array means not
supported.

A blog post, a forum update, or a launch announcement is **not** a source for chain support.
Announcements routinely describe intent, or cover one product while the registry shows
another. Both can be true at different times; the registry is the one that is true now.

### No number without a source and an as-of label

Two independent sources for external statistics. For The Graph's own figures, one published
source is enough, but it must carry the date it was measured.

Watch for figures reused verbatim across several posts. "Over 1.27 trillion queries served,
as of early 2026" appearing in three posts across two quarters is one measurement quoted
three times. Label it as of when it was measured, not when it was last repeated.

Never publish a benchmark or performance figure that has not been released with its
methodology. `strategy/products.md` carries the per-product "do not claim" lists;
read them before writing any product line.

### Every claim carries its URL

Into the draft where it is cited, or into the appendix where it is parked. The point is that
the next person can re-check without redoing the search.

### Prep work is not a launch

"In development", "public beta preparation", "contracts on testnet" and "go-to-market work
underway" all mean it did not ship. They belong in the appendix, not the letter. Confirm
status with the team that owns it rather than inferring from activity.

### Absences are findings

Missing quarterly call, no new Council members, no external research report, a core dev team
that did not post: each goes in the review block as an explicit line. The owner needs to know
what changed since last issue, and silence reads as an oversight rather than a fact.

---

## Known traps

Each of these has already cost time. Check them before they cost more.

### Forum listing dates are not creation dates

Discourse category listings show **last activity**, not when a thread was created. A thread
created in May with a July reply appears under July. Always take the date from the thread
itself.

### Old posts resurface with recent dates

A post titled "Figment joins The Graph as Core Dev Team" surfaces in search with a 2026 date.
The original is from **August 2021**; only a reply is recent. Any "X joins as core dev" or
"launch" result deserves a look at the original post date before it goes anywhere near a
highlights bullet.

### thegraph.com/events is stale

It has listed past events as upcoming with wrong dates, and omitted major ones entirely. Do
not link it and do not take dates from it. Source events from core dev forum updates and the
event organisers' own sites.

### Edge & Node's index does not expose per-post URLs

Their articles belong in Fresh Content but the index page gives titles and dates without
links. Direct URLs follow the pattern `edgeandnode.com/articles/<slug>` when you can find or
confirm the slug; otherwise ask.

### Blog pagination 404s

`thegraph.com/blog/` renders one page. `/blog/page/2/` and `/blog/2` both 404 and no sitemap
is reachable. Everything inside a recent quarter appears on page one, so this is survivable,
but do not assume you have seen the full archive.

### Tracking links expire and mislead

`createsend1.com` links in a previous issue are per-campaign tracking URLs. Copying them
forward attributes this quarter's clicks to last quarter's send. Flag every one for
regeneration.

### The previous issue's label lies about its window

Covered in the SKILL, repeated because it is the expensive one: a letter labelled Q1 can
carry items from well into Q2. Read the previous issue and take the window from its newest
item, not its title.

### Community criticism is real and not yours to answer

Active forum threads sometimes critique protocol centralization or single-provider dynamics.
This is worth knowing and worth surfacing in the appendix. The newsletter is not where the
Foundation responds. Do not paper over it, and do not pick the fight.

---

## Pre-delivery checks

```bash
# no em dashes
grep -c "—" <file>

# banned emojis
grep -n "👇\|🚀\|💰\|📈\|📉\|🚨\|🤑" <file>

# no $ on GRT
grep -n '\$GRT' <file>

# no first person, which the newsletter does not use
grep -in "\bwe\b\|\bour\b" <file>

# unhyphenated onchain outside verbatim titles
grep -n "[^-]onchain" <file>
```

Then read once more for: every chain row traceable to the registry, every number carrying an
as-of label, every link resolving, and nothing described as available that has not shipped.
