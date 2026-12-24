"""Write searcher prompt files: make_prompts.py <run_name> <out_dir>; chunks of 4 questions per agent."""
import sys, yaml
from pathlib import Path
ROOT = Path(__file__).parent
run, out = sys.argv[1], Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
tpl = (ROOT / "searcher-prompt.md").read_text()
RULES = {"nav": "Do NOT use Grep, Glob, find, ls or any search; navigate only by reading `wiki/index.md` and following links between pages.",
         "free": "You may use Grep/Glob (or rg/grep) over `wiki/` as well as reading pages."}
(ROOT / "runs" / run).mkdir(parents=True, exist_ok=True)
for split in ("dev", "holdout"):
    qs = yaml.safe_load(open(ROOT / f"questions-{split}.yml"))
    for cond, rule in RULES.items():
        for n in range(0, len(qs), 4):
            chunk = qs[n:n + 4]
            name = f"{cond}-{split}{n // 4}"
            body = (tpl.replace("{CONDITION}", cond).replace("{CONDITION_RULE}", rule)
                    .replace("{OUT_FILE}", str((ROOT / "runs" / run / f"{name}.jsonl").resolve()))
                    .replace("{QUESTIONS}", "\n".join(f"- id `{q['id']}`: {q['question']}" for q in chunk)))
            (out / f"{name}.md").write_text(body)
            print(out / f"{name}.md")
