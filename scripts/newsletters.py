#!/usr/bin/env python3
"""Compare the newsletters we should receive with what their websites published.

Email is the normal route. The websites are the check, and the way to recover an issue that
never arrived. Newsletters, their sender addresses and their sites are in config.yml, `newsletters`.

    python3 scripts/newsletters.py check --mail digests/<date>/received.json
        received.json: [{"from": "...", "subject": "...", "date": "YYYY-MM-DD"}, ...] with every
        email of the last 8 days, archived and labelled ones included. Prints one line per
        newsletter and the issues that never arrived. Exit code 1 if anything needs attention.
        --out newsletters.json also writes the "Newsletters" tab of the digest page.

    python3 scripts/newsletters.py list --since 2026-12-01 [--until 2026-12-25]

    python3 scripts/newsletters.py collect --since 2026-12-01 --out digests/<date>/newsletters
        Saves the full text of each issue, links included, and an issues.json with the result of
        each one. Run it again to retry only what failed.

Standard library only.
"""
from __future__ import annotations

import argparse
import difflib
import gzip
import json
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlparse

from _lib import load_config

MIN_WORDS = 150      # a page shorter than this is a preview or an error, not an issue
ACCOUNT_MAIL = re.compile(r"login code|sign.?in|verify|confirm your|welcome to", re.I)   # not an issue
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
SILENT = {"script", "style", "svg", "noscript", "button", "form", "iframe", "nav"}


def get(url: str, timeout: int = 30) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        body = r.read()
    if body[:2] == b"\x1f\x8b":     # some servers compress even when not asked to
        body = gzip.decompress(body)
    return body.decode("utf-8", "replace")


def written_date(text: str) -> str:
    for form in ("%B %d, %Y", "%b %d, %Y"):
        try:
            return datetime.strptime(text.title(), form).date().isoformat()
        except ValueError:
            pass
    return ""


# --- what each site published: [{"date", "title", "url"}] ------------------------------------

def from_sitemap(url: str, since: str) -> list[dict]:
    """beehiiv sites. The date is the last edit, so it is confirmed on the page when it matters."""
    found = re.findall(r"<loc>([^<]+/p/[^<]+)</loc>\s*<lastmod>(\d{4}-\d\d-\d\d)", get(url))
    return [{"date": d, "title": u.rsplit("/", 1)[1].replace("-", " "), "url": u, "confirm": True} for u, d in found]


def from_latent(url: str, since: str) -> list[dict]:
    out: list[dict] = []
    for offset in range(0, 1000, 50):
        page = json.loads(get(f"{url}?sort=new&limit=50&offset={offset}"))
        page = page["posts"] if isinstance(page, dict) else page
        out += [{"date": p["post_date"][:10], "title": p["title"], "url": p["canonical_url"], "audio": p.get("type") == "podcast"} for p in page]
        if len(page) < 50 or page[-1]["post_date"][:10] < since:
            break
    return out


def from_listing(url: str, since: str) -> list[dict]:
    """Sites whose list page shows a link and a written date for each issue."""
    path = urlparse(url).path.rstrip("/")
    out: dict[str, dict] = {}
    for number in range(1, 7):
        page = get(url if number == 1 else f"{url.rstrip('/')}/page/{number}/") if number == 1 or "deeplearning" in url else ""
        links = [l for l in dict.fromkeys(re.findall(rf'href="({path}/[^"/?#]+)/?"', page)) if l not in (f"{path}/page", f"{path}/tag")]
        if "deeplearning" in url:
            links = [l for l in links if re.search(r"/issue-\d+$", l)]
        new = [l for l in links if l not in out]
        for l in new:
            out[l] = {"date": "", "title": l.rsplit("/", 1)[1].replace("-", " "), "url": urljoin(url, l), "confirm": True}
        if not new:
            break
        if "deeplearning" in url:
            oldest = min((written_date(d) for d in re.findall(r"[A-Z][a-z]{2} \d{1,2}, 20\d\d", page)), default="")
            if oldest and oldest < since:
                break
    return list(out.values())


def from_every(url: str, since: str) -> list[dict]:
    links = dict.fromkeys(re.findall(r'href="(/[a-z0-9-]+/[a-z0-9][a-z0-9-]+)"', get(url)))
    return [{"date": "", "title": l.rsplit("/", 1)[1].replace("-", " "), "url": urljoin(url, l), "confirm": True} for l in links]


READERS = {"sitemap": from_sitemap, "latent": from_latent, "listing": from_listing, "every": from_every}


# --- reading one issue ------------------------------------------------------------------------

