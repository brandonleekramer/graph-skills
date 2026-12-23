# GTM Content & Assets Workflow — Skill Graph

> Working diagrams for a code-driven, skill-orchestrated GTM engine for **developer / protocol tooling**.
> This is the finalized workflow map — v1 decisions are captured in section 5 and a few open items are parked in section 6.

**Legend**

| Style | Meaning |
|---|---|
| 🔵 **Workflow step** — blue | A step performed inside the GTM workflow |
| 🔴 **External stakeholder** — red | An input that enters from outside this workflow/phase (a team idea, an engineer's code, an upstream hand-off) |
| 🟣 **Skill** — violet | A `/slash` skill that automates the step |
| 🟠 **Gate** — orange | A human review / approval checkpoint |
| ⬛ **Store** — slate | A system of record (Notion, Drive, repo) |

Mermaid `classDef` colors distinguish workflow steps (blue) from external-stakeholder inputs (red), alongside skills (violet), gates (orange), and stores (slate). 🆕 marks steps that are new relative to your original draft.

---

## 1. Master Flow — the GTM engine as a loop, not a line

The single most important change from your draft: **this is a cycle**. Phase 5 (tracking) feeds learnings back into Phase 0 (positioning) so every launch makes the next one sharper. A linear pipeline treats every launch as a one-off; a loop compounds.

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'clusterBkg':'#ffffff','clusterBorder':'#000000','titleColor':'#000000','tertiaryColor':'#000000','tertiaryTextColor':'#ffffff','lineColor':'#94a3b8'}}}%%
flowchart TD
    classDef existing fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef external fill:#dc2626,stroke:#b91c1c,color:#ffffff;
    classDef new fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef skill fill:#7c3aed,stroke:#6d28d9,color:#ffffff;
    classDef gate fill:#ea580c,stroke:#c2410c,color:#ffffff;
    classDef store fill:#475569,stroke:#334155,color:#ffffff;

    START(["New product/feature"]):::external

    subgraph P0["Phase 0 · Positioning & Research 🆕"]
        RES["Define ONE core message, ICP,<br/>SEO + AEO targets, competitive angle"]:::new
        BRIEF["/gtm-brief → brief.md"]:::skill
    end

    subgraph P1["Phase 1 · Campaign Plan & Blog"]
        CAMP["/gtm-campaign → PLAN.md<br/>strategy, personas, channels, SEO/AEO"]:::skill
        DL["Download code into local context"]:::external
        BLOG["/gtm-blog → draft blog"]:::skill
    end

    subgraph P2["Phase 2 · Social & Design"]
        SOC["/gtm-socials → all social copy"]:::skill
        DES["/design:blog-header<br/>→ card, SEO, header"]:::skill
    end

    subgraph P3["Phase 3 · DevRel & Technical Assets"]
        DOCS["/gtm-devrel → tutorials, video,<br/>starter repos, demos"]:::skill
        GDOCS["/gtm-docs → new page +<br/>edits to existing docs 🆕"]:::skill
        DEVREL["Interactive demo / workshop /<br/>office hours 🆕"]:::new
    end

    subgraph P4["Phase 4 · Schedule & Distribute"]
        SCHED["/gtm-schedule → Notion calendar"]:::skill
        DIST["/gtm-distribute → dev communities,<br/>newsletter, partners, syndication 🆕"]:::skill
    end

    subgraph P5["Phase 5 · Track, Attribute & Learn"]
        TRACK["Tracking dashboard: GitHub, X,<br/>page views, activation"]:::existing
        UTM["/gtm-utmlinks → tagged links + attribution 🆕"]:::skill
        RETRO["/gtm-retro → what worked, next bets 🆕"]:::skill
    end

    CAL[("🗄️ Notion Content Calendar<br/>all scheduling + tracking")]:::store
    REPO[("🗄️ Local GitHub repo<br/>brand assets + docs")]:::store

    START --> RES --> BRIEF
    BRIEF -.review.-> G0{{"🔷 Message approved?"}}:::gate
    G0 --> CAMP --> BLOG
    G0 --> DL --> BLOG
    BLOG -.review.-> G1{{"🔷 Blog + plan approved?"}}:::gate
    G1 --> SOC --> DES
    DES -.review.-> G2{{"🔷 Brand / legal check"}}:::gate
    G1 --> DOCS --> DEVREL
    G1 --> GDOCS --> REPO
    DOCS --> REPO
    G2 --> SCHED
    DEVREL --> SCHED
    SCHED --> CAL --> G3{{"🔷 Schedule approved?"}}:::gate --> DIST
    DIST --> UTM --> TRACK --> RETRO
    RETRO -.feeds next launch.-> RES

    REPO -.brand assets pulled by.-> SOC

    style P0 fill:#ffffff,stroke:#000000,color:#000000
    style P1 fill:#ffffff,stroke:#000000,color:#000000
    style P2 fill:#ffffff,stroke:#000000,color:#000000
    style P3 fill:#ffffff,stroke:#000000,color:#000000
    style P4 fill:#ffffff,stroke:#000000,color:#000000
    style P5 fill:#ffffff,stroke:#000000,color:#000000
    linkStyle default stroke:#94a3b8,stroke-width:1.5px
