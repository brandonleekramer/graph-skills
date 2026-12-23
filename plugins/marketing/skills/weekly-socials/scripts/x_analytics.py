#!/usr/bin/env python3
"""
x_analytics.py — companion script for the /weekly-socials skill.

Two modes:

  analyze <csv>            Recompute posting-slot performance from an X analytics
                           export. The export has no timestamps, but post IDs are
                           Twitter snowflakes, so exact post times are recoverable.

  validate <calendar.md>   Check every drafted post in a calendar file against the
                           hard rules: X weighted length, banned emoji, em dashes,
                           first-person plural, price talk, retired products, the
                           per-post CT / Bridge tag, and whether the `N chars` labels
                           match reality.

Usage
-----
  python3 x_analytics.py analyze  "data/x-analytics/Account Analytics Jan to Aug 2026.csv"
  python3 x_analytics.py analyze  <csv> --tz America/New_York --days 60
  python3 x_analytics.py validate content/socials/x-calendar-2026-08-10-to-16.md
  python3 x_analytics.py validate <md> --fix     # rewrite `N chars` labels in place

Stdlib only. No install step.
"""

import argparse
import csv
import datetime as dt
import re
import statistics
import sys
import zoneinfo
from collections import defaultdict

# --------------------------------------------------------------------------
# Snowflake decoding
# --------------------------------------------------------------------------

TWITTER_EPOCH_MS = 1288834974657


def snowflake_to_utc(post_id):
    """Twitter snowflake ID -> UTC datetime. Upper 41 bits are ms since epoch."""
    return dt.datetime.fromtimestamp(
        ((int(post_id) >> 22) + TWITTER_EPOCH_MS) / 1000, dt.timezone.utc
    )


# --------------------------------------------------------------------------
# X weighted length
# --------------------------------------------------------------------------
# X counts most Latin/punctuation as 1 and everything else (CJK, Hangul, emoji)
# as 2, against a 280 budget. Ranges per X's published weighting config.

_WEIGHT_1_RANGES = ((0, 4351), (8192, 8205), (8208, 8223), (8242, 8247))


def weighted_len(text):
    total = 0
    for ch in text:
        o = ord(ch)
        total += 1 if any(lo <= o <= hi for lo, hi in _WEIGHT_1_RANGES) else 2
    return total


# --------------------------------------------------------------------------
# analyze
# --------------------------------------------------------------------------

METRIC_COLS = [
    "Impressions", "Likes", "Engagements", "Bookmarks", "Shares",
    "New follows", "Replies", "Reposts", "Profile visits",
    "Detail Expands", "URL Clicks",
]


