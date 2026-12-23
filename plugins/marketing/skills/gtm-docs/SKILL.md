---
name: gtm-docs
description: >
  Phase 3 of The Graph GTM workflow. Own formal documentation for a launch: create a new
  standalone docs page AND review the existing docs to propose edits as a docs-plan.md,
  then apply the approved changes on a new git branch. Use when the user says "/gtm-docs",
  "write the docs page", "update the docs for this feature", "propose docs edits",
  "docs-plan", or when a launch needs reference documentation (not a tutorial — that's
  /gtm-devrel, and not the blog — that's /gtm-blog). Ends at gate GDOC (BK approves the
  docs edits) before anything is committed to a shared branch.
---

# /gtm-docs — Documentation

Formal reference docs are where developer conversion is retained. This skill creates the
new page a launch needs and proposes precise edits to existing docs, then stages approved
changes on a branch for review — it never edits shared docs in place without a gate.

## When to use
- A launch introduces a feature that needs a new docs page and/or edits to existing docs.

## When NOT to use
- Step-by-step tutorial / starter repo / demo → `/gtm-devrel`.
- Marketing narrative → `/gtm-blog`.

## Inputs
- **Required:** the code (repo/PR) in local context; `drafts/<slug>/blog.md`.
- **Optional:** `DOCS_PATH` (where docs live). Defaults: in-repo product docs under
  `products/<product>.md`; the canonical public docs site is the external
  `graphprotocol/docs` repo — confirm the target with BK before touching it.

## Process
1. **Read the code** and `references/brand-style.md`. Verify every documented behavior
   against the repo (CLAUDE.md: never invent features/flags; verify chain support via
   `networks-registry/`).
2. **Locate the docs.** Determine `DOCS_PATH` for this product (e.g. `products/<product>.md`
   in-repo, or the external docs repo). Read the surrounding structure so the new page fits
   the existing IA.
3. **New standalone page.** Draft `drafts/<slug>/docs/<page>.md` (or directly in the docs
   tree on a branch — see step 6): purpose, prerequisites, reference of the API/config,
   examples validated against code, links to quickstart (`/gtm-devrel`) and related pages.
4. **Review existing docs.** Scan the current docs for pages this launch affects
   (outdated behavior, new params, cross-links) and record precise, minimal edits.
5. **Write `docs-plan.md`** — one row per proposed edit: file, location, current → proposed,
   why. Keep edits surgical.
6. **Branch (do not touch main).** Create a new git branch
   `docs/<slug>-<yyyymmdd>` in the docs repo. Stage the new page + proposed edits there.
   Use `git` directly; commit with a clear message. Do NOT merge or push to a protected
   branch.
7. **Gate GDOC.** Set the Notion row's `Content Status = ⚠️ BK to Review`, add `Docs` to
   `Post Channels`, and surface `docs-plan.md` + the branch diff for BK. Apply only the
   approved edits; open the PR only after approval.

## Output
- `drafts/<slug>/docs/<page>.md` — the new standalone page (draft copy).
- `drafts/<slug>/docs/docs-plan.md` — table of proposed edits to existing docs.
- Git branch `docs/<slug>-<date>` with the new page + approved edits staged.

`docs-plan.md` format:
```markdown
# Docs Plan — <Product/Feature> (slug: <slug>)
| File | Location | Current | Proposed | Why |
|---|---|---|---|---|
| products/<product>.md | "Networks" section | lists N chains | add <chain> | new support (verify registry) |
```

## Guardrails
- Verify everything against code + `networks-registry/`; no invented APIs.
- Surgical edits only; preserve existing IA and voice.
- **Git is gated:** branch yes; commit to a feature branch yes; merge/push to protected
  branches / open PR only after GDOC approval. Never do destructive git ops unattended
  (see `references/review-gates.md`).

## Next
Runs in parallel with `/gtm-devrel`. Both done before Phase 4 distribution.