```

---

## 2. Modular Phase Diagrams

### Phase 0 · Positioning & Research 🆕 (new phase)

Before a single word is written, decide what you're actually claiming and who it's for. For dev tooling this is where you win or lose SEO/AEO — the keywords and questions you target here determine whether developers (and the LLMs they now ask) ever find the content.

```mermaid
flowchart LR
    classDef existing fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef external fill:#dc2626,stroke:#b91c1c,color:#ffffff;
    classDef new fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef skill fill:#7c3aed,stroke:#6d28d9,color:#ffffff;
    classDef gate fill:#ea580c,stroke:#c2410c,color:#ffffff;

    IN(["Idea / codebase"]):::external --> S["/gtm-brief"]:::skill
    S --> M["Core message<br/>1 sentence"]:::new
    S --> P["Persona / ICP<br/>who + their job-to-be-done"]:::new
    S --> K["SEO + AEO keyword research<br/>search terms + questions LLMs get asked"]:::new
    S --> C["Competitive / positioning angle<br/>why this vs. alternatives"]:::new
    S --> F["Funnel goal<br/>awareness vs. activation"]:::new
    M & P & K & C & F --> BRIEF["brief.md"]:::new
    BRIEF --> G{{"🔷 BK sign-off"}}:::gate
```

### Phase 1 · Campaign Plan & Blog

Plan the whole campaign first, then write the blog from that context. The brief from Phase 0 feeds `/gtm-campaign`, which produces `PLAN.md` (strategy, personas, channels, SEO/AEO). `/gtm-blog` then writes the blog against that plan plus the code in local context, so the story is aimed at the target message, personas, and keywords from the start — not just "what the code does."

```mermaid
flowchart TD
    classDef existing fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef external fill:#dc2626,stroke:#b91c1c,color:#ffffff;
    classDef new fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef skill fill:#7c3aed,stroke:#6d28d9,color:#ffffff;
    classDef gate fill:#ea580c,stroke:#c2410c,color:#ffffff;

    BRIEF["brief.md 🆕"]:::new --> C["/gtm-campaign"]:::skill
    C --> PLAN["PLAN.md"]:::existing
    PLAN --> P1["Strategy + goals"]:::existing
    PLAN --> P2["Personas"]:::existing
    PLAN --> P3["Channel plan 🆕"]:::new
    PLAN --> P4["SEO + AEO steps"]:::existing
    PLAN --> P5["Success metrics + UTM plan 🆕"]:::new
    PLAN --> B["/gtm-blog"]:::skill
    DL["Download code into local context"]:::external --> B
    B --> DRAFT["Blog draft<br/>story of product/feature"]:::existing
    DRAFT --> G{{"🔷 Technical accuracy + narrative review"}}:::gate
```

### Phase 2 · Social Content & Design

Your existing steps. Addition: channel-native variants (X/Farcaster thread vs. LinkedIn vs. short-form video hook) rather than one copy reflowed, plus pulling brand assets from the GitHub repo.

```mermaid
flowchart TD
    classDef existing fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef external fill:#dc2626,stroke:#b91c1c,color:#ffffff;
    classDef new fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef skill fill:#7c3aed,stroke:#6d28d9,color:#ffffff;
    classDef store fill:#475569,stroke:#334155,color:#ffffff;

    BLOG["Approved blog"]:::external --> S["/gtm-socials"]:::skill
    S --> X["X / Farcaster thread"]:::existing
    S --> LI["LinkedIn post"]:::existing
    S --> HOOK["Short-form video hook / script 🆕"]:::new
    S --> COMM["Community post (Discord/Reddit/HN) 🆕"]:::new
    BLOG --> D["/design:blog-header"]:::skill
    D --> H["Card · SEO · Header images"]:::existing
    D --> COV["Social covers per platform<br/>🚧 planned /social-cover"]:::existing
    LIB[("🗄️ Brand assets<br/>local GitHub repo")]:::store -.templates/logos.-> D
    X & LI & HOOK & COMM & H & COV --> LIB
