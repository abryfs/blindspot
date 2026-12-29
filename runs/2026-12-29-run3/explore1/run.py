"""Follow-up. `python run.py jobs <work>` writes the jobs, `python run.py score <work>` scores them."""
import json
import math
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
cmd, work = sys.argv[1], pathlib.Path(sys.argv[2])
pairs = [p["case"] for p in json.loads((HERE.parent / "pairs.json").read_text()) if p["status"] == "paired"]
known = json.loads((HERE.parent / "recognised.json").read_text())
if cmd == "jobs":
    jobs = []
    (work / "explore1").mkdir(exist_ok=True)
    for c in pairs:
        for name in (c, c + "-c"):
            pf = work / "prompts_sent" / f"{name}-flag.txt"
            pf.write_text((HERE / "flag.txt").read_text() + (work / "texts" / f"{name}.txt").read_text())
            jobs.append({"id": f"{name}-flag", "model": "sonnet", "prompt_file": str(pf), "out_file": str(work / "explore1" / f"{name}.txt")})
    (work / "jobs-explore1.jsonl").write_text("".join(json.dumps(j) + "\n" for j in jobs))
    print(len(jobs))
else:
    src = HERE / "replies"
    flag = {}
    for c in pairs:
        for name in (c, c + "-c"):
            flag[name] = not (src / f"{name}.txt").read_text().strip().upper().startswith("NONE")
    out = {"flagged": sorted(n for n, f in flag.items() if f), "groups": {}}
    for gname, cases in (("not recognised", [c for c in pairs if not known.get(c)]), ("all", pairs)):
        catch = sum(flag[c] for c in cases)
        alarm = sum(flag[c + "-c"] for c in cases)
        w = sum(flag[c] and not flag[c + "-c"] for c in cases)
        l = sum(flag[c + "-c"] and not flag[c] for c in cases)
        n, k = w + l, max(w, l)
        p = min(1.0, 2 * sum(math.comb(n, i) for i in range(k, n + 1)) / 2 ** n) if n else 1.0
        out["groups"][gname] = {"n": len(cases), "catches": catch, "misses": len(cases) - catch, "false_alarms": alarm,
                                "right_to_believe": len(cases) - alarm, "pairs_for": w, "pairs_against": l, "p": p}
        print(f"{gname}: {len(cases)} pairs. catch {catch}, miss {len(cases) - catch}, false alarm {alarm}, right {len(cases) - alarm}. pairs for / against {w} / {l}, p = {p:.4f}")
    (HERE / "results.json").write_text(json.dumps(out, indent=1) + "\n")