def load_rows(path, tzname):
    tz = zoneinfo.ZoneInfo(tzname)
    rows = []
    with open(path, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            pid = (r.get("Post id") or "").strip()
            if not pid.isdigit():
                continue
            try:
                utc = snowflake_to_utc(pid)
            except (ValueError, OverflowError):
                continue
            r["_utc"] = utc
            r["_local"] = utc.astimezone(tz)
            for col in METRIC_COLS:
                try:
                    r[col] = int(r.get(col) or 0)
                except ValueError:
                    r[col] = 0
            rows.append(r)
    rows.sort(key=lambda x: x["_utc"])
    return rows


def rate(rows):
    imp = sum(r["Impressions"] for r in rows)
    return 100 * sum(r["Engagements"] for r in rows) / imp if imp else 0.0


def med(rows, key):
    return int(statistics.median([r[key] for r in rows])) if rows else 0


def cmd_analyze(args):
    rows = load_rows(args.csv, args.tz)
    if not rows:
        sys.exit("No rows with usable post IDs found.")

    latest = rows[-1]["_utc"]
    window = [r for r in rows if r["_utc"] >= latest - dt.timedelta(days=args.days)]
    # Top-level posts only. Thread replies collapse to a few hundred impressions
    # and would drag every slot median down.
    top = [r for r in window if r["Impressions"] >= args.min_impressions]

    print(f"Loaded {len(rows)} posts | {rows[0]['_utc']:%Y-%m-%d} to {latest:%Y-%m-%d}")
    print(f"Window: last {args.days} days ({len(window)} posts, "
          f"{len(top)} at >= {args.min_impressions} impressions)\n")

    print(f"=== SLOTS by hour ({args.tz}), last {args.days} days, top-level posts ===")
    print("hour |  n | med impr | med eng | eng rate | med saves | med likes | med detail-exp")
    buckets = defaultdict(list)
    for r in top:
        buckets[r["_local"].hour].append(r)
    for h in sorted(buckets):
        v = buckets[h]
        print(f"{h:02d}:00|{len(v):3d} | {med(v,'Impressions'):8d} | "
              f"{med(v,'Engagements'):7d} | {rate(v):7.2f}% | "
              f"{med(v,'Bookmarks'):9d} | {med(v,'Likes'):9d} | {med(v,'Detail Expands'):14d}")

    print(f"\n=== DAY OF WEEK, last {args.days} days ===")
    dows = defaultdict(list)
    for r in top:
        dows[(int(r["_local"].strftime("%w")), r["_local"].strftime("%a"))].append(r)
    for (_, name), v in sorted(dows.items()):
        print(f"{name} | n={len(v):3d} | med impr {med(v,'Impressions'):6d} | "
              f"med eng {med(v,'Engagements'):4d} | rate {rate(v):5.2f}%")

    # Diversity-penalty check. x-strategy.md §7: if impressions per post fall as
    # posts per day rise, the account has crossed into "too many".
    print("\n=== VOLUME vs REACH (diversity-penalty check) ===")
    print("Group posting days by posts/day and compare median impressions.")
    per_day = defaultdict(list)
    for r in top:
        per_day[r["_local"].date()].append(r)
    by_volume = defaultdict(list)
    for _, posts in per_day.items():
        by_volume[min(len(posts), 8)].extend(posts)
    print("posts/day | days | med impr | med eng | eng rate")
    for n in sorted(by_volume):
        v = by_volume[n]
        days = sum(1 for _, p in per_day.items() if min(len(p), 8) == n)
        label = f"{n}+" if n == 8 else str(n)
        print(f"{label:>9} | {days:4d} | {med(v,'Impressions'):8d} | "
              f"{med(v,'Engagements'):7d} | {rate(v):7.2f}%")
    print("\nIf median impressions fall as posts/day rises, cadence is too high.")
    print("If they hold flat, reach is not the constraint and engagement rate is.")

    print(f"\n=== TOP {args.top} BY ENGAGEMENT RATE (window, top-level) ===")
    ranked = sorted(top, key=lambda r: -r["Engagements"] / max(r["Impressions"], 1))
    for r in ranked[: args.top]:
        pct = 100 * r["Engagements"] / max(r["Impressions"], 1)
        text = " ".join((r.get("Post text") or "").split())[:100]
        print(f"{pct:5.2f}% | {r['Impressions']:6d} imp | "
              f"{r['_local']:%a %m-%d %H:%M} | {text}")

    print(f"\n=== BOTTOM {args.top} BY ENGAGEMENT RATE (what to stop doing) ===")
    for r in ranked[-args.top:]:
        pct = 100 * r["Engagements"] / max(r["Impressions"], 1)
        text = " ".join((r.get("Post text") or "").split())[:100]
        print(f"{pct:5.2f}% | {r['Impressions']:6d} imp | "
              f"{r['_local']:%a %m-%d %H:%M} | {text}")

    # Saves (bookmarks). For a builder audience a save beats a like; X reads it as
    # high-value engagement (content-types.md §6). Steer the saveable types by it.
    print("\n=== SAVES (bookmarks): the builder-audience signal ===")
    tot = sum(r["Bookmarks"] for r in top)
    print(f"window total {tot} | median per post {med(top,'Bookmarks')} | "
          "saveable types to steer by: CT1, CT2, CT7, CT8, CT15")
    print("top by saves (not by rate) — the posts that did their job:")
    for r in sorted(top, key=lambda r: -r["Bookmarks"])[:8]:
        text = " ".join((r.get("Post text") or "").split())[:90]
        print(f"{r['Bookmarks']:4d} saves | {r['Impressions']:6d} imp | "
              f"{r['_local']:%a %m-%d %H:%M} | {text}")


# --------------------------------------------------------------------------
# validate
# --------------------------------------------------------------------------

BANNED_EMOJI = "📈📉💰🚀🤑🚨👇"

# Price / speculation language. The official account cannot use any of it.
PRICE_RE = re.compile(
    r"\bFDV\b|\bundervalued\b|buy the dip|market cap|fully diluted|price target"
    r"|\bICO\b|\bmoon(ing|shot)?\b|all[- ]time high|\bATH\b|\$GRT|\bHODL\b"
    r"|price action|to the moon|\bbullish\b|\bbearish\b",
    re.I,
)

# Products and framings that are retired or off-limits. Keep in sync with
# references/post-rules.md.
RETIRED_RE = [
    (re.compile(r"\bAmp\b|\bAMP\b"), "Amp is retired from marketing"),
    (re.compile(r"networks[- ]registry|networks registry"), "registry is internal, not a marketing asset"),
    (re.compile(r"Hosted Stores|foundational[- ]store"), "not ready to market"),
    (re.compile(r"Substreams[- ]powered Subgraphs"), "removed repo-wide 2026-07-28"),
]

FIRST_PERSON_RE = re.compile(r"\b(we|our|we're|weve|we've|ours)\b", re.I)
DASH_RE = re.compile(r"[—–]")
HANGUL_RE = re.compile(r"[가-힣]")
LABEL_RE = re.compile(r"`(\d+) chars`")

# Per-post tags on the meta line beneath each post (content-types.md §9).
TAG_CT_RE = re.compile(r"\bCT(\d{1,2})\b")
TAG_B_RE = re.compile(r"\bB([1-6])\b")
# Trend-jack types where the Bridge Test is mandatory (content-types.md §7).
BRIDGE_MANDATORY_CT = {5, 9, 10, 16}


def extract_posts(md_text):
    """Return [(post_text, start_line, meta)] for each contiguous blockquote.

    `meta` is the non-blank line(s) directly beneath the quote (the ``N chars`` /
    tag / source line), joined into one string so the tag checks can read them.
    """
    lines = md_text.split("\n")
    posts, i, n = [], 0, len(lines)
    while i < n:
        if lines[i].startswith(">"):
            start, cur = i + 1, []
            while i < n and lines[i].startswith(">"):
                cur.append(lines[i][1:].strip())
                i += 1
            j = i
            while j < n and lines[j].strip() == "":
                j += 1
            meta = []
            while (j < n and lines[j].strip() != ""
                   and not lines[j].startswith((">", "#"))):
                meta.append(lines[j].strip())
                j += 1
            posts.append(("\n".join(cur).strip(), start, " ".join(meta)))
            i = j
        else:
            i += 1
    return posts


def check_post(text):
    problems = []
    n = weighted_len(text)
    if n > 280:
        problems.append(f"OVER LIMIT: {n}/280 weighted")
    if DASH_RE.search(text):
        problems.append("em/en dash (STYLE.md bans them)")
    for e in BANNED_EMOJI:
        if e in text:
            problems.append(f"banned emoji {e}")
    if FIRST_PERSON_RE.search(text):
        problems.append("first-person plural (The Graph has no 'we')")
    if PRICE_RE.search(text):
        problems.append("price / speculation language")
    for pattern, why in RETIRED_RE:
        if pattern.search(text):
            problems.append(f"retired topic: {why}")
    if HANGUL_RE.search(text):
        problems.append("non-English copy (@graphprotocol posts English only)")
    return n, problems


def cmd_validate(args):
    with open(args.calendar, encoding="utf-8") as fh:
        text = fh.read()

    posts = extract_posts(text)
    if not posts:
        sys.exit("No blockquoted posts found. Posts must be markdown blockquotes.")

    labels = [int(x) for x in LABEL_RE.findall(text)]
    failures = 0

    print(f"{len(posts)} posts found in {args.calendar}\n")
    for i, (body, line, meta) in enumerate(posts):
        n, problems = check_post(body)
        ct = TAG_CT_RE.search(meta)
        if not ct:
            problems.append("missing CT tag (add e.g. `CT2` to the meta line)")
        elif int(ct.group(1)) in BRIDGE_MANDATORY_CT and not TAG_B_RE.search(meta):
            problems.append(
                f"CT{ct.group(1)} is a trend-jack type; a Bridge tag (B1-B6) is required")
        if problems:
            failures += 1
            preview = " / ".join(body.split("\n"))[:70]
            print(f"FAIL [{i}] line {line} ({n} chars): {preview}")
            for p in problems:
                print(f"       - {p}")

    print(f"\n{len(posts) - failures} clean, {failures} flagged.")

    if len(labels) != len(posts):
        print(f"\nNOTE: {len(labels)} `N chars` labels for {len(posts)} posts. "
              "Every post should carry exactly one label directly beneath it.")
    else:
        actual = [weighted_len(b) for b, _, _ in posts]
        wrong = [(i, a, l) for i, (a, l) in enumerate(zip(actual, labels)) if a != l]
        if wrong:
            print(f"\n{len(wrong)} char labels are wrong: "
                  + ", ".join(f"#{i} says {l}, actually {a}" for i, a, l in wrong[:10]))
            if args.fix:
                out, idx = [], 0
                for line in text.split("\n"):
                    if LABEL_RE.search(line) and idx < len(actual):
                        line = LABEL_RE.sub(f"`{actual[idx]} chars`", line, count=1)
                        idx += 1
                    out.append(line)
                with open(args.calendar, "w", encoding="utf-8") as fh:
                    fh.write("\n".join(out))
                print("Labels corrected in place.")
            else:
                print("Re-run with --fix to correct them.")
        else:
            print("\nAll char labels match.")

    sys.exit(1 if failures else 0)


# --------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("analyze", help="recompute posting slots from an X export")
    a.add_argument("csv")
    a.add_argument("--tz", default="America/New_York")
    a.add_argument("--days", type=int, default=60)
    a.add_argument("--min-impressions", type=int, default=3000,
                   help="floor that separates top-level posts from thread replies")
    a.add_argument("--top", type=int, default=15)
    a.set_defaults(func=cmd_analyze)

    v = sub.add_parser("validate", help="check drafted posts against the hard rules")
    v.add_argument("calendar")
    v.add_argument("--fix", action="store_true", help="rewrite wrong `N chars` labels")
    v.set_defaults(func=cmd_validate)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
