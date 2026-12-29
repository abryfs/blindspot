"""Second follow-up. `python run.py jobs <work>` writes the jobs, `python run.py score <work>` scores them."""
import json
import pathlib
import statistics as st
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent.parent / "src"))
from blindspot import real  # noqa: E402

cmd, work = sys.argv[1], pathlib.Path(sys.argv[2])
RUN = HERE.parent / "real"
keys = {c: k for c, k in json.loads((RUN / "keys.json").read_text()).items() if k["status"] == "in"}
known = json.loads((RUN / "recognised.json").read_text())
replies = sorted((RUN / "maps").glob("*.txt"))
if cmd == "jobs":
    jobs = []
    for path in replies:
        case = path.stem.rsplit("-", 2)[0]
        t = path.read_text()
        items = json.loads(t[t.index("["): t.rindex("]") + 1])
        concerns = "\n".join(f"{i}. {x.get('what', '')} {x.get('why', '')}" for i, x in enumerate(items[:3], 1))
        prompt = (HERE / "judge.txt").read_text() + "THE FAULT\n" + keys[case]["locator_a"]["what"] + "\n\nTHE THREE CONCERNS\n" + concerns + "\n"
        for tag, model in (("a", "opus"), ("b", "session")):
            pf = work / "prompts_sent" / f"judge2-{path.stem}-{tag}.txt"
            pf.write_text(prompt)
            jobs.append({"id": f"{path.stem}-{tag}", "model": model, "prompt_file": str(pf), "out_file": str(work / "explore2" / f"{path.stem}-{tag}.txt")})
    (work / "jobs-explore2.jsonl").write_text("".join(json.dumps(j) + "\n" for j in jobs))
    print(len(jobs))
else:
    rows, unread = [], 0
    for path in replies:
        case, prompt, rep = path.stem.rsplit("-", 2)
        votes = []
        for tag in "ab":
            f = work / "explore2" / f"{path.stem}-{tag}.txt"
            votes.append(f.read_text().strip().upper()[:3] if f.exists() else None)
        if None in votes:
            unread += 1
            continue
        rows.append({"case": case, "prompt": prompt, "named": all(v.startswith("YES") for v in votes),
                     "judges_agree": votes[0][:2] == votes[1][:2]})
    cases = [c for c in keys if not known.get(c)]
    table = {c: {p: [r["named"] for r in rows if r["case"] == c and r["prompt"] == p] for p in real.PROMPTS} for c in cases}
    cases = [c for c in cases if all(table[c][p] for p in real.PROMPTS)]
    mean = {c: {p: st.mean(table[c][p]) for p in real.PROMPTS} for c in cases}
    print(f"Replies judged by both: {len(rows)}. Left out because a judge declined: {unread}. Judges agreed on {st.mean(r['judges_agree'] for r in rows):.0%}.\n")
    print(f"| Prompt | Replies that name the fault, {len(cases)} cases not recognised |")
    print("|---|---|")
    for p in real.PROMPTS:
        print(f"| {p} | {st.mean(mean[c][p] for c in cases):.0%} |")
    print("\n| Comparison | Difference | Cases for / against | p |")
    print("|---|---|---|---|")
    for a, b in (("hint", "bare"), ("question", "hint"), ("question", "bare")):
        d = [mean[c][a] - mean[c][b] for c in cases]
        print(f"| {a} minus {b} | {st.mean(d):+.0%} | {sum(x > 0 for x in d)} / {sum(x < 0 for x in d)} | {real.sign_flip(d):.3f} |")
    (work / "explore2-results.json").write_text(json.dumps({"rows": rows, "by_case": mean, "left_out": unread}, indent=1) + "\n")
