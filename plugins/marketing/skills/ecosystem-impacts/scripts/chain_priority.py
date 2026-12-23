#!/usr/bin/env python3
"""Rank the chains The Graph supports by how much they matter right now.

Joins the networks registry (which products support each chain) with the newest
DefiLlama chain export in data/defi-llama/ and writes a tiered priority list.

Usage (from the graph-gtm-kit repo root):
    python3 skills/plugins/marketing/skills/ecosystem-impacts/scripts/chain_priority.py \
        --out crons/ecosystem-impacts/chain-priority.md --json crons/ecosystem-impacts/chain-priority.json

Tiers (by DefiLlama DeFi TVL, then bumped by product footprint):
    A  TVL >= $1B, or Subgraphs + Substreams + issuance rewards and TVL >= $250M
    B  TVL >= $50M
    C  everything else (including chains DefiLlama does not list)
"""
import argparse, csv, glob, json, os, sys, urllib.request
from datetime import date

REG_URL = "https://networks-registry.thegraph.com/TheGraphNetworksRegistry.json"
REG_GLOB = "context/networks-registry/registry/*/*.json"
LLAMA_ROOT = "data/defi-llama"

# registry id -> DefiLlama "Name" when the names differ
ALIASES = {
    "mainnet": "Ethereum", "arbitrum-one": "Arbitrum", "bsc": "BSC", "hyper-evm": "Hyperliquid L1",
    "injective-evm": "Injective", "tron-evm": "Tron", "worldchain": "World Chain",
    "zksync-era": "ZKsync Era", "matic": "Polygon", "optimism": "OP Mainnet",
    "solana-mainnet-beta": "Solana", "near-mainnet": "Near", "stellar": "Stellar",
}
SKIP = {"solana-accounts"}  # duplicate view of Solana


def load_registry(local_only=False):
    """Live published registry first (the submodule is often months stale), local submodule as fallback."""
    if not local_only:
        try:
            req = urllib.request.Request(REG_URL, headers={"User-Agent": "graph-gtm-kit/ecosystem-impacts"})
            with urllib.request.urlopen(req, timeout=30) as r:
                d = json.load(r)
            return d["networks"], f"networks registry v{d.get('version')} (live, updated {str(d.get('updatedAt'))[:10]})"
        except Exception as e:  # noqa: BLE001
            print(f"live registry unavailable ({e}); falling back to the local submodule", file=sys.stderr)
    files = sorted(glob.glob(REG_GLOB))
    if not files:
        sys.exit("networks registry not found; run from the graph-gtm-kit repo root "
                 "(and `git submodule update --init context/networks-registry`)")
    return [json.load(open(f)) for f in files], "the local networks-registry submodule (may be stale)"


def newest_llama_csv():
    cands = glob.glob(os.path.join(LLAMA_ROOT, "*", "defillama-chains.csv"))
    cands += glob.glob(os.path.join(LLAMA_ROOT, "*", "Chain Rankings TVL.csv"))
    if not cands:
        return None
    return max(cands, key=os.path.getmtime)


def num(v):
    try:
        return float(str(v).replace(",", "").replace("$", ""))
    except (TypeError, ValueError):
        return None


def load_llama(path):
    rows = {}
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            name = r.get("Name") or r.get("name")
            if not name:
                continue
            rows[name.lower()] = {
                "name": name,
                "tvl": num(r.get("DeFi TVL") or r.get("TVL")),
                "dex_24h": num(r.get("24h DEXs Volume")),
                "fees_24h": num(r.get("24h Chain Fees")),
                "active_24h": num(r.get("24h Active Addresses")),
                "tvl_30d_pct": num(r.get("30d TVL Change")),
            }
    return rows


def money(v):
    if v is None:
        return "n/a"
    for unit, div in (("B", 1e9), ("M", 1e6), ("K", 1e3)):
        if v >= div:
            return f"${v/div:.1f}{unit}"
    return f"${v:.0f}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None)
    ap.add_argument("--json", default=None)
    ap.add_argument("--include-testnets", action="store_true")
    ap.add_argument("--local-registry", action="store_true",
                    help="read the context/networks-registry submodule instead of the live published registry")
    a = ap.parse_args()

    networks, reg_source = load_registry(a.local_registry)
    llama_path = newest_llama_csv()
    llama = load_llama(llama_path) if llama_path else {}

    chains = []
    for d in networks:
        if d["id"] in SKIP:
            continue
        if d.get("networkType") != "mainnet" and not a.include_testnets:
            continue
        svc = sorted(k for k, v in (d.get("services") or {}).items() if v)
        if not svc:
            continue
        key = ALIASES.get(d["id"], d.get("shortName", "")).lower()
        m = llama.get(key) or llama.get((d.get("shortName") or "").lower()) or llama.get((d.get("fullName") or "").lower())
        tvl = m["tvl"] if m else None
        full = {"subgraphs", "substreams"} <= set(svc) and d.get("issuanceRewards")
        if tvl is not None and (tvl >= 1e9 or (full and tvl >= 2.5e8)):
            tier = "A"
        elif tvl is not None and tvl >= 5e7:
            tier = "B"
        else:
            tier = "C"
        chains.append({
            "id": d["id"], "name": d.get("shortName"), "namespace": (d.get("caip2Id") or ":").split(":")[0],
            "graph_node_protocol": (d.get("graphNode") or {}).get("protocol"),
            "services": svc, "issuance_rewards": bool(d.get("issuanceRewards")),
            "relations": d.get("relations", []), "tier": tier,
            "llama_name": m["name"] if m else None, "tvl": tvl,
            "dex_24h": m["dex_24h"] if m else None, "active_24h": m["active_24h"] if m else None,
            "tvl_30d_pct": m["tvl_30d_pct"] if m else None,
        })
    chains.sort(key=lambda c: ("ABC".index(c["tier"]), -(c["tvl"] or 0)))

    meta = {"generated": date.today().isoformat(), "llama_source": llama_path,
            "registry_source": reg_source, "count": len(chains)}
    if a.json:
        json.dump({"meta": meta, "chains": chains}, open(a.json, "w"), indent=2)

    lines = [f"# Chain priority, {meta['generated']}", "",
             f"Generated by `chain_priority.py` from {meta['registry_source']} and `{llama_path}`. "
             "Tier A chains get every upgrade and client release tracked; Tier B gets hard forks and "
             "mandatory releases; Tier C gets hard forks only.", "",
             "| Tier | Chain (registry id) | Products | Rewards | DeFi TVL | 30d TVL | 24h DEX vol | Parent |",
             "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for c in chains:
        parent = ", ".join(f"{r['kind']} {r['network']}" for r in c["relations"]) or ""
        pct = f"{c['tvl_30d_pct']:+.0f}%" if c["tvl_30d_pct"] is not None else "n/a"
        lines.append(f"| {c['tier']} | {c['name']} (`{c['id']}`) | {', '.join(c['services'])} | "
                     f"{'yes' if c['issuance_rewards'] else 'no'} | {money(c['tvl'])} | {pct} | "
                     f"{money(c['dex_24h'])} | {parent} |")
    unmatched = [c["id"] for c in chains if not c["llama_name"]]
    if unmatched:
        lines += ["", "No DefiLlama match (add to ALIASES if the chain is listed there): " + ", ".join(unmatched)]
    out = "\n".join(lines) + "\n"
    if a.out:
        open(a.out, "w").write(out)
    else:
        print(out)
    print(f"{len(chains)} chains: " + ", ".join(f"{t}={sum(c['tier']==t for c in chains)}" for t in "ABC"), file=sys.stderr)


if __name__ == "__main__":
    main()
