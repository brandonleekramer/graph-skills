---
name: weekly-socials
description: >
  Plan and draft the coming week of short-form social content for @graphprotocol on X,
  built from the strategy in strategy/ and from what the account's own analytics say is
  actually working. Recomputes optimal posting slots from the X analytics export
  (post IDs are snowflakes, so exact post times are recoverable even though the export
  has no timestamps), picks narratives and content types off pillars.md and content-types.md
  (the CT1–CT20 taxonomy and the Bridge Test), pulls material from the radar, chain news, and
  the case-study library, routes data posts through /subgraph-story, verifies every claim
  against the repo, and writes a ready-to-schedule calendar with per-post character counts,
  CT/Bridge/narrative tags, a reply-and-amplification plan, and sourcing. Use when the user
  says "/weekly-socials", "plan next week's posts", "what should we post this week", "build
  the X calendar", "weekly social content", or "schedule some content for the weekend". NOT
  for a single launch's social copy, which is /gtm-socials, and not for a chain-specific
  push, which is /comarketing-chain-update.
version: 0.2.0
---

<!-- Changelog
0.2.0 — Wired the content-types.md CT1–CT20 taxonomy and the Bridge Test into the skill:
        CT/Bridge/narrative tags on every post (validator-enforced), mix rebalanced toward
        the high-return types (content-types.md §7/§8), CT6 case studies and the
        /subgraph-story handoff for CT7 added as sources, a reply-and-amplification plan
        (BK + Nick pod) in the output, and saves (bookmarks) surfaced by the analyze script
        as the engagement target for the saveable types. Stale references (PILLARS-v2,
        MESSAGING-MATRIX, the retired 12-week content calendar) repointed to the
        consolidated strategy files.
0.1.0 — Initial version.
-->


# /weekly-socials — The Week's Short-Form Calendar

Produce one file: a dated, slot-by-slot calendar of X posts for the coming week, each
with a character count, a narrative tag, and a sourcing note, ready to paste into a
scheduler.

Two things make this different from just writing posts. First, **the slot
recommendations are recomputed from data every run** rather than carried forward, because
the account's performance profile moves. Second, **every factual claim is verified against
the repo before it is drafted**, because the whole strategy rests on The Graph being the
participant whose numbers hold up (pillars.md §5, the spine).

## When to use
- Planning the coming week's short-form, typically Friday or over the weekend.
- Backfilling a week that has already started (skip the slots that have passed).
- The user wants posts scheduled and has no launch to hang them on.

## When NOT to use
- Social copy for one specific launch → `/gtm-socials`.
- A push at one chain's developers → `/comarketing-chain-update`.
- A new chain integration announcement → `/comarketing-chain`.
- Logging the finished calendar to Notion → `/gtm-schedule`.

## Inputs

**Required**
- `data/x-analytics/*.csv` — the X analytics export. Use the most recent.
- `strategy/` — pillars.md (narratives, spine, guardrails, and the weekly loop in §11), content-types.md (the CT1–CT20 taxonomy, the Bridge Test, and the weekly mix in §7), cadence.md (posts-per-day standard and the daily slot schedule), x-strategy (X account baseline and audit), products.md (per-product claims and prohibitions).
- `references/post-rules.md` in this skill — the hard rules.

**Optional but usually worth reading**
- `crons/radar/` — narrative-listening output; the trend-jack source. Not yet built (the spec lives in `tracker/NARRATIVE-RADAR.md`); when the folder is absent, take the trend-jack from chain news and `crons/content/` instead.
- `crons/content/` — recent post-idea files. Useful raw material, but generic; always re-angle to The Graph.
- `content/socials/x-calendar-*.md` — last week's calendar, to avoid repeating angles.
- `context/tiger-research/` — Korea positioning.
- `products/*.md`, `llms.txt`, `drafts/` — the claim sources.

---

## ASK before starting

