#!/usr/bin/env python3
"""The daily X lanes: what news accounts posted, and what the opinion people shared.

    python3 scripts/x_daily.py --list <address> --since 2026-12-26 --out digests/<date>/x.md

1. News accounts: their posts and reposts, replies left out. The list is a CSV with NO header
   row (name, profile link, area), from --list or the NEWS_ACCOUNTS environment variable.
2. Shared posts: a post that two or more of the opinion people reposted or quoted. Only the
   shared post is written, not what they said about it. Their list is the one of
   fetch_opinions.py (OPINION_PEOPLE or opinion-people.csv), or --people-list.

Neither list is ever committed. At most 100 posts are billed per run across both (about $0.50).
The search asks for no expansions, so only the posts it returns are billed; full texts come
from the free reader in fetch_x.py.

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

DAILY_CAP = 100     # posts billed per run, both lanes together
NEWS_SHARE = 60     # of the cap; what the news accounts leave goes to the shared posts
NEWS_SUFFIX = " -is:reply"
SHARED_SUFFIX = " (is:retweet OR is:quote)"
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


def shared_ids(posts: list[dict]) -> dict[str, set[str]]:
    """Post id -> who reposted or quoted it."""
    out: dict[str, set[str]] = {}
    for p in posts:
        target = reference(p, ("retweeted", "quoted"))
        if target:
            out.setdefault(target, set()).add(p.get("author_id", ""))
    return out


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
    ap.add_argument("--people-list", default="", help="address or file of the opinion people")
    ap.add_argument("--since", default="", help="date or ISO time (default: 24 hours ago)")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--max-posts", type=int, default=DAILY_CAP, help="spending cap, at most 100")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    if not args.dry_run and not args.out:
        ap.error("--out is required")
    cap = min(args.max_posts, DAILY_CAP)

    problems, lists = [], {}
    for lane, path, env, source in (("news accounts", None, "NEWS_ACCOUNTS", args.list),
                                    ("opinion people", fo.ROOT / "opinion-people.csv", "OPINION_PEOPLE", args.people_list)):
        try:
            lists[lane] = fo.read_people(fo.load_rows(path, env, source))
        except (ValueError, OSError) as e:
            problems.append(f"The list of {lane} could not be read: {e}")
            lists[lane] = []
        else:
            if not lists[lane]:
                problems.append(f"No list of {lane}.")
    news = fo.queries([p["handle"] for p in lists["news accounts"]], NEWS_SUFFIX)
    shared = fo.queries([p["handle"] for p in lists["opinion people"]], SHARED_SUFFIX)
    print(f"{len(lists['news accounts'])} news accounts, {len(lists['opinion people'])} opinion people, "
          f"{len(news) + len(shared)} search(es), at most {cap} posts (${cap * fo.USD_PER_POST:.2f})")
    if args.dry_run:
        for p in problems:
            print("MISSING: " + p, file=sys.stderr)
        return 3 if problems and (news or shared) else 1 if problems else 0

    since = start_time(args.since)
    mine, errors = fo.search_all(news, since, cap * NEWS_SHARE // DAILY_CAP if shared else cap, FIELDS)
    problems += [f"News accounts: {e}" for e in errors]
    theirs, errors = fo.search_all(shared, since, cap - len(mine), FIELDS)
    problems += [f"Shared posts: {e}" for e in errors]
    billed = len(mine) + len(theirs)

    # a repost is read as the post it repeats
    wanted = list(dict.fromkeys(reference(p, ("retweeted",)) or p["id"] for p in mine))
    targets = {t: who for t, who in shared_ids(theirs).items() if len(who) >= 2}
    with ThreadPoolExecutor(4) as pool:
        got = dict(pool.map(read, dict.fromkeys(wanted + list(targets))))
    unread = [i for i, parts in got.items() if not parts]
    if unread:
        problems.append("Could not be read: " + ", ".join(f"https://x.com/i/status/{i}" for i in unread))

    seen: set[str] = set()
    out_news, out_shared = [], []
    for i in wanted:
        if got[i] and got[i][0]["id"] not in seen:
            seen.add(got[i][0]["id"])
            out_news.append(section(got[i]))
    for i, who in sorted(targets.items(), key=lambda t: -len(t[1])):
        if not got[i] or got[i][0]["id"] in seen:
            continue
        author = str((got[i][0].get("author") or {}).get("id", ""))
        others = len(who - {author})     # quoting yourself does not count
        if others >= 2:
            seen.add(got[i][0]["id"])
            out_shared.append(f"{section(got[i])}\nShared by {others} of them.\n")

    totals = (f"{billed} posts billed (news accounts {len(mine)}, shares {len(theirs)}), "
              f"about ${billed * fo.USD_PER_POST:.2f}; {len(out_news)} news posts, {len(out_shared)} shared by two or more")
    print(totals)
    for p in problems:
        print("MISSING: " + p, file=sys.stderr)
    if not billed and problems:
        return 1
    text = [f"# X since {since}", "", totals, ""] + [f"- MISSING: {p}" for p in problems]
    text += ["", "## News accounts", ""] + out_news + ["## Shared by two or more", ""] + out_shared
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(text) + "\n", encoding="utf-8")
    print(args.out)
    return 3 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