```

### Phase 3 · DevRel & Technical Assets

Your original `/gtm-docs` is renamed **`/gtm-devrel`** — the backbone that turns code + blog into tutorials, video scripts, starter repos, and demos. A dedicated **`/gtm-docs`** now owns formal documentation: it creates a new standalone docs page and reviews the existing docs to propose edits as a `docs-plan.md`, then applies the approved changes on a new git branch. For dev tooling, **conversion happens in the docs and the first successful integration**, not on social — so these resources are built *before* any distribution begins.

```mermaid
flowchart TD
    classDef existing fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef external fill:#dc2626,stroke:#b91c1c,color:#ffffff;
    classDef new fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef skill fill:#7c3aed,stroke:#6d28d9,color:#ffffff;
    classDef gate fill:#ea580c,stroke:#c2410c,color:#ffffff;

    SRC["Code + approved blog"]:::external --> DEVREL["/gtm-devrel"]:::skill
    DEVREL --> D2["Step-by-step tutorial / quickstart"]:::existing
    DEVREL --> D3["Video scripts"]:::existing
    DEVREL --> D4["Other conversion assets"]:::existing
    DEVREL --> D5["Runnable starter repo / template 🆕"]:::new
    DEVREL --> D6["Interactive demo / playground 🆕"]:::new
    SRC --> DOCS["/gtm-docs 🆕"]:::skill
    DOCS --> NEWPAGE["New standalone docs page 🆕"]:::new
    DOCS --> DPLAN["docs-plan.md<br/>proposed edits to existing docs 🆕"]:::new
    DPLAN --> GDOC{{"🔷 Docs edits approved?"}}:::gate
    GDOC --> BRANCH["Approved edits on new git branch 🆕"]:::new
    SRC --> LIVE["Live workshop / office hours /<br/>launch stream 🆕"]:::new
    D5 & D6 --> ACT["Goal: fast time-to-first-success"]:::new
```

### Phase 4 · Schedule & Distribute

The flow is a chain, not a hub-and-spoke: `/gtm-schedule` logs everything into the **Notion Content Calendar** first (the single record of every campaign), then `/gtm-distribute` pushes each piece out to its channel, and `/gtm-utmlinks` tags every link so the tracking dashboard can attribute what landed. **Channels in scope for v1:** X/Twitter, LinkedIn, Discord, and Reddit — with Farcaster and others deferred to later. Distribution is its own step between the calendar and the dashboard because the places developers hang out aren't on the calendar.

```mermaid
flowchart TD
    classDef existing fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef external fill:#dc2626,stroke:#b91c1c,color:#ffffff;
    classDef new fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef skill fill:#7c3aed,stroke:#6d28d9,color:#ffffff;
    classDef store fill:#475569,stroke:#334155,color:#ffffff;
    classDef gate fill:#ea580c,stroke:#c2410c,color:#ffffff;

    CONTENT["Approved social + assets"]:::external --> SCH["/gtm-schedule"]:::skill
    SCH --> CAL[("🗄️ Notion Content Calendar<br/>all scheduling + tracking")]:::store
    CAL --> G3{{"🔷 Schedule approved?"}}:::gate
    G3 --> DIST["/gtm-distribute 🆕"]:::skill
    DIST --> NOW["Channels now — v1:<br/>X/Twitter, LinkedIn, Discord, Reddit"]:::existing
    DIST --> LATER["Channels later:<br/>Farcaster + others 🆕"]:::new
    DIST --> PART["Partner + ecosystem<br/>co-marketing"]:::new
    DIST --> AMP["Team + founder amplification"]:::new
    NOW & LATER & PART & AMP --> UTM["/gtm-utmlinks → tagged links 🆕"]:::skill
    UTM --> DASH["Tracking dashboard<br/>(Phase 5)"]:::existing
```

### Phase 5 · Track, Attribute & Learn

Your tracking page is the right instinct — but measure **activation, not vanity**, tie results to channels via UTMs, and close the loop with a retro that seeds the next launch.

```mermaid
flowchart TD
    classDef existing fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef external fill:#dc2626,stroke:#b91c1c,color:#ffffff;
    classDef new fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef skill fill:#7c3aed,stroke:#6d28d9,color:#ffffff;
    classDef store fill:#475569,stroke:#334155,color:#ffffff;

    UTM["/gtm-utmlinks → tagged links<br/>for every channel 🆕"]:::external --> DASH
    DASH["Tracking dashboard (custom UI)"]:::existing --> V1["GitHub: stars, forks, clones, PRs"]:::existing
    DASH --> V2["X / Farcaster: reach, engagement"]:::existing
    DASH --> V3["Page views / traffic by source"]:::existing
    DASH --> A1["Activation: signups, first integration,<br/>time-to-first-success 🆕"]:::new
    DASH --> A2["Attribution by UTM / channel 🆕"]:::new
    V1 & V2 & V3 & A1 & A2 --> RETRO["/gtm-retro 🆕"]:::skill
    RETRO --> LEARN["Learnings + next bets"]:::new
    LEARN -.feeds Phase 0.-> NEXT(["Next launch"]):::new
    DASH --> REC[("🗄️ Metrics history")]:::store