Ask only what changes the output, in one short round. If the session is unattended, take
the default, state the assumption at the top of the file, and keep going.

1. **Which week, and how many posts a day?** Default: the next Mon–Sun, 4 global slots a day.
2. **Anything shipping this week?** If yes, the calendar builds runway toward it and hands the launch itself to `/gtm-socials`. Default: assume nothing, make every post standalone.
3. **Geo emphasis?** Default: carry forward whatever the last calendar did (recently ~10 Korea-targeted and 2 Europe-targeted posts a week).
4. **Anything from last week to repeat or kill?** This is the learning loop; see §7.

---

## Process

### 1. Recompute the posting slots

Never carry slot recommendations forward. Run:

```bash
python3 scripts/x_analytics.py analyze "data/x-analytics/<latest>.csv" --days 60
```

The export has no timestamps, but every post ID is a Twitter snowflake, so the script
recovers exact post times. It reports engagement rate by hour, by day of week, the top and
bottom performers, a volume-versus-reach table, and a saves (bookmarks) leaderboard.

Read it like this:

- **Pick slots by engagement rate, not impressions**, whenever impressions are flat across the day. Impressions being flat means reach is not the constraint.
- **Discount small samples.** An `n=1` hour is noise. Prefer hours with `n>=5`, and say so in the file when a recommendation rests on a thin sample.
- **Check the volume-versus-reach table.** x-strategy §7 makes this the deciding metric: if median impressions fall as posts/day rises, cadence is too high. If they hold flat, push volume.
- **Read the bottom performers.** They are the more useful half. Formats that keep appearing there get retired.
- **Read the saves leaderboard.** For a builder audience a save beats a like (content-types.md §6). Note which formats earn saves and weight the mix toward them; saves, not impressions, are the engagement target for the saveable types (CT1, CT2, CT7, CT8, CT15).

### 2. Place the day inside the cadence band

The cadence is settled, not contested: **three to five original posts per day** across the
fixed geographic slots. `cadence.md` is the source of truth, and pillars.md §11 and
x-strategy §4 agree with it. Do not re-open the question; decide where inside the band each
day sits.

Let the `analyze` output place it. Read the volume-versus-reach table (x-strategy §7 makes
impressions-per-post the deciding tell):

- If median impressions per post hold flat from three to five, run five on strong-material days and three on thin ones.
- If they fall as volume rises, sit at the low end and say so with the numbers.
- Past roughly eight originals a day the author-diversity penalty caps reach (cadence.md §2). The band stays under that line on purpose; recommend crossing it only for an event week, under the cadence.md §5 guardrails.

Say in the file where the data pointed and why. Replies and QRTs sit on top of the band and
are effectively uncapped; the count is original posts only.

### 3. Locate the week in the strategy

There is no fixed twelve-week calendar to look the week up in. Anchor the week instead:

- **Long-form it hangs off.** The weekly loop in pillars.md §11 assumes each long-form yields at least six short-form derivatives before the next. Find the current or most recent long-form (`drafts/`, the blog, `/gtm-blog` output) and note which narrative it serves and how many derivatives are still unbanked.
- **Narrative codes.** N1 Composable Standards (pillars.md §6), N2 AI-Native Data (§7), N3 Verifiable Data (§8), each with its motion (B2C developer / B2B data provider).

Then build the mix from content-types.md §7 (weekly mix) mapped onto the daily slots in
cadence.md §2, scaled to the agreed post count. **Tag every post with its content type
(CT1–CT20).** The daily slots map to types like this:

