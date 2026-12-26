#!/usr/bin/env python3
"""Collect the last 7 days of posts by the people whose opinions you follow.

The list is yours and is never committed. It is a table with the columns Name, X Profile and
Area, and comes from the first of these that exists:
  1. the OPINION_PEOPLE environment variable: the address of an online table that opens without
     a login, such as a Google Sheets tab shared by link, or any CSV file
  2. opinion-people.csv in the repo folder (gitignored; copy opinion-people.example.csv)

For the weekly vibe check. The official X API finds the posts (it bills per post
returned); the free reader in fetch_x.py then supplies the full text, threads,
quoted posts and articles. Reposts and replies to other people are left out.

In the cloud the X key is a network secret that the proxy adds to requests to
api.x.com, so no key appears here. On a computer, set X_BEARER_TOKEN instead.

Usage:
    python3 scripts/fetch_opinions.py --out digests/vibe-2026-12-27/people.md
    python3 scripts/fetch_opinions.py --dry-run       # people and highest cost only

Exit code: 0 complete, 1 nothing collected, 3 partly collected (the file says what is missing).
Standard library only.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from pathlib import Path

import fetch_x

ROOT = Path(__file__).resolve().parent.parent
SEARCH = "https://api.x.com/2/tweets/search/recent"
USD_PER_POST = 0.005    # list price read 2026-12-25
MAX_QUERY = 512         # X's limit for one search
SUFFIX = " -is:retweet -is:reply"


def csv_address(url: str) -> str:
    """Turn the address of a Google Sheets tab into the address of its CSV."""
    m = re.match(r"https://docs\.google\.com/spreadsheets/d/([\w-]{20,})", url)
    if not m:
        return url
    gid = re.search(r"[?#&]gid=(\d+)", url)
    return f"https://docs.google.com/spreadsheets/d/{m.group(1)}/export?format=csv&gid={gid.group(1) if gid else 0}"


def load_rows(path: Path) -> list[dict]:
    """Columns: Name, X Profile, Area. The profile may be a link or a handle."""
    url = os.environ.get("OPINION_PEOPLE", "").strip()
    if url:
        if not url.startswith("https://"):
            raise ValueError("OPINION_PEOPLE must be the https address of an online table")
        req = urllib.request.Request(csv_address(url), headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as r:
            text = r.read().decode("utf-8-sig", "replace")
    elif path.exists():
        text = path.read_text(encoding="utf-8-sig")
    else:
        return []
    rows = [{(k or "").strip().lower(): (v or "").strip() for k, v in row.items() if isinstance(v, str)}
            for row in csv.DictReader(io.StringIO(text))]
    if rows and "x profile" not in rows[0]:
        raise ValueError("the list has no 'X Profile' column. If it is online, check that it opens without a login")
    return rows


def read_people(rows: list[dict]) -> list[dict]:
    people, seen = [], set()
    for row in rows:
        profile = row.get("x profile", "")
        m = re.fullmatch(r"(?:https?://)?(?:www\.|mobile\.)?(?:x|twitter)\.com/@?(\w{1,15})/?(?:\?.*)?|@?(\w{1,15})", profile)
        if not m:
            if any(row.values()):
                print(f"Skipped, no usable X profile: {row.get('name') or profile}", file=sys.stderr)
            continue
        handle = m.group(1) or m.group(2)
        if handle.lower() not in seen:
            seen.add(handle.lower())
            people.append({"name": row.get("name") or handle, "handle": handle, "area": row.get("area", "")})
    return people


def queries(handles: list[str]) -> list[str]:
    out, cur = [], []
    for h in handles:
        if cur and len("(" + " OR ".join(cur + [f"from:{h}"]) + ")" + SUFFIX) > MAX_QUERY:
            out.append(cur)
            cur = []
        cur = cur + [f"from:{h}"]
    return ["(" + " OR ".join(c) + ")" + SUFFIX for c in out + ([cur] if cur else [])]


def search_page(params: dict) -> dict:
    headers = {"User-Agent": "wiki-vibe-check"}
    if os.environ.get("X_BEARER_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["X_BEARER_TOKEN"]
    req = urllib.request.Request(SEARCH + "?" + urllib.parse.urlencode(params), headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def find_posts(query: str, since: str, limit: int) -> tuple[list[dict], bool]:
    """Newest first. The second value is True when the limit left posts behind."""
    posts, token = [], None
    while limit - len(posts) >= 10:     # 10 is the smallest page X accepts
        params = {"query": query, "start_time": since, "max_results": min(100, limit - len(posts)),
                  "tweet.fields": "created_at,conversation_id"}
        if token:
            params["next_token"] = token
        page = search_page(params)
        posts += page.get("data") or []
        token = (page.get("meta") or {}).get("next_token")
        if not token:
            return posts, False
    return posts, True


def read_thread(post: dict) -> tuple[dict, list[dict]]:
    try:
        return post, fetch_x.fetch(post["id"])
    except Exception:   # reported by the caller, with the short text X returned
        return post, []


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--people", type=Path, default=ROOT / "opinion-people.csv")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--max-posts", type=int, default=300, help="spending cap, in posts (default 300, $1.50)")
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    if not args.dry_run and not args.out:
        ap.error("--out is required")
    try:
        rows = load_rows(args.people)
    except (ValueError, OSError) as e:
        print(f"The list of people could not be read: {e}", file=sys.stderr)
        return 1
    if not rows:
        print("No list of people. Copy opinion-people.example.csv to opinion-people.csv, "
              "or set OPINION_PEOPLE to the address of an online table.", file=sys.stderr)
        return 1
    people = read_people(rows)
    if not people:
        print("No people with an X profile in the list.", file=sys.stderr)
        return 1
    searches = queries([p["handle"] for p in people])
    print(f"{len(people)} people, {len(searches)} search(es), at most ${args.max_posts * USD_PER_POST:.2f}")
    if args.dry_run:
        return 0

    # A few minutes inside X's 7-day limit, so a slow start is not refused.
    since = (datetime.now(timezone.utc) - timedelta(days=7) + timedelta(minutes=5)).strftime("%Y-%m-%dT%H:%M:%SZ")
    found, problems = [], []
    for q in searches:
        try:
            posts, cut = find_posts(q, since, args.max_posts // len(searches))
        except urllib.error.HTTPError as e:
            problems.append(f"X refused a search ({e.code}): {e.read()[:200].decode('utf-8', 'replace')}")
            continue
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
            problems.append(f"A search failed: {e}")
            continue
        found += posts
        if cut:
            problems.append("The post limit was reached, so the oldest posts of the week are missing.")

    by_handle: dict[str, list[str]] = {p["handle"].lower(): [] for p in people}
    unread, seen = [], set()
    with ThreadPoolExecutor(4) as pool:
        for post, parts in pool.map(read_thread, found):
            if not parts:
                unread.append(post)
                continue
            if parts[0]["id"] in seen:      # another part of a thread already read
                continue
            seen.add(parts[0]["id"])
            handle = (parts[0].get("author") or {}).get("screen_name", "").lower()
            url = f"https://x.com/{handle}/status/{parts[0]['id']}"
            body = fetch_x.render(url, parts)[1].split("\n---\n", 1)[1].strip()
            body = re.sub(r"^#{1,6} ", "#### ", body, flags=re.M)   # keep ## for people, ### for posts
            by_handle.setdefault(handle, []).append(f"### {post.get('created_at', '')[:10]} {url}\n\n{body}\n")
    if unread:
        problems.append(f"{len(unread)} post(s) could be read only as X's short text; see the end.")

    out = [f"# Posts since {since[:10]}", ""] + [f"- MISSING: {p}" for p in problems] + [""]
    for p in people:
        posts = by_handle[p["handle"].lower()]
        out += [f"## {p['name']} (@{p['handle']}), {p['area'] or 'no area given'}: {len(posts)} post(s)", ""] + posts
    if unread:
        out += ["## Short text only", ""] + [f"- {p.get('created_at', '')[:10]} {p.get('text', '')}" for p in unread]
    print(f"{len(found)} posts billed, about ${len(found) * USD_PER_POST:.2f}; {len(seen)} posts or threads read")
    for p in problems:
        print("MISSING: " + p, file=sys.stderr)
    if not found and problems:
        return 1
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(args.out)
    return 3 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
