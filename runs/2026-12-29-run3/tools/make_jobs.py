"""Write the reader texts and the job lists for the third run.

    python make_jobs.py <broken.json> <work dir>

Reads <work dir>/pairs.json. Writes the texts under <work dir>/texts, the prompts as sent,
two job lists for run2/tools/call.py, and studies.json with a hash of every text.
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
prompts = HERE.parent / "prompts"
for d in ("texts", "prompts_sent", "probes", "replies"):
    (work / d).mkdir(exist_ok=True)
studies, probes, verdicts = [], [], []
for p in json.loads((work / "pairs.json").read_text()):
    if p["status"] != "paired":
        continue
    for name, xml, kind, pmcid in ((p["case"], broken[p["case"]]["xml"], "broken", p["pmcid"]),
                                   (p["case"] + "-c", work / "controls" / (p["case"] + "-c") / "original.xml", "sound", p["control_pmcid"])):
        s = verdict.study(xml)
        text = verdict.reader_text(s)
        (work / "texts" / f"{name}.txt").write_text(text)
        studies.append({"study": name, "kind": kind, "pmcid": pmcid, "body_chars": s["body_chars"], "given_chars": len(text),
                        "paragraphs_removed": s["removed"], "sha256_of_text": hashlib.sha256(text.encode()).hexdigest()})
        pf = work / "prompts_sent" / f"{name}-probe.txt"
        pf.write_text((prompts / "probe.txt").read_text() + "TITLE\n" + s["title"] + "\n\nABSTRACT\n" + s["abstract"] + "\n")
        probes.append({"id": f"{name}-probe", "model": "sonnet", "prompt_file": str(pf), "out_file": str(work / "probes" / f"{name}.txt")})
        for arm in verdict.ARMS:
            pf = work / "prompts_sent" / f"{name}-{arm}.txt"
            pf.write_text((prompts / f"{arm}.txt").read_text() + text)
            verdicts.append({"id": f"{name}-{arm}", "model": "sonnet", "prompt_file": str(pf), "out_file": str(work / "replies" / f"{name}-{arm}.txt")})
(work / "studies.json").write_text(json.dumps(studies, indent=1) + "\n")
(work / "jobs-probes.jsonl").write_text("".join(json.dumps(j) + "\n" for j in probes))
(work / "jobs-verdicts.jsonl").write_text("".join(json.dumps(j) + "\n" for j in verdicts))
print(len(studies), "studies,", len(probes), "probes,", len(verdicts), "verdict readings")
