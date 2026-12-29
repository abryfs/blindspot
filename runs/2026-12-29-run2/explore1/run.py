"""Exploratory follow-up. `python run.py jobs <work>` writes the jobs, `python run.py score <work>` scores them."""
import json
import pathlib
import statistics as st
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent.parent / "src"))
from blindspot import real  # noqa: E402

cmd, work = sys.argv[1], pathlib.Path(sys.argv[2])
keys = {c: k for c, k in json.loads((work / "keys.json").read_text()).items() if k["status"] == "in"}
PROMPTS = {"mark-question": {2, 3}, "mark-plain": {1}}
if cmd == "jobs":
    jobs = []
    for cid in keys:
        case = json.loads((work / "cases" / cid / "case.json").read_text())
        for name in PROMPTS:
            pf = work / "prompts_sent" / f"{cid}-{name}.txt"
            pf.write_text((HERE / f"{name}.txt").read_text() + real.study_text(case))
            jobs.append({"id": f"{cid}-{name}", "model": "sonnet", "prompt_file": str(pf), "out_file": str(work / "explore1" / f"{cid}-{name}.txt")})
    (work / "jobs-explore1.jsonl").write_text("".join(json.dumps(j) + "\n" for j in jobs))
    print(len(jobs))
else:
    rows = {}
    for name, marked_values in PROMPTS.items():
        rows[name] = []
        for cid, k in keys.items():
            t = (work / "explore1" / f"{cid}-{name}.txt").read_text()
            try:
                data = json.loads(t[t.index("["): t.rindex("]") + 1])
            except ValueError:
                continue
            ans = {d.get("passage"): d.get("answer") for d in data if isinstance(d, dict)}
            if len(ans) < 0.8 * k["n"]:
                continue
            marked = {p for p, a in ans.items() if a in marked_values}
            rows[name].append({"case": cid, "key_marked": float(bool(marked & set(k["key"]))),
                               "share_marked": len(marked) / k["n"],
                               "chance": real.chance_of_hit(k["n"], len(k["key"]), min(len(marked), k["n"])),
                               "key_answers": [ans.get(p) for p in k["key"]]})
    print("| Prompt | Cases scored | Failed step marked | Share of all passages marked | Chance of marking it with that many marks | Difference | Cases above / below chance | p |")
    print("|---|---|---|---|---|---|---|---|")
    for name, rs in rows.items():
        d = [r["key_marked"] - r["chance"] for r in rs]
        print(f"| {name} | {len(rs)} | {st.mean(r['key_marked'] for r in rs):.0%} | {st.mean(r['share_marked'] for r in rs):.0%} | "
              f"{st.mean(r['chance'] for r in rs):.0%} | {st.mean(d):+.0%} | {sum(x > 0 for x in d)} / {sum(x < 0 for x in d)} | {real.sign_flip(d):.3f} |")
    (work / "explore1-results.json").write_text(json.dumps(rows, indent=1) + "\n")
