#!/usr/bin/env python3
"""Pull chain-client and networks-registry releases since the last run.

Reads references/watchlist.yml and crons/ecosystem-impacts/chain-priority.json
(run chain_priority.py first), calls the GitHub releases API, and flags release
notes that mention hard forks, mandatory upgrades, activation times, or breaking
changes. Writes a JSON file for the skill to read and a short markdown table.

Usage (from the graph-gtm-kit repo root):
    python3 skills/plugins/marketing/skills/ecosystem-impacts/scripts/scan_releases.py \
        --out-dir crons/ecosystem-impacts [--since 2026-11-19]
    ...write the digest, then:
    python3 .../scan_releases.py --out-dir crons/ecosystem-impacts --mark-run

Auth: uses $GITHUB_TOKEN, or `gh auth token` if gh is installed. Without a token
GitHub allows 60 requests an hour, enough for one run of this list.
"""
import argparse, json, os, re, subprocess, sys, time, urllib.error, urllib.request
from datetime import date, datetime, timedelta, timezone

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
WATCHLIST = os.path.join(HERE, "..", "references", "watchlist.yml")

FLAGS = {
    "hard-fork": r"hard[\s-]?fork|network upgrade|activation (?:time|block|epoch|slot)|fork (?:time|block|epoch)|activat(?:es|ion) at|scheduled for mainnet",
    "mandatory": r"mandatory|required upgrade|must upgrade|all node operators|upgrade (?:is )?required|before the (?:fork|upgrade)",
    "breaking": r"breaking change|\bbreaking\b|incompatib|deprecat|removed? (?:the )?(?:flag|api|rpc|endpoint)|migration (?:is )?required",
    "storage": r"database (?:schema|migration)|resync|re-sync|snapshot|disk|storage (?:format|layout)|pruning|history expiry|freezer",
    "rpc": r"\brpc\b|debug_trace|trace_|eth_getLogs|json-rpc|archive",
    "security": r"security|vulnerab|\bcve-|critical fix|exploit",
    "block-time": r"block time|slot time|blocktime|sub-second|milliseconds? blocks|\bms blocks|gas limit",
}
DATE_RX = re.compile(r"\b(20\d\d-\d\d-\d\d(?:[ T]\d\d:\d\d(?::\d\d)?(?: ?UTC|Z)?)?)\b|\b(1[7-9]\d{8})\b")


def token():
    if os.environ.get("GITHUB_TOKEN"):
        return os.environ["GITHUB_TOKEN"]
    try:
        return subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, timeout=10).stdout.strip() or None
    except Exception:  # noqa: BLE001
        return None


def gh(path, tok):
    req = urllib.request.Request("https://api.github.com" + path, headers={
        "Accept": "application/vnd.github+json", "User-Agent": "graph-gtm-kit/ecosystem-impacts",
        **({"Authorization": f"Bearer {tok}"} if tok else {})})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:  # follows 301 for renamed repos
            return json.load(r), None
    except urllib.error.HTTPError as e:
        return None, f"HTTP {e.code}"
    except Exception as e:  # noqa: BLE001
        return None, str(e)[:80]


def flags_for(text):
    t = (text or "").lower()
    return [k for k, rx in FLAGS.items() if re.search(rx, t)]


