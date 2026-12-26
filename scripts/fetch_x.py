#!/usr/bin/env python3
"""Save an X/Twitter post, with its whole same-author thread, as one Markdown file.

Uses the public FxTwitter reader API (no login, no key). Starting from any part
of a thread returns the whole thread. The file ends with every outside link found
in any part, because the article is often linked only in the last reply.

Usage:
    python3 scripts/fetch_x.py URL [URL ...]                 # saves to raw/tweets/
    python3 scripts/fetch_x.py URL --out-dir digests/2026-12-25

Prints one line per URL: the saved path, then each outside link, indented.
Exit code 3 if any post could not be read (nothing is saved for that post).
Standard library only, so it runs in a bare cloud session.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import date, datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://api.fxtwitter.com/2/thread/"
STATUS_RE = re.compile(r"(?:x|twitter)\.com/[^/\s]+/(?:status|article)/(\d+)", re.I)
X_HOST_RE = re.compile(r"^https?://(?:www\.|mobile\.)?(?:x|twitter|t)\.com?(?:/|$)", re.I)


def fetch(post_id: str) -> list[dict]:
    req = urllib.request.Request(API + post_id, headers={"User-Agent": "Mozilla/5.0"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                data = json.load(r)
            return data.get("thread") or ([data["status"]] if data.get("status") else [])
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
            if attempt == 2:
                raise
            time.sleep(2 * (attempt + 1))
    return []


def links_in(part: dict) -> list[str]:
    facets = (part.get("raw_text") or {}).get("facets") or []
    found = [f.get("replacement") or f.get("original") for f in facets if f.get("type") == "url"]
    return [u for u in found if u and not X_HOST_RE.match(u)]


def article_text(part: dict) -> str:
    art = part.get("article") or {}
    blocks = (art.get("content") or {}).get("blocks") or []
    body = "\n\n".join(b["text"] for b in blocks if b.get("text", "").strip())
    return f"## {art.get('title', 'Article')}\n\n{body}" if body else ""


def render(url: str, parts: list[dict]) -> tuple[str, str, list[str]]:
    first = parts[0]
    handle = (first.get("author") or {}).get("screen_name", "unknown")
    name = (first.get("author") or {}).get("name", handle)
    stamp = first.get("created_timestamp")
    if stamp:
        day = datetime.fromtimestamp(stamp, timezone.utc).date()
    else:
        day = datetime.strptime(first["created_at"], "%a %b %d %H:%M:%S %z %Y").date()
    links = list(dict.fromkeys(u for p in parts for u in links_in(p)))
    title = json.dumps(f"{name} (@{handle}) on X", ensure_ascii=False)
    out = ["---", f"title: {title}", "type: source", "source_type: tweet", f"url: {url}",
           f"author: '@{handle}'", f"published: {day}", f"fetched: {date.today()}",
           f"thread_parts: {len(parts)}", "---", ""]
    for n, p in enumerate(parts, 1):
        if len(parts) > 1:
            out += [f"### {n}/{len(parts)}", ""]
        out += [p.get("text", "").strip(), ""]
        videos = (p.get("media") or {}).get("videos") or []
        if videos:
            out += [f"[video, {round(sum(v.get('duration', 0) for v in videos))}s, not transcribed]", ""]
        quote = p.get("quote")
        if quote:
            who = (quote.get("author") or {}).get("screen_name", "")
            out += [f"> Quoting @{who}: " + quote.get("text", "").replace("\n", "\n> "), ""]
            if not article_text(quote) and "/article/" in quote.get("text", "") and quote.get("id"):
                try:  # the quote carries only a link to the article, so read that post itself
                    quote = next((q for q in fetch(quote["id"]) if article_text(q)), quote)
                except Exception:
                    out += ["(the quoted article could not be read)", ""]
            if article_text(quote):
                out += [f"(from the quoted post by @{who})", "", article_text(quote), ""]
        if article_text(p):
            out += [article_text(p), ""]
    if links:
        out += ["## Links in the thread", ""] + [f"- {u}" for u in links] + [""]
    return f"{day}-{handle.lower()}-{first['id']}.md", "\n".join(out), links


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("urls", nargs="+")
    ap.add_argument("--out-dir", type=Path, default=ROOT / "raw" / "tweets")
    args = ap.parse_args()
    failed = False
    for url in args.urls:
        m = STATUS_RE.search(url)
        try:
            parts = fetch(m.group(1)) if m else []
        except Exception as e:  # network or API failure: report it, keep going
            print(f"FAILED {url}: {e}", file=sys.stderr)
            failed = True
            continue
        if not parts:
            print(f"FAILED {url}: no readable post", file=sys.stderr)
            failed = True
            continue
        name, text, links = render(url, parts)
        args.out_dir.mkdir(parents=True, exist_ok=True)
        path = args.out_dir / name
        if path.exists():
            print(f"{path} (already saved, left unchanged)")
        else:
            path.write_text(text, encoding="utf-8")
            print(path)
        for u in links:
            print(f"    {u}")
    return 3 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
