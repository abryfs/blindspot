"""Write the jobs for the second process. One call per study, no tools.

    python jobs.py <studies.json> <work dir>

studies.json is a list of {"study", "xml"}. Writes <work dir>/jobs.jsonl for run2/tools/call.py.
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "src"))
from blindspot import verdict  # noqa: E402

work = pathlib.Path(sys.argv[2])
prompt = (HERE.parent / "prompts" / "dated.txt").read_text()
for d in ("prompts_sent", "replies"):
    (work / d).mkdir(parents=True, exist_ok=True)
jobs = []
for s in json.loads(pathlib.Path(sys.argv[1]).read_text()):
    pf = work / "prompts_sent" / f"{s['study']}.txt"
    pf.write_text(prompt + verdict.reader_text(verdict.study(s["xml"])))
    jobs.append({"id": s["study"], "model": "sonnet", "prompt_file": str(pf), "out_file": str(work / "replies" / f"{s['study']}.txt")})
(work / "jobs.jsonl").write_text("".join(json.dumps(j) + "\n" for j in jobs))
print(len(jobs))
