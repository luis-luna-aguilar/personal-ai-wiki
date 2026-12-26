#!/usr/bin/env python3
"""Check that a digest accounts for every email and every link before it becomes audio.

The run writes sources.json next to the digest script:

{"found": 2,                                  how many emails the inbox search returned
 "emails": [
  {"id": "18c...", "subject": "...",
   "links": [{"url": "https://x.com/a/status/1", "result": "read", "file": "2026-12-17-a-1.md"},
             {"url": "https://example.com/post", "result": "failed", "tried": ["plain request", "browser"],
              "note": "403 both times"}]},
  {"id": "18d...", "subject": "...", "links": [], "body_file": "email-18d.md"},
  {"id": "18e...", "subject": "...", "links": [], "skipped": "event invitation"}]}

result is read, partial (say what is missing in note; it stays out of the episode), failed (two different attempts and a note)
or ignored (say why in note: unsubscribe page, sign-in page, home page...).

Usage: python3 scripts/check_sources.py digests/2026-12-27      Exit code 1 lists what is wrong.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path


def saved(folder: Path, name: object) -> bool:
    return isinstance(name, str) and bool(name) and (folder / name).is_file() and (folder / name).stat().st_size > 0


def plain(url: str) -> str:
    return re.sub(r"^https?://(www\.)?", "", url.strip()).split("#")[0].rstrip("/").lower()


def check(folder: Path) -> list[str]:
    path = folder / "sources.json"
    if not path.is_file():
        return [f"{path} is missing"]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        emails, found = data["emails"], data["found"]
    except (json.JSONDecodeError, KeyError, TypeError) as e:
        return [f"{path} is not in the expected form: {e!r}"]
    wrong = []
    if len({e.get("id") for e in emails}) != len(emails):
        wrong.append("an email id is missing or appears twice")
    if found != len(emails):
        wrong.append(f"the inbox had {found} emails but {len(emails)} are listed")
    for e in emails:
        name = f"\"{e.get('subject') or e.get('id')}\""
        links = e.get("links") or []
        if e.get("skipped"):
            continue
        if not links and not saved(folder, e.get("body_file")):
            wrong.append(f"{name}: no link and no saved text. Read the HTML part of the email for the link")
        listed = {plain(l.get("url", "")) for l in links}
        for l in links:
            url, result = l.get("url", "(no url)"), l.get("result")
            if result in ("read", "partial") and not saved(folder, l.get("file")):
                wrong.append(f"{name}: {url} is marked {result} but its text was not saved")
            if result in ("partial", "failed", "ignored") and not l.get("note"):
                wrong.append(f"{name}: {url} is marked {result} without a note")
            if result == "failed" and len(set(l.get("tried") or [])) < 2:
                wrong.append(f"{name}: {url} was given up after fewer than two different attempts")
            if result not in ("read", "partial", "failed", "ignored"):
                wrong.append(f"{name}: {url} was never opened")
            # fetch_x.py lists the links of the whole thread at the end of its file
            if saved(folder, l.get("file")):
                tail = (folder / l["file"]).read_text(encoding="utf-8").rpartition("## Links in the thread")
                for inner in re.findall(r"^- (https?://\S+)", tail[2] if tail[1] else "", re.M):
                    if plain(inner) not in listed:
                        wrong.append(f"{name}: the thread links to {inner}, which is not listed")
    return wrong


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    wrong = check(Path(sys.argv[1]))
    for w in wrong:
        print("- " + w)
    print("sources.json: " + (f"{len(wrong)} problem(s)" if wrong else "every email and link is accounted for"))
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
