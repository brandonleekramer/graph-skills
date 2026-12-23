# Verification for the monthly recap

Read `../../newsletter-quarterly/references/verification.md` first. These are the extra
traps specific to the monthly package.

## Live URLs drift after publish

The October 2026 recap links the REO retrospective as `/blog/rewards-eligibility-oracle-progress/`
(the draft URL), while the blog index lists it at `/blog/reo-two-months-retrospective/`.
Before publishing, open every `thegraph.com/blog/...` link in the draft and confirm it
resolves. Take URLs from the live blog index, never from a draft file.

## Draft and published text differ

BK edits the Google Doc after the draft is written (October's published post changed the
Studio cleanup date and several section titles). When a published version exists, the
published version wins. When writing the next month, read last month's live post, not its
draft.

## GOH summaries are written from the deck

Most forum summaries say "drafted without a transcript". Anything said only on the call is
missing, and slide figures may have been corrected live. Flag each headline figure as
"deck figure" in the inventory, and list in the open items any figure that should be
checked against the recording.

## Same item, different weeks

An item announced on one call and live on a later one appears in both decks with different
tense and sometimes different numbers. Report the final state and the date it took effect.
Keep the announcement date only when Indexers needed the notice period.

## Month boundaries

- A GOH on the 1st or 2nd of the next month recaps the last days of this month. Use it for
  facts dated inside the window only.
- A blog post published on the 1st to 3rd of the next month may be referenced as "on
  November 2, the Foundation published..." if it reports on this month's work (October did
  this with the REO retrospective). Mark it as an open item until the URL is live.

## Repo tracker scope

The tracker covers 169+ repos, including competitors and community repos. Only The Graph's
own repos and named ecosystem partners (StreamingFast, Pinax, InfraDAO, GraphOps) go into
the recap. Commits without a release are not news.