def excerpt(body, n=600):
    body = re.sub(r"<!--.*?-->", "", body or "", flags=re.S)
    body = re.sub(r"\n{3,}", "\n\n", body).strip()
    return body[:n] + ("..." if len(body) > n else "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", default="crons/ecosystem-impacts")
    ap.add_argument("--since", help="YYYY-MM-DD; default = last run in state.json, else 7 days ago")
    ap.add_argument("--per-repo", type=int, default=30)
    ap.add_argument("--mark-run", action="store_true",
                    help="record today as the last completed run (call after the digest is written) and exit")
    a = ap.parse_args()

    os.makedirs(a.out_dir, exist_ok=True)
    state_p = os.path.join(a.out_dir, "state.json")
    state = json.load(open(state_p)) if os.path.exists(state_p) else {}
    if a.mark_run:
        state["last_run"] = date.today().isoformat()
        state.setdefault("runs", []).append(state["last_run"])
        state["runs"] = sorted(set(state["runs"]))[-60:]
        json.dump(state, open(state_p, "w"), indent=2)
        print(f"last_run = {state['last_run']}")
        return
    since = a.since or state.get("last_run") or (date.today() - timedelta(days=7)).isoformat()
    since_dt = datetime.fromisoformat(since).replace(tzinfo=timezone.utc)

    wl = yaml.safe_load(open(WATCHLIST))
    prio_p = os.path.join(a.out_dir, "chain-priority.json")
    tiers = {}
    if os.path.exists(prio_p):
        tiers = {c["id"]: c["tier"] for c in json.load(open(prio_p))["chains"]}
    else:
        print("chain-priority.json missing; run chain_priority.py first (scanning every repo)", file=sys.stderr)

    tok = token()
    results, errors, skipped = [], [], []
    repos = list(wl.get("clients", []))
    reg = wl.get("registry", {}).get("repo")
    if reg:
        repos.append({"repo": reg, "chains": ["*"], "role": "registry"})

    for c in repos:
        chains = c.get("chains", [])
        live = [ch for ch in chains if ch == "*" or ch in tiers] if tiers else chains
        if not live:
            skipped.append(c["repo"])
            continue
        best = min((tiers.get(ch, "C") for ch in live if ch != "*"), default="A")
        data, err = gh(f"/repos/{c['repo']}/releases?per_page={a.per_repo}", tok)
        if err:
            errors.append({"repo": c["repo"], "error": err})
            continue
        inc = re.compile(c["include"]) if c.get("include") else None
        exc = re.compile(c["exclude"]) if c.get("exclude") else None
        for r in data:
            if r.get("draft"):
                continue
            pub = r.get("published_at") or r.get("created_at")
            if not pub or datetime.fromisoformat(pub.replace("Z", "+00:00")) < since_dt:
                continue
            tag = r.get("tag_name", "")
            if (inc and not inc.search(tag)) or (exc and exc.search(tag)):
                continue
            body = r.get("body") or ""
            text = f"{r.get('name') or ''}\n{body}"
            results.append({
                "repo": c["repo"], "role": c.get("role"), "chains": live, "tier": best,
                "tag": tag, "name": r.get("name"), "published": pub[:10],
                "prerelease": bool(r.get("prerelease")), "url": r.get("html_url"),
                "flags": flags_for(text),
                "dates_mentioned": sorted({m.group(0) for m in DATE_RX.finditer(body)})[:8],
                "excerpt": excerpt(body),
            })
        time.sleep(0.2)

    def rank(x):
        hot = any(f in x["flags"] for f in ("hard-fork", "mandatory"))
        return ("ABC".index(x["tier"]) if x["tier"] in "ABC" else 3, not hot, x["prerelease"], x["published"])
    results.sort(key=rank)

    today = date.today().isoformat()
    out = {"generated": today, "since": since, "authenticated": bool(tok),
           "releases": results, "errors": errors, "skipped_no_live_chain": skipped}
    json.dump(out, open(os.path.join(a.out_dir, f"releases-{today}.json"), "w"), indent=2)

    lines = [f"# Client and registry releases, {since} to {today}", "",
             "| Tier | Repo | Tag | Date | Pre | Flags | Chains |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for x in results:
        lines.append(f"| {x['tier']} | {x['repo']} | [{x['tag']}]({x['url']}) | {x['published']} | "
                     f"{'yes' if x['prerelease'] else ''} | {', '.join(x['flags'])} | {', '.join(x['chains'])} |")
    if errors:
        lines += ["", "Errors: " + "; ".join(f"{e['repo']} ({e['error']})" for e in errors)]
    if skipped:
        lines += ["", "Skipped (no chain with a live product in the registry): " + ", ".join(skipped)]
    print("\n".join(lines))

    state.update({"last_scan": today})
    json.dump(state, open(state_p, "w"), indent=2)
    print(f"\n{len(results)} releases, {len(errors)} errors, token={'yes' if tok else 'no'}", file=sys.stderr)


if __name__ == "__main__":
    main()
