#!/usr/bin/env python3
"""List what the official sites on the news sources list published since a date.

    python3 scripts/site_posts.py --list <address> --since 2026-12-26 [--out digests/<date>/sites.json]
        [--previous <the last episode.json>]

The list is the same table x_daily.py reads (name, link, area, and an optional fourth column
of page names to skip), from --list or the NEWS_ACCOUNTS environment variable. Rows that link
to X are left to x_daily.py. A link to an RSS or Atom feed is read as a feed; any other link
is read as a news page, whose posts are the links one level below it.

Sites give dates, not times, so --previous leaves out the links listed by the last run
(its `site_seen`). The output's `seen` is every link found, to be kept as the next `site_seen`.

It only lists: date, site, title, link. Open each link in full before it becomes an item.
A refused or unreadable site is reported, not retried by other means.

Exit code: 0 complete, 3 partly (the output says what is missing), 1 nothing could be read.
Standard library only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime
from email.utils import parsedate_to_datetime
from pathlib import Path
from urllib.parse import urljoin, urlparse

import fetch_opinions as fo
from newsletters import get, try_read

BATCH = 8


def feed_date(text: str) -> str:
    try:
        return parsedate_to_datetime(text).date().isoformat()       # RSS
    except (ValueError, TypeError):
        try:
            return datetime.fromisoformat(text.strip().replace("Z", "+00:00")).date().isoformat()   # Atom
        except ValueError:
            return ""


def from_feed(text: str, since: str) -> tuple[list[dict], list[str]]:
    root = ET.fromstring(text)
    atom = "{http://www.w3.org/2005/Atom}"
    out, undated = [], 0
    entries = root.findall(".//item") or root.findall(f".//{atom}entry")
    if not entries:
        raise ValueError("the feed lists no posts")
    for e in entries:
        link = e.findtext("link") or next((l.get("href") for l in e.findall(f"{atom}link")
                                           if l.get("rel", "alternate") == "alternate"), "")
        day = feed_date(e.findtext("pubDate") or e.findtext(f"{atom}published") or e.findtext(f"{atom}updated") or "")
        undated += not day
        if day >= since and link:
            title = e.findtext("title") or e.findtext(f"{atom}title") or ""
            out.append({"date": day, "title": title.strip(), "url": link.strip()})
    return out, [f"{undated} feed entries have no date"] if undated else []


def post_links(page: str, base: str, paths: list[str], skip: list[str]) -> list[str]:
    """Links to posts, in the order the page shows them."""
    host, out = urlparse(base).netloc, {}
    for href in re.findall(r'href="([^"#?]+)', page):
        url = urljoin(base, href)
        part = urlparse(url)
        m = re.fullmatch(r"(/.+)/([^/.]+)/?", part.path)
        if part.netloc == host and m and m.group(1) in paths and m.group(2) not in skip + ["category", "team", "tag", "page"]:
            out[url] = None
    return list(out)


def sites_of(rows: list[dict]) -> list[dict]:
    """The rows that are not X accounts. The third column is the area, the fourth what to skip."""
    out = []
    for row in rows:
        values = list(row.values())
        link = values[1] if len(values) > 1 else ""
        if link.startswith("https://") and urlparse(link).netloc.removeprefix("www.") not in ("x.com", "twitter.com"):
            skip = values[3].split() if len(values) > 3 else []
            out.append({"name": values[0] or link, "url": link, "skip": [w.strip(",") for w in skip]})
    return out


def from_site(cfg: dict, since: str) -> tuple[list[dict], list[str]]:
    text = get(cfg["url"], 60).lstrip("\ufeff \r\n")
    if re.match(r"<(\?xml|rss|feed)\b", text):
        return from_feed(text, since)
    path = urlparse(cfg["url"]).path.rstrip("/")
    return from_pages({**cfg, "pages": [cfg["url"]], "paths": [path]}, since)


def from_pages(cfg: dict, since: str) -> tuple[list[dict], list[str]]:
    out, notes, done = [], [], set()
    for page in cfg["pages"]:
        try:
            links = [u for u in post_links(get(page), page, cfg["paths"], cfg.get("skip") or []) if u not in done]
        except Exception as e:
            notes.append(f"{page} not read ({type(e).__name__}: {e})")
            continue
        if not links and not done:
            notes.append(f"{page} shows no post links; its layout may have changed")
        # Pages list newest first, apart from a few featured posts: stop at a batch with nothing new.
        for n in range(0, len(links), BATCH):
            batch = links[n:n + BATCH]
            done.update(batch)
            with ThreadPoolExecutor(BATCH) as pool:
                read = list(pool.map(try_read, batch))
            new = 0
            for url, got in zip(batch, read):
                if got.get("error"):
                    notes.append(f"{url} not read ({got['error']})")
                elif got["date"] >= since:
                    new += 1
                    title = re.split(r"\s+(?:\\|\||-)\s+(?:Claude by Anthropic|Anthropic|Thinking Machines Lab|Cognition|Devin|Mistral)\b", got["title"])[0]
                    out.append({"date": got["date"], "title": title, "url": url})
            if not new:
                break
    return out, notes


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--since", required=True, type=date.fromisoformat)
    ap.add_argument("--list", default="", help="address or file of the news sources")
    ap.add_argument("--only", help="one site, by its name on the list")
    ap.add_argument("--out", type=Path)
    ap.add_argument("--previous", type=Path, help="the last episode.json, to skip what it already listed")
    args = ap.parse_args()
    since = args.since.isoformat()
    try:
        sites = [c for c in sites_of(fo.load_rows(None, "NEWS_ACCOUNTS", args.list)) if args.only in (None, c["name"])]
    except (ValueError, OSError) as e:
        sites = []
        problems.append(f"The list of news sources could not be read: {e}")
    if not sites:
        problems.append("No sites on the list.")
    posts, problems, answered, seen = [], [], 0, []
    before = set(json.loads(args.previous.read_text(encoding="utf-8")).get("site_seen") or []) if args.previous else set()
    for cfg in sites:
        try:
            found, notes = from_site(cfg, since)
        except Exception as e:      # one site must not hide the others
            problems.append(f"{cfg['name']}: not read ({type(e).__name__}: {e})")
            continue
        answered += 1
        problems += [f"{cfg['name']}: {n}" for n in notes]
        seen += [p["url"] for p in found]
        found = [p for p in found if p["url"] not in before]
        print(f"# {cfg['name']}: {len(found)} since {since}")
        for p in sorted(found, key=lambda p: p["date"], reverse=True):
            print(f"{p['date']} {p['title']} | {p['url']}")
            posts.append({"site": cfg["name"], **p})
    for p in problems:
        print("MISSING: " + p, file=sys.stderr)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps({"since": since, "posts": posts, "seen": seen, "missing": problems}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return 1 if not answered else 3 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
