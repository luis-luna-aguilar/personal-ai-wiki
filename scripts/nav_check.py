"""Navigation-layer lint: can every content page be reached through a middle layer?

Checks:
  1. Every content page is linked from at least one state-of or hub page
     (orphans.py counts links from index/source pages, which hides this).
  2. Every tool/model is linked from a state-of page of one of its `domains:`, or
     from a map page (listing it on every domain's page would bloat the dashboards).
  3. The index frontmatter `as_of` is not older than the newest page it lists.
  4. Reports the index size (lines, words, approx tokens).

Hub pages = state-of/*, plus map pages with `hub: true` in frontmatter.
Exit 1 when check 1, 2 or 3 fails.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "wiki"
CONTENT = ["models", "tools", "benchmarks", "workflows", "concepts", "trends",
           "training", "use-cases", "robotics", "state-of"]
LINK = re.compile(r"\]\(([^)#\s]+\.md)")


def fm(text: str) -> dict:
    if not text.startswith("---\n"):
        return {}
    out = {}
    for line in text[4:text.find("\n---", 4)].splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


def domains(v: str) -> list[str]:
    return [d.strip() for d in v.strip("[]").split(",") if d.strip()]


def links(path: Path, text: str) -> set[Path]:
    return {(path.parent / m).resolve() for m in LINK.findall(text)}


pages = {p.resolve(): p.read_text() for d in CONTENT for p in (WIKI / d).glob("*.md")}
meta = {p: fm(t) for p, t in pages.items()}
hubs = {p for p in pages if p.parent.name == "state-of" or meta[p].get("hub") == "true"}
reach = {}
for h in hubs:
    for target in links(h, pages[h]):
        reach.setdefault(target, set()).add(h)

rel = lambda p: p.relative_to(WIKI).as_posix()
fail = False

unreached = sorted(rel(p) for p in pages if p not in hubs and not reach.get(p))
print(f"1. pages not linked from any state-of/hub page: {len(unreached)}")
for r in unreached:
    print("   ", r)
fail |= bool(unreached)

missing = []
for p in pages:
    if p.parent.name in ("tools", "models"):
        sos = [(WIKI / "state-of" / f"{d}.md").resolve() for d in domains(meta[p].get("domains", ""))]
        sos = [so for so in sos if so in pages]
        on_map = any(h.parent.name != "state-of" for h in reach.get(p, ()))
        if sos and not on_map and not any(p in links(so, pages[so]) for so in sos):
            missing.append(f"{rel(p)} -> {', '.join(rel(so) for so in sos)}")
print(f"2. tools/models on none of their domains' state-of pages or a map: {len(missing)}")
for m in sorted(missing):
    print("   ", m)
fail |= bool(missing)

listings = [WIKI / "index.md", *sorted((WIKI / "catalog").glob("*.md"))]
listed = [f.parent / m for f in listings for m in LINK.findall(f.read_text())]
newest = max((meta.get(p.resolve(), {}).get("as_of", "") for p in listed), default="")
idx_asof = fm((WIKI / "index.md").read_text()).get("as_of", "")
print(f"3. index as_of {idx_asof}, newest listed page {newest}" + ("  STALE" if idx_asof < newest else ""))
fail |= idx_asof < newest

over = [f for f in listings if len(f.read_bytes()) > 45_000]
largest = max(listings, key=lambda f: len(f.read_bytes()))
print(f"4. index + catalog: {len(listings)} files, largest {rel(largest)} {len(largest.read_bytes()) // 1024} KB; hubs: {len(hubs)}")
for f in over:
    print(f"    {rel(f)} is over ~45 KB: one default agent read stops partway")
sys.exit(1 if fail else 0)
