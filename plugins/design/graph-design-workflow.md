# Design Workflow — Skill Graph

> Working diagrams for The Graph's design production workflows. Design is **human-in-the-loop
> and multi-tool**: a generative model makes the art, a design tool composes the type and logo
> lockups, and a human judges at two points. The first workflow mapped here is **blog headers**.

**Legend**

| Style | Meaning |
|---|---|
| 🔵 **Workflow step** — blue | A step performed inside the design workflow |
| 🔴 **External input** — red | An input that enters from outside this workflow (an approved blog, a human's taste call, an external model) |
| 🟣 **Skill** — violet | A `/slash` skill that automates or carries the step |
| 🟠 **Gate** — orange | A human review / approval checkpoint |
| ⬛ **Store** — slate | A system of record (repo folder, Notion, blog CMS) |

Same `classDef` palette as [`../marketing/graph-marketing-workflow.md`](../marketing/graph-marketing-workflow.md) so the two maps read as one system.

---

## 1. Master Flow — blog headers, end to end

The shape to notice: **one base image, three exports**. The expensive, taste-driven work
happens once (step 1); everything after it is deterministic composition. That is why the human
checkpoint sits *between* generation and composition — rejecting a base image costs one prompt,
rejecting a finished set costs three.

```mermaid
%%{init: {'theme':'base', 'themeVariables': {'clusterBkg':'#ffffff','clusterBorder':'#000000','titleColor':'#000000','tertiaryColor':'#000000','tertiaryTextColor':'#ffffff','lineColor':'#94a3b8'}}}%%
flowchart TD
    classDef existing fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef external fill:#dc2626,stroke:#b91c1c,color:#ffffff;
    classDef new fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef skill fill:#7c3aed,stroke:#6d28d9,color:#ffffff;
    classDef gate fill:#ea580c,stroke:#c2410c,color:#ffffff;
    classDef store fill:#475569,stroke:#334155,color:#ffffff;

    START(["Approved blog + title<br/>+ visual inspiration"]):::external
    SKILL["/blog-header"]:::skill

    subgraph S1["Step 1 · Base image generation"]
        TRAIN[("🗄️ design/blog-training/<br/>brand context set")]:::store
        GEN["ChatGPT — generate base art<br/>inspiration + space + ethereal darkness"]:::external
        PICK["Human picks the keeper"]:::new
    end

    subgraph S2["Step 2 · Variants & composition"]
        DESIGN["Claude Design — The Graph's account<br/>compose from the base image"]:::external
        CARD["Card · 1600×900<br/>no words, no logos"]:::new
        SEO["SEO · 1600×900<br/>title + logo/rule top<br/>+ thegraph.com/rule bottom"]:::new
        HEAD["Header · 3750×1250<br/>no words, no logos"]:::new
    end

    subgraph S3["Step 3 · Land & publish"]
        NAME["Rename to convention<br/>thegraph-&lt;slug&gt;-&lt;variant&gt;-&lt;WxH&gt;.png"]:::new
        REPO[("🗄️ design/blog-headers/")]:::store
        STAGE["Load into blog staging"]:::new
    end

    NOTION[("🗄️ Notion Content Tracker<br/>Design Status")]:::store

    START --> SKILL
    SKILL --> TRAIN
    TRAIN -.brand context.-> GEN
    SKILL -.prompt 1.-> GEN
    GEN --> PICK
    PICK -.reject → reprompt.-> GEN
    PICK --> DESIGN
    SKILL -.prompt 2 + specs.-> DESIGN
    DESIGN --> CARD
    DESIGN --> SEO
    DESIGN --> HEAD
    CARD --> G2{{"🔷 G2 · Brand / legal check<br/>logo usage, clear-space, in-image claims"}}:::gate
    SEO --> G2
    HEAD --> G2
    G2 -.reject.-> DESIGN
    G2 --> NAME --> REPO --> STAGE
    SKILL -.Design Status.-> NOTION
    STAGE --> NOTION

    style S1 fill:#ffffff,stroke:#000000,color:#000000
    style S2 fill:#ffffff,stroke:#000000,color:#000000
    style S3 fill:#ffffff,stroke:#000000,color:#000000
    linkStyle default stroke:#94a3b8,stroke-width:1.5px
```

---

## 2. Step Diagrams

### Step 1 · Base image generation

The only step where taste is the bottleneck. The `design/blog-training/` folder is doing real
work here: it is not decoration, it is the brand context set that keeps generated art inside
The Graph's visual language (space, depth, ethereal darkness) instead of generic tech-gradient
slop. Attach it *before* prompting, every time.

```mermaid
flowchart LR
    classDef existing fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef external fill:#dc2626,stroke:#b91c1c,color:#ffffff;
    classDef new fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef skill fill:#7c3aed,stroke:#6d28d9,color:#ffffff;
    classDef gate fill:#ea580c,stroke:#c2410c,color:#ffffff;
    classDef store fill:#475569,stroke:#334155,color:#ffffff;

    T[("design/blog-training/")]:::store --> A["Attach folder as context<br/>in ChatGPT"]:::new
    A --> P["Prompt with {inspiration}<br/>+ space + ethereal darkness"]:::new
    P --> O["2–4 candidate base images"]:::external
    O --> J{{"🔷 Which one carries the post?"}}:::gate
    J -.no.-> P
    J -.yes.-> K["Base image → step 2"]:::new
```

### Step 2 · Variants & composition

One input, three outputs. Claude Design runs under **The Graph's account** so it has the brand
system on hand. The SEO variant is the only one that gets type — and it is the one that shows
up in link unfurls, so it carries the title, the logo lockup, and the `thegraph.com` footer.

```mermaid
flowchart LR
    classDef existing fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef external fill:#dc2626,stroke:#b91c1c,color:#ffffff;
    classDef new fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef skill fill:#7c3aed,stroke:#6d28d9,color:#ffffff;
    classDef gate fill:#ea580c,stroke:#c2410c,color:#ffffff;

    B["Base image"]:::new --> D["Claude Design<br/>The Graph's account"]:::external
    T["{Blog title}"]:::external --> D
    D --> C["Card · 1600×900<br/>clean art, no type"]:::new
    D --> S["SEO · 1600×900<br/>title · logo + rule top<br/>thegraph.com + rule bottom"]:::new
    D --> H["Header · 3750×1250<br/>wide hero, no type"]:::new
    C --> G{{"🔷 G2 brand / legal"}}:::gate
    S --> G
    H --> G
```

### Step 3 · Land & publish

```mermaid
flowchart LR
    classDef new fill:#2563eb,stroke:#1d4ed8,color:#ffffff;
    classDef store fill:#475569,stroke:#334155,color:#ffffff;
    classDef gate fill:#ea580c,stroke:#c2410c,color:#ffffff;

    G{{"🔷 G2 approved"}}:::gate --> DL["Download all three"]:::new
    DL --> RN["Rename to convention"]:::new
    RN --> R[("design/blog-headers/")]:::store
    R --> ST["Load into blog staging<br/>card → index, SEO → OG tag, header → hero"]:::new
    ST --> N[("Notion: Design Status ✅")]:::store
```

---

## 3. Variant spec

| Variant | Canvas | Type / logos | Where it appears | Filename |
|---|---|---|---|---|
| Card | 1600 × 900 | None | Blog index / in-feed card | `thegraph-<slug>-card-1600x900.png` |
| SEO | 1600 × 900 | Title; logo + rule top; `thegraph.com` + rule bottom | OG image, link unfurls, social preview | `thegraph-<slug>-seo1600-1600x900.png` |
| Header | 3750 × 1250 | None | Wide hero at top of post | `thegraph-<slug>-header3750-3750x1250.png` |

Card and Header are the same art at different crops — Card is square-ish for feeds, Header is
a wide letterbox for the hero. Compose the SEO variant last, on top of the Card crop, so the
title sits in the same safe area every time.

---

## 4. Where this sits in the GTM loop

Design is **Phase 2** of the marketing launch loop and owns gate **G2**. Splitting it into its
own plugin does not move it in the loop — `/gtm-socials` still runs alongside, and
`/gtm-schedule` still waits on G2.

```
Phase 1  /gtm-blog ──approved blog──► Phase 2  /gtm-socials
                                                /design:blog-header  ──G2──► Phase 4  /gtm-schedule
```

---

## 5. Open items

- **Automate step 3.** Downloading and renaming three files by hand is the most mechanical
  part of the workflow and the easiest to script.
- **Base-image reuse.** A campaign with multiple posts should share one base image with
  different crops rather than regenerating art per post. Not yet specified.
- **Light-mode variants.** Every current header is dark. If the blog ever ships a light theme,
  the spec doubles.
- **`blog-training` curation.** The reference set grows by accretion. It should be pruned to
  the images that actually represent the current brand, or generation quality drifts with it.
- **Planned siblings:** `/social-cover` (per-platform covers, currently orphaned by the
  `/gtm-designs` split), `/event-graphic`, `/deck-template`.
