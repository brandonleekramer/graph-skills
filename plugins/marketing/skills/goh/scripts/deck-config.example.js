/**
 * Example Graph Office Hours deck config (the Sept 8, 2026 deck).
 * Copy this per week, edit the CONTENT, then:
 *   node build-deck.js my-week.js "GOH <Mon D YYYY>.pptx"
 *
 * Slide types (see build-deck.js for exact fields):
 *   title     - opener + numbered agenda (agenda auto-numbers/auto-colors)
 *   team      - avatar grid (people: {name, role})
 *   cards     - 3 or 4 numbered cards (cards: {heading, body}); optional chip, subtitle, note
 *   twoCol    - two bullet panels (left/right: {heading, bullets[]}); optional chip
 *   statCards - left stat card(s) + right text cards; leftStats:{big,label,sublines?}, rightCards:{heading,body,numbered?}
 *   comingUp  - two context cards + a "coming up" card with dated chip rows (chain-deals pattern)
 *   closing   - full-bleed closing slide (sections: {heading, lines[]})
 *
 * `color` fields accept a palette name (PURPLE, TEAL, SUBBLUE, MUSTARD, MAGENTA,
 * DEEPPUR, BLUE, MINT, WHITE) or a hex string. Omit to auto-pick from the rotation.
 * Keep the agenda order and the slides in the same order.
 */
const AGENDA = [
  { label: "New team members" }, { label: "Subgraph Studio" }, { label: "Chain deals" },
  { label: "Innovation Allocation" }, { label: "Rewards Eligibility Oracle" },
  { label: "Direct Indexer Payments" }, { label: "Liquid Staking Initiative" },
  { label: "EthOnline 2026" }, { label: "Open Q&A" },
];