```

---

## 3. Skills Inventory

| Skill | Input → Output | Phase |
|---|---|---|
| `/gtm-brief` | idea/code → `brief.md` (message, ICP, keywords/AEO, positioning) | 0 |
| `/gtm-campaign` | brief.md → `PLAN.md` (strategy, personas, channels, SEO/AEO, metrics + UTM) | 1 |
| `/gtm-blog` | brief.md + PLAN.md + code context → blog draft | 1 |
| `/gtm-socials` | blog → channel-native social copy | 2 |
| `/design:blog-header` ↗ | blog → card, SEO, and header images (moved to the [`design`](../design/) plugin) | 2 |
| `/gtm-devrel` | code+blog → tutorials, quickstart, video scripts, starter repo, demo | 3 |
| `/gtm-docs` | code+blog → new standalone docs page; `docs-plan.md` of edits to existing docs → approved on a new git branch | 3 |
| `/gtm-schedule` | assets → Notion calendar entries | 4 |
| `/gtm-distribute` | assets → earned/community/partner placement plan | 4 |
| `/gtm-utmlinks` | channel plan → tagged links + attribution table | 4 |
| `/gtm-retro` | metrics → learnings + next-launch inputs | 5 |

---

## 4. Developer Activation Funnel — map content to stages

The reason to separate "vanity" from "activation" metrics: for dev tooling, a viral post that produces zero integrations is a failure, and a quiet post that produces 20 shipped subgraphs is a win. Map each asset to the funnel stage it serves so you're not over-investing at the top.

```mermaid
flowchart TD
    classDef stage fill:#475569,stroke:#334155,color:#ffffff;
    classDef asset fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef metric fill:#0891b2,stroke:#0e7490,color:#ffffff;

    AW["AWARENESS"]:::stage --> AWa["Social threads, HN/Reddit, blog SEO/AEO"]:::asset --> AWm["Metric: reach, impressions, referral traffic"]:::metric
    IN["INTEREST"]:::stage --> INa["Blog deep-dive, demo video, docs landing"]:::asset --> INm["Metric: time on page, docs visits, repo stars"]:::metric
    TR["TRIAL"]:::stage --> TRa["Quickstart, starter repo, playground"]:::asset --> TRm["Metric: repo clones, quickstart starts"]:::metric
    AC["ACTIVATION"]:::stage --> ACa["Tutorial, office hours, support"]:::asset --> ACm["Metric: first successful integration ⭐"]:::metric
    RE["RETENTION / ADVOCACY"]:::stage --> REa["Changelog, community, showcases"]:::asset --> REm["Metric: repeat usage, community posts"]:::metric

    AW --> IN --> TR --> AC --> RE
```

---

## 5. Decisions — v1 scope

**Channels.** In scope for v1: **X/Twitter, LinkedIn, Discord, Reddit**. Deferred to later: **Farcaster and others**. (Reflected in the Phase 4 diagram.)

**Review gates.** **BK owns and leads every review gate** across all phases — message sign-off, blog + plan, brand/legal, docs-edit approval, and schedule approval.

**Systems of record — two canonical stores.** The **Notion Content Calendar** holds all scheduling and campaign tracking; **brand assets (and docs) live in a local GitHub repo**. These replace the earlier single "asset library" node.

**Automation vs. human-in-the-loop.** BK stays in the loop on every gate for the first several runs; a step only graduates to unattended once it has proven out.

---

## 6. Decide later

- **Primary activation metric.** The single metric that defines success per launch is still open — candidates: signups, first successful integration, or time-to-first-success. Lock this in before the first live run.
- **Changelog / release notes as content** — for tooling, the release itself is a recurring content stream; wire it into the pipeline.
- **A/B test hooks / headlines** — cheap to try the top-of-funnel line two ways.
- **Skill governance / versioning** — as this grows to 10+ skills, version them and keep a shared prompt/style guide so outputs stay on-brand.
- **Localization** — only if you have a meaningful non-English dev audience.
