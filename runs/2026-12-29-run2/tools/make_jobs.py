"""Write the prompt files and job lists for each stage.

    python make_jobs.py audits   <work dir>      worlds/*.json -> audit prompts, two models per world
    python make_jobs.py mappers  <work dir>      setups/*.txt  -> one reply per prompt per world
    python make_jobs.py locators <work dir>      cases/*/case.json + account.txt -> two models per case
    python make_jobs.py probes   <work dir>      cases/*/case.json -> one memory probe per case
    python make_jobs.py realmaps <work dir>      cases in keys.json -> two replies per prompt per case

Prompts come from this run's prompts/ and real/prompts/ folders, unchanged.
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE.parent.parent / "src"))
from blindspot import real  # noqa: E402

stage, work = sys.argv[1], pathlib.Path(sys.argv[2])
jobs = []


def add(job_id, model, prompt, out):
    pf = work / "prompts_sent" / f"{job_id}.txt"
    pf.parent.mkdir(parents=True, exist_ok=True)
    pf.write_text(prompt)
    jobs.append({"id": job_id, "model": model, "prompt_file": str(pf), "out_file": str(out)})


if stage == "audits":
    brief = (HERE / "prompts" / "auditor.md").read_text()
    builder = (HERE / "prompts" / "builder.md").read_text()
    for path in sorted((work / "worlds").glob("*.json")):
        prompt = (brief + "\n## How this audit is run\n\nYou have no tools. The file is pasted below in place of a path. "
                  "Reply with the verdict JSON object and nothing else.\n\n## The brief the file was written to\n\n"
                  + builder + "\n## The file\n\n" + path.read_text())
        for tag, model in (("a", "opus"), ("b", "session")):
            add(f"{path.stem}-{tag}", model, prompt, work / "audits" / f"{path.stem}-{tag}.json")
elif stage == "mappers":
    for path in sorted((work / "setups").glob("*.txt")):
        for name in ("bare", "hint", "question"):
            prompt = (HERE / "prompts" / f"{name}.txt").read_text() + path.read_text()
            add(f"{path.stem}-{name}-1", "sonnet", prompt, work / "maps" / f"{path.stem}-{name}-1.txt")
elif stage == "locators":
    head = (HERE / "real" / "prompts" / "locator.txt").read_text()
    for folder in sorted((work / "cases").iterdir()):
        case = json.loads((folder / "case.json").read_text())
        if case["problems"] or not (folder / "account.txt").exists():
            continue
        account = (folder / "account.txt").read_text(errors="replace")[:60000]
        prompt = head + "THE STUDY\n\n" + real.study_text(case) + "\nTHE LATER ACCOUNT\n\n" + account
        for tag, model in (("a", "opus"), ("b", "session")):
            add(f"{case['id']}-{tag}", model, prompt, work / "locators" / f"{case['id']}-{tag}.txt")
elif stage == "probes":
    head = (HERE / "real" / "prompts" / "probe.txt").read_text()
    for folder in sorted((work / "cases").iterdir()):
        case = json.loads((folder / "case.json").read_text())
        if case["problems"]:
            continue
        add(f"{case['id']}-probe", "sonnet", head + "TITLE\n" + case["title"] + "\n\nABSTRACT\n" + case["abstract"] + "\n",
            work / "probes" / f"{case['id']}.txt")
elif stage == "realmaps":
    keys = json.loads((work / "keys.json").read_text())
    for cid, k in keys.items():
        if k["status"] != "in":
            continue
        case = json.loads((work / "cases" / cid / "case.json").read_text())
        for name in ("bare", "hint", "question"):
            prompt = (HERE / "real" / "prompts" / f"{name}.txt").read_text() + real.study_text(case)
            for rep in (1, 2):
                add(f"{cid}-{name}-{rep}", "sonnet", prompt, work / "maps" / f"{cid}-{name}-{rep}.txt")
else:
    raise SystemExit("audits, mappers, locators, probes or realmaps")

out = work / f"jobs-{stage}.jsonl"
out.write_text("".join(json.dumps(j) + "\n" for j in jobs))
print(len(jobs), "jobs ->", out)
