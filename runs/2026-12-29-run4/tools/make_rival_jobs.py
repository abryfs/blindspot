"""Write the texts and the job list for the rival: the third run's plain review, on group A.

    python make_rival_jobs.py <broken.json with xml paths> <work dir> <pairs.json>

Writes the prompts as sent, a job list for run2/tools/call.py, and rival_texts.json with a hash of every text.
"""
import hashlib
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "src"))
from blindspot import verdict  # noqa: E402

broken = {b["case"]: b for b in json.loads(pathlib.Path(sys.argv[1]).read_text())}
work = pathlib.Path(sys.argv[2])
prompt = (HERE.parents[1] / "2026-12-29-run3" / "prompts" / "plain.txt").read_text()
for d in ("prompts_sent", "replies"):
    (work / d).mkdir(exist_ok=True)
texts, jobs = [], []
for p in json.loads(pathlib.Path(sys.argv[3]).read_text()):
    if p["status"] != "paired" or p["group"] != "A":
        continue
    for name, xml, kind in ((p["case"], broken[p["case"]]["xml"], "retracted"), (p["case"] + "-c", work / "controls" / (p["case"] + "-c") / "original.xml", "matched")):
        s = verdict.study(xml)
        text = verdict.reader_text(s)
        texts.append({"study": name, "kind": kind, "body_chars": s["body_chars"], "given_chars": len(text), "paragraphs_removed": s["removed"],
                      "sha256_of_text": hashlib.sha256(text.encode()).hexdigest()})
        pf = work / "prompts_sent" / f"{name}-plain.txt"
        pf.write_text(prompt + text)
        jobs.append({"id": f"{name}-plain", "model": "sonnet", "prompt_file": str(pf), "out_file": str(work / "replies" / f"{name}-plain.txt")})
(HERE.parent / "rival_texts.json").write_text(json.dumps(texts, indent=1) + "\n")
(work / "jobs-rival.jsonl").write_text("".join(json.dumps(j) + "\n" for j in jobs))
print(len(texts), "texts,", len(jobs), "readings")