const deck = {
  meta: { title: "Graph Office Hours — September 8, 2026", footer: "Graph Office Hours  ·  Sept 8, 2026" },
  slides: [
    { type: "title", eyebrow: "The Graph Foundation", title: "Graph Office Hours",
      subtitle: "Weekly community & ecosystem call", ledBy: "Led by The Graph Foundation",
      date: "Tuesday, September 8, 2026", timeLoc: "17:00 UTC  ·  Discord stage", agenda: AGENDA },

    { type: "team", title: "New at The Graph Foundation",
      subtitle: "Five new team members strengthening protocol and engineering",
      people: [
        { name: "Carlos", role: "Network Infrastructure Lead", color: "PURPLE" },
        { name: "Tomas", role: "Protocol Team Lead", color: "SUBBLUE" },
        { name: "Miguel", role: "Senior Protocol Engineer", color: "TEAL" },
        { name: "Samuel", role: "Software Engineer", color: "MUSTARD" },
        { name: "Juan", role: "Senior Software Engineer", color: "MAGENTA" },
      ] },

    { type: "cards", title: "Subgraph Studio", subtitle: "Bringing more Subgraphs to the Network",
      cards: [
        { heading: "More Subgraphs on the Network", body: "The aim is to move more Studio Subgraphs onto the decentralized Network, growing what the Network serves.", color: "PURPLE" },
        { heading: "A phased rollout", body: "We expect this to happen in phases, bringing Subgraphs across in defined subsets rather than all at once.", color: "SUBBLUE" },
        { heading: "Pricing under review", body: "We are exploring a likely change to Subgraph Studio pricing. Details to be shared as the plan firms up.", color: "MUSTARD" },
      ] },

    { type: "comingUp", title: "Chain deals", subtitle: "Ecosystem momentum on new network integrations",
      contextCards: [
        { heading: "Handoff complete", body: "Chain deals from Edge & Node have moved to The Graph Foundation.", color: "PURPLE" },
        { heading: "In contracting", body: "Most deals are finalizing in contract; more are in progress on Subgraphs and in discussion for Substreams.", color: "SUBBLUE" },
      ],
      comingUpRows: [
        { text: "HyperEVM extended blocks on Substreams", chip: "THIS WEEK", color: "MINT" },
        { text: "Arc Subgraphs, and likely Substreams too", chip: "SEPT 16", color: "MUSTARD" },
      ],
      note: "Plus several more chain integrations in progress and in discussion." },

    { type: "statCards", title: "Innovation Allocation", chip: "APPROVED · LIVE SEPT 1", chipColor: "MINT",
      subtitle: "GIP-0089, ratified by The Graph Council",
      leftStats: [{ big: "20%", label: "of SubgraphService issuance now routes to the Foundation-managed Innovation Allocation.", color: "MUSTARD",
        sublines: [["24.146 GRT / block", "redirected"], ["120.73 GRT / block", "total issuance, unchanged"], ["96.584 GRT / block", "now to the SubgraphService"]] }],
      rightCards: [
        { heading: "How it works", body: "A new deployment of the existing, audited DirectAllocation contract, routed through the Issuance Allocator (GIP-0088). No new contract code. The Foundation's budget stays accountable to The Graph Council.", color: "PURPLE" },
        { heading: "What it funds", body: "Operational continuity, a unified product interface across Subgraphs, real-time streams, Token API and RPC, partner-led onboarding of new data service providers, and direct ownership of chain integrations. It replaces broad, open-ended grants with directed capital.", color: "MUSTARD" },
      ] },

    { type: "twoCol", title: "Rewards Eligibility Oracle", chip: "LIVE NOW", chipColor: "MAGENTA",
      subtitle: "Indexing rewards move from proof of presence to proof of work",
      left: { heading: "Where it stands", color: "MAGENTA", bullets: [
        "REO is running on The Graph Network today (GIP-0079, integrated via GIP-0086).",
        "It ties indexing rewards to the service an Indexer delivers, not just presence.",
        "Today's standard: serve at least one qualifying query on 5 or more days in a rolling 28-day window.",
        "Every Indexer's status is public on the eligibility dashboard.",
      ] },
      right: { heading: "What's next", color: "PURPLE", bullets: [
        "The standard starts deliberately low and will tighten over time.",
        "Under consideration: uptime, reliability, and the breadth of Subgraphs an Indexer supports.",
        "No change arrives without notice. Announced changes carry roughly a 14-day window before they take effect.",
        "An Indexer already qualified keeps claiming through their full period even if criteria tighten during it.",
      ] } },

    { type: "cards", title: "Direct Indexer Payments", chip: "CONTRACTS DEPLOYED · DORMANT", chipColor: "MUSTARD",
      cards: [
        { heading: "What it is", body: "A way for The Graph Foundation and Subgraph Gateways to pay Indexers directly to sync specific Subgraphs under on-chain agreements.", color: "PURPLE" },
        { heading: "Where we are", body: "The DIPs contracts are deployed on-chain but dormant. They do not change indexing rewards today.", color: "MUSTARD" },
        { heading: "Timing", body: "Slated for release later this year. When the contracts are activated, any change to the rewards rate will be communicated then.", color: "SUBBLUE" },
      ],
      note: { label: "Today:", body: "a high-level summary of what is covered in this session. Detail to follow as the release firms up.", color: "PURPLE" } },

    { type: "cards", title: "Liquid Staking Initiative", chip: "PHASED ROLLOUT", chipColor: "TEAL",
      cards: [
        { heading: "What it is", body: "Turns staked GRT into a liquid token, stGRT, that represents the holder's staked position and accrued rewards.", color: "TEAL" },
        { heading: "Built with", body: "The vault was deployed by Avantgarde Finance using Enzyme vault tooling, and is managed by the Foundation.", color: "SUBBLUE" },
        { heading: "Phase 1", body: "A deliberately small soft launch to a limited group of existing holders. Tentative launch next week.", color: "PURPLE" },
        { heading: "Phase 2", body: "Opens to any Delegator who chooses to take part, staking through the liquid staking endpoint. A broader audience is expected by the end of September.", color: "MINT" },
      ],
      note: "Informational only, not financial advice. Described as a utility and accessibility improvement for staked GRT, not as a return." },

    { type: "statCards", title: "EthOnline 2026", chip: "HACKATHON UNDERWAY", chipColor: "MINT",
      subtitle: "The Graph is a sponsor at ETHGlobal EthOnline",
      leftStats: [
        { big: "1,400+", label: "hackers registered", color: "PURPLE" },
        { big: "~140", label: "projects signed up to use The Graph", color: "SUBBLUE" },
      ],
      rightCards: [
        { numbered: true, heading: "Best AI Project: Net-new", body: "Agents, apps, and tooling built with or for The Graph, started fresh at the event.", color: "MAGENTA" },
        { numbered: true, heading: "Best AI Project: Continuity", body: "Extend an open-source repo or ship a feature on an existing product, including The Graph's AI Suite.", color: "PURPLE" },
        { numbered: true, heading: "Composable or Standardized Products", body: "Compose two or more products, or build on a standardized schema, for cross-protocol leverage.", color: "TEAL" },
      ] },

    { type: "closing", title: "Open floor",
      subtitle: "Questions, feedback, and what you are building on The Graph.",
      sections: [{ heading: "Keep the conversation going", color: "PURPLE", lines: [
        "Discord  ·  depth, support, and the weekly call",
        "Governance forum  ·  proposals and protocol discussion",
      ] }] },
  ],
};

module.exports = { deck };