class Reader(HTMLParser):
    """Plain Markdown of the issue's own text, links kept: they point to the original sources."""

    def __init__(self, base: str):
        super().__init__()
        self.base, self.out, self.stack, self.inside, self.silent, self.href = base, [], [], 0, 0, []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in VOID:
            if tag == "br" and self.inside:
                self.out.append("\n")
            return
        start = a.get("id") == "content-blocks" or tag == "article"
        self.stack.append((tag, start, tag in SILENT))
        self.inside += start
        self.silent += tag in SILENT
        if self.inside and not self.silent:
            if tag in ("p", "div", "section", "tr", "blockquote", "ul", "ol"):
                self.out.append("\n\n")
            elif tag == "li":
                self.out.append("\n- ")
            elif re.fullmatch(r"h[1-6]", tag):
                self.out.append("\n\n" + "#" * int(tag[1]) + " ")
            elif tag == "a":
                self.href.append(a.get("href") or "")
                self.out.append("[")

    def handle_endtag(self, tag):
        if not any(t == tag for t, _, _ in self.stack):
            return      # a stray closing tag must not close the issue itself
        while self.stack:
            t, start, silent = self.stack.pop()
            if t == "a" and self.inside and not self.silent and self.href:
                self.out.append(f"]({urljoin(self.base, self.href.pop())})")
            self.inside -= start
            self.silent -= silent
            if t == tag:
                break

    def handle_data(self, data):
        if self.inside and not self.silent:
            self.out.append(re.sub(r"\s+", " ", data))