- 1 to 2 product proofs → CT2, CT7, CT8, CT14. The most concrete and most saveable content, and under-produced today. Route CT7 through `/subgraph-story` (step 4). CT8 is a placeholder until `/indexer-story` exists; do not schedule it yet.
- 1 trend-jack within 48h → CT5, CT9, CT10, CT16. This is where unbridged posts appear, so the Bridge Test is mandatory here (step 5).
- 1 evergreen / standards / POV → CT1, CT11, CT13. The highest-reach non-announcement formats; POV takes are text-only and fast.
- 1 amplification / QRT → CT3, CT4, on ecosystem work (StreamingFast, Pinax, Messari, TopLedger, Semiotic, GraphOps). Never a bare retweet; add the one Graph-specific point.
- As available → CT6 case studies (`content/case-studies/`, nine studies, all cleared to name publicly), CT15 visuals, CT17 poll, CT18 receipts (one measured pilot only).

**Weight toward return per unit of effort (content-types.md §8).** BK runs this solo, so the
scarce hour buys the most reach in replies (CT12), POV (CT13), and amplification (CT3),
which borrow other audiences. Raise the repo-sourced saveable types (CT1, CT2, CT7, CT11);
do not let the week default to CT9 and CT10. Bias every reach slot toward native media (a
chart, a diagram, a clip) over text.

Fill the remainder with the formats that ranked highest in step 1. Hold the narrative split
near the pillars.md target: N1 Composable ~30% / N2 AI-Native ~40% / N3 Verifiable ~30%.
Every non-announcement post must clear the Bridge Test in content-types.md §2 (step 5).

### 4. Gather material

Work in this order; each step narrows the next.

1. **The radar** (`crons/radar/`) for the trend-jack. Latency beats polish: a good post at 36 hours outperforms a great one at six days.
2. **Last week's calendar** for what has just been said. Repeating an angle inside two weeks wastes a slot.
3. **Chain-specific news.** The strongest recurring source of non-obvious material. Look for changes that alter *what data looks like* rather than generic growth: a new token standard, an upgrade that changes event structure, fees moving from config into state, a block-limit change that shifts block composition. Ask "what does this break for someone indexing it," and lead with the answer.
4. **Product docs** (`products/*.md`, `llms.txt`, `drafts/`) for underused, concrete, checkable features.
5. **Case studies** (`content/case-studies/`, nine studies) for CT6. All are cleared to name the team publicly, so a study can go straight to a single strong post with a link; use `/gtm-socials` when one deserves a thread.
6. **Live data** for CT7. Do not draft the number yourself: hand the angle to `/subgraph-story`, which resolves the subgraph, recomputes the figure from source, and hands back a verified stat. A CT7 post's number always comes from that skill, never from memory.

Good chain-post test: could a competent engineer read it and think *I had not thought about
that*? If it is "Chain X is growing, and The Graph supports it," cut it.

### 5. Draft

Read `references/post-rules.md` first. It carries the never-publish list, the retired
topics, terminology, voice, the narrative table, the Bridge Test, and the verification
ledger.

**The Bridge Test is a gate, not a polish step (content-types.md §2).** Before a
non-announcement post is written, name its bridge mechanism (B1–B6) and complete this
sentence: *"…which is why [a named Graph product] gives [a named persona] [a concrete
capability]."* A post that cannot complete it with something specific and true is cut or
reframed, not softened. Pick the mechanism first; the external hook is admitted only because
it lands on that mechanism. The validator enforces a Bridge tag on the trend-jack types
(CT5, CT9, CT10, CT16), where unbridged posts appear.

While drafting:

- **Verify before writing, not after.** Every number needs a source in the repo or two independent external sources. Never invent a specific to replace a vague phrase; flag the gap instead.
- **One idea per post.** Sub-280 rewards subtraction.
- **Tag the meta line.** Every post carries `CT# · B# · N#` (content type, bridge mechanism, narrative) on the line beneath it, next to the `` `N chars` `` label. The validator reads these; a post without a CT tag fails.
- **Put the strongest post of the day in the best-rate slot.** Reply bait goes in the weakest.
- **Geo posts are timing and framing, not language.** English only.
- **Prefer standalone posts to threads.** Thread replies collapse after the opener; x-strategy §4.3 caps threads at one a day regardless.
- **Plan the pod, do not draft it.** Replies (CT12) and POV takes (CT13) are the highest-return habit but are not calendar-scheduled: they run from the personal accounts, BK (`@brandonlkramer`) and Nick (`@TwentyTwoNode`). List them in the amplification plan (see Output), do not write them as scheduled posts.

