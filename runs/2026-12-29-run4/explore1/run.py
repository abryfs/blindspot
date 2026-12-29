"""Follow-up. `python run.py jobs <broken.json with xml paths> <work>` writes the jobs, `python run.py score` scores the replies."""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "src"))
from blindspot import verdict  # noqa: E402

pairs = [p["case"] for p in json.loads((HERE.parent / "pairs-A.json").read_text()) if p["status"] == "paired"]
if sys.argv[1] == "jobs":
    broken = {b["case"]: b["xml"] for b in json.loads(pathlib.Path(sys.argv[2]).read_text())}
    work = pathlib.Path(sys.argv[3])
    (work / "explore1").mkdir(exist_ok=True)
    prompt = (HERE.parents[1] / "2026-12-29-run3" / "explore1" / "flag.txt").read_text()
    jobs = []
    for c in pairs:
        for name, xml in ((c, broken[c]), (c + "-c", work / "controls" / (c + "-c") / "original.xml")):
            pf = work / "prompts_sent" / f"{name}-flag.txt"
            pf.write_text(prompt + verdict.reader_text(verdict.study(xml)))
            jobs.append({"id": f"{name}-flag", "model": "sonnet", "prompt_file": str(pf), "out_file": str(work / "explore1" / f"{name}.txt")})
    (work / "jobs-explore1.jsonl").write_text("".join(json.dumps(j) + "\n" for j in jobs))
    print(len(jobs))
else:
    flag = {n: not (HERE / "replies" / f"{n}.txt").read_text().strip().upper().startswith("NONE") for c in pairs for n in (c, c + "-c")}
    check = {r["case"]: r for r in json.loads((HERE.parent / "results.json").read_text())["studies"]}
    catch, alarm = sum(flag[c] for c in pairs), sum(flag[c + "-c"] for c in pairs)
    w = sum(flag[c] and not flag[c + "-c"] for c in pairs)
    l = sum(flag[c + "-c"] and not flag[c] for c in pairs)
    out = {"pairs": len(pairs), "catch": catch, "miss": len(pairs) - catch, "false_alarm": alarm, "right": len(pairs) - alarm,
           "only_the_retracted_one_flagged": w, "only_the_matched_one_flagged": l, "sign_test_p": verdict.sign_test(w, l),
           "retracted_flagged_by_both": sum(flag[c] and check[c]["retracted"]["flag_by_year_rule"] for c in pairs),
           "retracted_flagged_by_model_only": sum(flag[c] and not check[c]["retracted"]["flag_by_year_rule"] for c in pairs),
           "retracted_flagged_by_code_only": sum(not flag[c] and check[c]["retracted"]["flag_by_year_rule"] for c in pairs),
           "flagged": sorted(n for n, f in flag.items() if f)}
    (HERE / "results.json").write_text(json.dumps(out, indent=1) + "\n")
    print({k: v for k, v in out.items() if k != "flagged"})
