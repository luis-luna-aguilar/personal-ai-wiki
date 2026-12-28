#!/usr/bin/env python3
"""What the news accounts on the news sources list posted on X.

    python3 scripts/x_daily.py --list <address> --since <time of the last run> --out digests/<date>/x.md

The list is a CSV with NO header row (name, link, area), from --list or the NEWS_ACCOUNTS
environment variable. Only its X rows are read here (posts and reposts, replies left out);
site_posts.py reads the others. The list is never committed.

At most 30 posts are billed per run (about $0.15). The search asks for no expansions, so only
the posts it returns are billed; full texts come from the free reader in fetch_x.py.

Exit code: 0 complete, 1 nothing collected, 3 partly collected (the output says what is missing).
Standard library only.
"""
from __future__ import annotations

import argparse
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

import fetch_opinions as fo
import fetch_x

DAILY_CAP = 30      # posts billed per run
NEWS_SUFFIX = " -is:reply"
FIELDS = "created_at,conversation_id,author_id,referenced_tweets"


def start_time(since: str) -> str:
    """A date or ISO time, kept inside the 7 days X can search. Default: the past 24 hours."""
    now = datetime.now(timezone.utc)
    when = datetime.fromisoformat(since.replace("Z", "+00:00")) if since else now - timedelta(hours=24)
    if not when.tzinfo:
        when = when.replace(tzinfo=timezone.utc)
    when = max(when, now - timedelta(days=7) + timedelta(minutes=5))
    return when.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def reference(post: dict, kinds: tuple[str, ...]) -> str:
    return next((r["id"] for r in post.get("referenced_tweets") or [] if r.get("type") in kinds), "")


def read(post_id: str) -> tuple[str, list[dict]]:
    try:
        return post_id, fetch_x.fetch(post_id)
    except Exception:       # reported by the caller
        return post_id, []


def section(parts: list[dict]) -> str:
    handle = (parts[0].get("author") or {}).get("screen_name", "")
    url = f"https://x.com/{handle}/status/{parts[0]['id']}"
    head, body = fetch_x.render(url, parts)[1].split("\n---\n", 1)
    day = re.search(r"^published: (.+)$", head, re.M).group(1)
    body = re.sub(r"^#{1,6} ", "#### ", body.strip(), flags=re.M)
    return f"### {day} @{handle} {url}\n\n{body}\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", default="", help="address or file of the news accounts")
    ap.add_argument("--since", default="", help="date or ISO time (default: 24 hours ago)")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--max-posts", type=int, default=DAILY_CAP, help="spending cap, at most 30")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    if not args.dry_run and not args.out:
        ap.error("--out is required")
    cap = min(args.max_posts, DAILY_CAP)

    problems = []
    try:
        rows = fo.load_rows(None, "NEWS_ACCOUNTS", args.list)
        accounts = fo.read_people([r for r in rows if re.search(r"(?:x|twitter)\.com/", r.get("x profile", ""))])
    except (ValueError, OSError) as e:
        problems.append(f"The list of news sources could not be read: {e}")
        accounts = []
    else:
        if not accounts:
            problems.append("No X accounts on the list.")
    searches = fo.queries([p["handle"] for p in accounts], NEWS_SUFFIX)
    print(f"{len(accounts)} news accounts, {len(searches)} search(es), at most {cap} posts (${cap * fo.USD_PER_POST:.2f})")
    if args.dry_run or not searches:
        for p in problems:
            print("MISSING: " + p, file=sys.stderr)
        return 1 if problems else 0

    since = start_time(args.since)
    mine, errors = fo.search_all(searches, since, cap, FIELDS)
    problems += [f"News accounts: {e}" for e in errors]
    billed = len(mine)

    # a repost is read as the post it repeats
    wanted = list(dict.fromkeys(reference(p, ("retweeted",)) or p["id"] for p in mine))
    with ThreadPoolExecutor(4) as pool:
        got = dict(pool.map(read, wanted))
    unread = [i for i, parts in got.items() if not parts]
    if unread:
        problems.append("Could not be read: " + ", ".join(f"https://x.com/i/status/{i}" for i in unread))

    seen: set[str] = set()
    out_news = []
    for i in wanted:
        if got[i] and got[i][0]["id"] not in seen:
            seen.add(got[i][0]["id"])
            out_news.append(section(got[i]))

    totals = f"{billed} posts billed, about ${billed * fo.USD_PER_POST:.2f}; {len(out_news)} news posts"
    print(totals)
    for p in problems:
        print("MISSING: " + p, file=sys.stderr)
    if not billed and problems:
        return 1
    text = [f"# X since {since}", "", totals, ""] + [f"- MISSING: {p}" for p in problems]
    text += ["", "## News accounts", ""] + out_news
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(text) + "\n", encoding="utf-8")
    print(args.out)
    return 3 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