### 6. Verify

```bash
python3 scripts/x_analytics.py validate content/socials/x-calendar-<range>.md
```

Checks X weighted length (Hangul and emoji count double), em dashes, banned emoji,
first-person plural, price language, retired topics, non-English copy, the per-post CT tag
(and a Bridge tag on the trend-jack types CT5/CT9/CT10/CT16), and whether the `N chars`
labels match. `--fix` corrects the labels. A missing CT tag or an unbridged trend-jack fails
the run.

The script cannot judge whether a claim is true. Re-read every number against its source
before shipping, and put anything you could not confirm in the open-questions block rather
than in a post.

### 7. Close the loop

End the file with the open questions: contradictions found in the repo, claims that need a
human to confirm, and anything a subject-matter expert could publicly correct. That block
is what makes the next run better, so be specific rather than reassuring.

If the user gave feedback on last week's calendar, apply it and record it in a short
"changed from last week" section at the top.

---

## Output

Write to `content/socials/x-calendar-YYYY-MM-DD-to-DD.md`:

```markdown
# @graphprotocol X Calendar: <range>

<sources used, post count, cadence decision and what the data said>

### Changed from last week
<only if there was feedback>

## Recommended posting times
<table: slot, time, evidence — regenerated this run, including sample sizes>
<slots to avoid and their rates>
<geo slots and what they reach>

## <Geo or strategy notes, only when they change a decision>

# MONDAY, <date>
### Mon HH:MM ET — <format tag>
> <post copy>

`N chars` · CT# · B# · N# · <source, verification note, why this slot>

...

## Reply & amplification plan
<not calendar-scheduled; the highest-return habit, run from the personal accounts>
- **Pod:** BK (`@brandonlkramer`), Nick (`@TwentyTwoNode`). Individual posts a take or reply, `@graphprotocol` quote-tweets, the other amplifies.
- **Reply targets (CT12):** 2–3 threads or accounts worth a substantive reply this week.
- **POV takes (CT13):** 1–2 text-only opinions BK can post from his own account.
- **Cross-pollination:** which artifact made this week seeds LinkedIn / Farcaster / a clip.

## Compliance check
<the rule list, confirmed>

## Open questions
<numbered, specific, each with who can resolve it>

## Balance
<CT-code counts (flag any single type over ~30%), narrative split vs the 30/40/30 target,
and the saves target: which posts are the saveable types (CT1/CT2/CT7/CT8/CT15) that should
be judged on bookmarks, not impressions>
```

**Conventions that matter:** every post is a markdown blockquote (the validator finds them
that way), every post carries exactly one meta line directly beneath it with a `` `N chars` ``
label and a `CT# · B# · N#` tag, and every post carries a source. A post with no source or no
CT tag is not ready.

## Guardrails

- Verify first, draft second. The spine collapses the first time The Graph repeats a bad number.
- The Bridge Test is a gate. Every non-announcement post says what The Graph does about the thing it raises, or it is cut (content-types.md §2).
- No Amp. Token API only as a Pinax-builds-on-Substreams proof point. The networks registry is internal and never cited; link the supported-networks docs page instead.
- No price talk in any form, in any geo, for any audience.
- English only.
- Recompute slots every run. Stale timing advice is worse than none.
- Steer by saves, not impressions. Impressions and follower count are reported, not optimized (pillars.md §12).
- Flag contradictions rather than resolving them silently.

## Next
→ `/gtm-schedule` to log the calendar to the Notion Content Tracker.
→ `/gtm-utmlinks` if any post carries a tracked link.
