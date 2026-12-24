"""Score a retrieval eval run.

usage: python3 evals/retrieval/score.py <run_dir> [questions.yml ...]

For each question: did the searcher open a gold page, how many reads before it,
key-fact coverage of the answer (token heuristic: numbers and capitalised words
of each key fact found in the answer), gap honesty. Prints a per-question table
and per-condition totals. Conditions are taken from file names: <condition>-*.jsonl.
"""
import json, re, sys
from pathlib import Path
import yaml

run = Path(sys.argv[1])
qfiles = sys.argv[2:] or [str(p) for p in Path(__file__).parent.glob("questions-*.yml")]
Q = {q["id"]: q for f in qfiles for q in yaml.safe_load(open(f))}


def fact_hit(fact, ans):
    fact = re.sub(r"\([^)]*\)", "", fact)  # parentheticals are attribution, not the fact
    toks = re.findall(r"\d[\d.,%$/]*|[A-Z][\w.+-]+", fact[0].lower() + fact[1:])  # skip sentence-initial capital
    toks = [t.rstrip(".,").lower() for t in toks if len(t) > 1] or fact.lower().split()[:3]
    a = ans.lower()
    return sum(t in a for t in toks) / len(toks) >= 0.6


rows, agg = [], {}
for f in sorted(run.glob("*.jsonl")):
    cond = f.stem.split("-")[0]
    for line in f.read_text().splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        q = Q.get(r["id"])
        if not q:
            continue
        opened = [p for p in r.get("files_opened", []) if p != "wiki/index.md"]
        gold = q.get("gold_pages") or []
        if gold:
            hits = [next((i + 1 for i, p in enumerate(opened) if p == g), None) for g in gold]
            # multi-hop needs every gold page; other types need any one
            pos = (None if None in hits else max(hits)) if q["type"] == "multi-hop" else min((h for h in hits if h), default=None)
            facts = q.get("key_facts") or []
            cov = sum(fact_hit(k, r.get("answer", "")) for k in facts) / max(len(facts), 1)
            # correct = the answer carries the facts; opening the gold page is reported separately
            ok = cov >= 0.5 and not r.get("gap")
        else:
            pos, cov, ok = None, None, bool(r.get("gap"))
        a = agg.setdefault(cond, {"n": 0, "ok": 0, "found": 0, "reads": 0, "searches": 0, "gold_n": 0, "pos": 0})
        a["n"] += 1; a["ok"] += ok; a["reads"] += len(opened); a["searches"] += r.get("searches", 0)
        if gold:
            a["gold_n"] += 1
            if pos:
                a["found"] += 1; a["pos"] += pos
        rows.append((cond, r["id"], q["type"], "OK " if ok else "BAD", pos, cov, len(opened), r.get("searches", 0), r.get("friction", "")[:90]))

print(f"{'cond':5} {'id':4} {'type':13} res  gold@ facts reads srch  friction")
for c, i, t, ok, pos, cov, n, s, fr in sorted(rows):
    print(f"{c:5} {i:4} {t:13} {ok} {str(pos or '-'):>5} {'' if cov is None else f'{cov:.0%}':>5} {n:5} {s:4}  {fr}")
print()
for c, a in agg.items():
    print(f"{c}: correct {a['ok']}/{a['n']}, gold found {a['found']}/{a['gold_n']}, "
          f"mean reads to gold {a['pos']/max(a['found'],1):.1f}, mean reads/q {a['reads']/a['n']:.1f}, mean searches/q {a['searches']/a['n']:.1f}")