def read_issue(url: str) -> dict:
    page = get(url)
    reader = Reader(url)
    reader.feed(page)
    text = re.sub(r"\[\s*\]\([^)]*\)", "", "".join(reader.out))
    text = re.sub(r"[ \t]+\n", "\n", re.sub(r"\n{3,}", "\n\n", text)).strip()
    when = re.search(r'"datePublished":\s*"(\d{4}-\d\d-\d\d)|published_time" content="(\d{4}-\d\d-\d\d)', page)
    day = (when.group(1) or when.group(2)) if when else ""
    if not day:
        spoken = re.search(r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{1,2}, 20\d\d", re.sub(r"<[^>]+>", " ", page), re.I)
        day = written_date(spoken.group(0)) if spoken else ""
    title = re.search(r"<title>([^<]+)", page)
    return {"date": day, "title": unescape(title.group(1)).strip() if title else "", "text": text,
            "words": len(re.sub(r"\]\([^)]*\)", "]", text).split())}


def published(cfg: dict, since: str, until: str) -> list[dict]:
    """Issues of one newsletter in the period, with dates confirmed on the page where needed."""
    issues = [i for i in READERS[cfg["reader"]](cfg["site"], since) if not i["date"] or i["date"] >= since]
    todo = [i for i in issues if i.get("confirm")]
    if todo:
        with ThreadPoolExecutor(6) as pool:
            for issue, got in zip(todo, pool.map(try_read, [i["url"] for i in todo])):
                issue.update(date=got["date"] or issue["date"], title=got["title"] or issue["title"], got=got)
    if cfg.get("check_only"):
        issues = [i for i in issues if i["date"]]      # undated pages are guides, not issues
    return sorted((i for i in issues if not i["date"] or since <= i["date"] <= until), key=lambda i: i["date"])


def try_read(url: str) -> dict:
    error = ""
    for _ in range(2):
        try:
            return read_issue(url)
        except Exception as e:  # one bad page must not hide the others
            error = f"{type(e).__name__}: {e}"
    return {"date": "", "title": "", "text": "", "words": 0, "error": error}


# --- commands ---------------------------------------------------------------------------------

def plain(text: str) -> str:
    text = re.sub(r"\[ainews\]|[—|-]\s*(latent space|vector lab|superhuman ai|the code).*$", "", text.lower())
    return re.sub(r"[^a-z0-9]+", " ", text).strip()


def match(issues: list[dict], mails: list[dict]) -> list[dict]:
    """Issues with no email: first by title, then by date, because subjects often differ from titles."""
    left, missing = list(mails), []
    for issue in issues:
        best = max(left, key=lambda m: difflib.SequenceMatcher(None, plain(issue["title"]), plain(m["subject"])).ratio(), default=None)
        if best and difflib.SequenceMatcher(None, plain(issue["title"]), plain(best["subject"])).ratio() >= 0.6:
            left.remove(best)
        else:
            missing.append(issue)
    still = []
    for issue in missing:
        near = [m for m in left if issue["date"] and abs((date.fromisoformat(m["date"]) - date.fromisoformat(issue["date"])).days) <= 1]
        if near:
            left.remove(near[0])
        else:
            still.append(issue)
    return still


def check(cfgs: dict, mails: list[dict], today: date, out: Path | None = None) -> int:
    since, until = (today - timedelta(days=8)).isoformat(), (today - timedelta(days=1)).isoformat()
    attention, flowing, lines = 0, 0, []
    known = [s for c in cfgs.values() for s in c["senders"]] + load_config()["gmail"]["email_me"]["senders"] + ["@accounts.google.com", "@google.com"]

    def say(line: str) -> None:
        lines.append(line)
        print(line)

    for cfg in cfgs.values():
        mine = [m for m in mails if any(s in m["from"].lower() for s in cfg["senders"]) and not ACCOUNT_MAIL.search(m["subject"])]
        last = max((m["date"] for m in mine), default=None)
        try:
            issues = [i for i in published(cfg, since, until) if not i.get("audio")]    # podcasts are not always mailed
        except Exception as e:
            attention += 1
            say(f"CHECK FAILED. {cfg['name']}: its site could not be read ({type(e).__name__}: {e})")
            continue
        missing = match(issues, mine)
        state = "OK" if not missing else "NOT ARRIVING" if not mine else "INCOMPLETE"
        if not issues and not mine:
            state = "NOTHING NEW"
        attention += bool(missing)
        flowing += not missing and bool(mine)
        say(f"{state}. {cfg['name']}: {len(issues)} published, {len(issues) - len(missing)} arrived. Last email: {last or 'more than 8 days ago'}.")
        for i in missing:
            print(f"    - {i['date']} {i['title']} {i['url']}")
    strangers = sorted({m["from"] for m in mails if not any(s in m["from"].lower() for s in known)})
    if strangers:
        say("Senders not in config.yml (a newsletter may have changed its address): " + ", ".join(strangers))
    if out:     # the "Newsletters" tab of the digest page
        intro = f"Issues published from {since} to {until}, compared with the emails that arrived."
        out.write_text(json.dumps({"id": f"newsletters-{today}", "kind": "Newsletters", "title": f"{flowing} of {len(cfgs)} newsletters arriving in full",
                                   "date": today.strftime("%A, %-d %B %Y"), "status": True, "reply": False,
                                   "text": "\n\n".join([intro] + lines)}, indent=1, ensure_ascii=False), encoding="utf-8")
    return 1 if attention else 0


def collect(cfgs: dict, since: str, until: str, out: Path) -> int:
    out.mkdir(parents=True, exist_ok=True)
    ledger = out / "issues.json"
    done = {i["url"]: i for i in json.loads(ledger.read_text())} if ledger.is_file() else {}
    for key, cfg in cfgs.items():
        if cfg.get("check_only"):
            continue        # its site limits free reading: use the emails
        todo = [i for i in published(cfg, since, until) if done.get(i["url"], {}).get("result") not in ("read", "partial")]
        with ThreadPoolExecutor(6) as pool:
            texts = list(pool.map(lambda i: i.get("got") or try_read(i["url"]), todo))
        for issue, got in zip(todo, texts):
            row = {"newsletter": cfg["name"], "date": issue["date"], "title": issue["title"], "url": issue["url"], "words": got["words"]}
            if got["words"] >= MIN_WORDS or issue.get("audio") and got["words"]:
                slug = re.sub(r"[^a-z0-9]+", "-", urlparse(issue["url"]).path.lower()).strip("-")[-60:].strip("-")
                name = f"{issue['date'] or 'undated'}-{key}-{slug}.md"
                (out / name).write_text(f"---\ntitle: {json.dumps(issue['title'], ensure_ascii=False)}\ntype: newsletter\nsender: {cfg['name']}\n"
                                        f"url: {issue['url']}\npublished: {issue['date']}\n---\n\n{got['text']}\n", encoding="utf-8")
                row.update(result="read", file=name)
                if issue.get("audio") and got["words"] < 1500:
                    row.update(result="partial", note="episode page with show notes, no transcript")
            else:
                row.update(result="failed", note=got.get("error") or f"only {got['words']} words on the page")
            done[issue["url"]] = row
    rows = sorted(done.values(), key=lambda r: (r["newsletter"], r["date"]))
    ledger.write_text(json.dumps(rows, indent=1, ensure_ascii=False), encoding="utf-8")
    for name in dict.fromkeys(r["newsletter"] for r in rows):
        mine = [r for r in rows if r["newsletter"] == name]
        print(f"{name}: {len(mine)} issues, {sum(r['result'] == 'read' for r in mine)} read in full, {sum(r['result'] == 'partial' for r in mine)} show notes only, {mine[0]['date']} to {mine[-1]['date']}")
    failed = [r for r in rows if r["result"] == "failed"]
    for r in failed:
        print(f"- not read: {r['newsletter']} {r['date']} {r['title']} {r['url']} ({r['note']})")
    return 1 if failed else 0


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", choices=["check", "list", "collect"])
    p.add_argument("--mail", type=Path)
    p.add_argument("--since")
    p.add_argument("--until", default=date.today().isoformat())
    p.add_argument("--out", type=Path)
    p.add_argument("--only", help="one newsletter, by its key in config.yml")
    a = p.parse_args()
    cfgs = {k: v for k, v in load_config()["newsletters"].items() if isinstance(v, dict) and a.only in (None, k)}
    if a.command == "check":
        if not a.mail:
            p.error("check needs --mail")
        return check(cfgs, json.loads(a.mail.read_text(encoding="utf-8")), date.fromisoformat(a.until), a.out)
    if not a.since:
        p.error(f"{a.command} needs --since")
    if a.command == "collect":
        if not a.out:
            p.error("collect needs --out")
        return collect(cfgs, a.since, a.until, a.out)
    for cfg in cfgs.values():
        for i in published(cfg, a.since, a.until):
            print(i["date"], cfg["name"], "|", i["title"], "|", i["url"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
