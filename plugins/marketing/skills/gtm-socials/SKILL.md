---
name: gtm-socials
description: >
  Phase 2 of The Graph GTM workflow. Turn an approved blog into channel-native social copy
  — not one post reflowed, but a real X/Farcaster thread, a LinkedIn post, a short-form
  video hook/script, and a community post (Discord/Reddit/HN) — each written for its
  platform and pulling brand voice from STYLE.md. Use when the user says "/gtm-socials",
  "write the social copy", "draft the X thread", "make the LinkedIn post", "social for this
  launch", or after the blog is approved. Feeds gtm-designs, gtm-schedule, and
  gtm-utmlinks.
---

# /gtm-socials — Channel-Native Social Copy

Developers scroll different platforms differently. Write each piece native to its channel
rather than reflowing one blob. Everything derives from the approved blog and the campaign
plan's channel list.

## When to use
- Blog approved (G1) and the campaign plan names social channels.

## When NOT to use
- No approved blog → run `/gtm-blog` first.
- Formal docs or long-form → `/gtm-docs` / `/gtm-blog`.

## Inputs
- **Required:** `drafts/<slug>/blog.md` (approved); `drafts/<slug>/PLAN.md`.
- **Optional:** which channels to prioritize, a specific hook to test, char limits.

## Process
1. **Load** blog + plan, `references/channels.md` (channel guidance) and
   `references/brand-style.md` (esp. the social/emoji caveats).
2. **Extract the core hook** from the blog's promise; write 2 hook variants for A/B (top of
   funnel is cheap to test).
3. **Draft per channel** (see output). Each is native, not copy-pasted:
   - **X / Farcaster thread:** technical hook first, one idea per post, code/diagram by
     post 2, CTA + link last. Number the posts.
   - **LinkedIn:** single narrative post, adoption/business angle, lighter jargon.
   - **Short-form video hook/script:** 15–45s, spoken hook + 3 beats + CTA.
   - **Community (Discord/Reddit/HN):** value-first, no marketing tone; follow subreddit/
     server norms; disclose affiliation on Reddit/HN.
4. **Apply emoji + copy caveats** from STYLE.md: never 📈📉💰🚀🤑🚨 or 👇; prefer 📊/🌱/⬇️;
   avoid gendered emojis; never frame a web2 brand's web3 use as legitimizing The Graph.
5. **Leave UTM placeholders** on every link (`{{utm}}`) for `/gtm-utmlinks` to fill.
6. **Write** `drafts/<slug>/socials.md` (all variants in one file, clearly sectioned).
7. **Update Notion:** add the social channels to `Post Channels` on the relevant rows;
   `Content Status = 🚧 In Progress`.

## Output — `drafts/<slug>/socials.md`
```markdown
# Social Copy — <Product/Feature> (slug: <slug>)

## Hooks (A/B)
1. <hook A>
2. <hook B>

## X / Farcaster thread
1/ <hook>
2/ <how it works + code/diagram>
3/ …
n/ <CTA> <link {{utm:x-thread-1}}>

## LinkedIn
<post> <link {{utm:li-post}}>

## Short-form video hook/script
HOOK (spoken): …
BEATS: 1) … 2) … 3) …
CTA: … <link {{utm:short-video}}>

## Discord
<post> <link {{utm:discord-devs}}>

## Reddit (r/…)
Title: …
Body: … (value-first, affiliation disclosed) <link {{utm:reddit}}>
```

## Guardrails
- Native per channel; no single reflowed blob.
- Strict on emoji/financial/web2 caveats — re-read `references/brand-style.md`.
- Character counts respected (X ~280/post; LinkedIn front-load first 2 lines).
- Links carry UTM placeholders, never bare.

## Next
→ `/gtm-designs` (headers + covers), then Phase 4 scheduling/distribution.
