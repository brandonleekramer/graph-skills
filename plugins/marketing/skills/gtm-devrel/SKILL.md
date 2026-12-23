---
name: gtm-devrel
description: >
  Phase 3 of The Graph GTM workflow (the renamed backbone of the old /gtm-docs). Turn code
  + the approved blog into developer conversion assets: a step-by-step tutorial/quickstart,
  video scripts, a runnable starter repo/template, and an interactive demo/playground —
  optimizing for fast time-to-first-success. Use when the user says "/gtm-devrel", "write
  the tutorial", "make a quickstart", "build a starter repo", "demo/playground", "video
  script for the launch", or when a launch needs technical conversion assets. For dev
  tooling these are built BEFORE distribution. Distinct from /gtm-docs (formal reference
  docs).
---

# /gtm-devrel — DevRel & Technical Assets

For developer tooling, conversion happens in the docs and the first successful
integration — not on social. Build the assets that get a developer from "interested" to
"it works on my machine" as fast as possible, before any distribution begins.

## When to use
- A launch has approved code + blog and needs tutorials, demos, or a starter repo.

## When NOT to use
- Formal reference documentation / editing existing docs pages → `/gtm-docs`.
- Marketing copy → `/gtm-blog`, `/gtm-socials`.

## Inputs
- **Required:** the code (repo/PR) in local context; `drafts/<slug>/blog.md`.
- **Optional:** target stack/chain, prior tutorials to match, video length, demo host.

## Process
1. **Read the code** and actually run the happy path. Every step must be verified — no
   "should work." Load `references/brand-style.md`.
2. **Tutorial / quickstart.** Write a linear, copy-pasteable path from zero to first
   result: prerequisites, install, minimal config, the smallest meaningful success, and a
   "you should now see …" checkpoint. Prefer <10 minutes to first success.
3. **Starter repo / template.** Scaffold a minimal runnable project (README, env example,
   one working example, clear run command). Keep dependencies pinned. Put it under
   `drafts/<slug>/starter/` (or note the target GitHub repo to publish to).
4. **Video scripts.** A short (~1–2 min) "what + why" and a longer walkthrough script keyed
   to the tutorial steps.
5. **Interactive demo / playground.** Where feasible, a runnable demo (hosted notebook,
   web playground, or a one-command `docker compose`/script). Note the hosting plan.
6. **Other conversion assets** as the plan calls for (cheatsheet, migration guide).
7. **Optional live component:** outline a workshop / office hours / launch stream.
8. **Write/collect** outputs under `drafts/<slug>/devrel/` and update Notion `Post Channels`
   with `Docs`/`Event` as relevant; `Content Status = 🚧 In Progress`.
9. **Technical review.** Flag anything unverified; surface for BK's accuracy check before
   these back the distribution push.

## Output — `drafts/<slug>/devrel/`
```
devrel/
├── tutorial.md          # step-by-step quickstart, verified
├── starter/             # runnable starter repo/template (README + example)
├── video-scripts.md     # short + walkthrough scripts
├── demo.md              # interactive demo/playground + hosting plan
└── live.md              # optional workshop/office-hours outline
```
Goal line at the top of `tutorial.md`: **time-to-first-success target: <N> min**.

## Guardrails
- Run everything; every command verified against the real code. Mark gaps `[VERIFY]`.
- Pin versions; no fabricated APIs or flags.
- Correct terminology/product names (STYLE.md).
- Publishing a starter repo to a live GitHub org is a gated action — get BK approval
  (see `references/review-gates.md`); never push to a protected branch unattended.

## Next
Runs in parallel with `/gtm-docs`. Both complete before Phase 4 distribution.
