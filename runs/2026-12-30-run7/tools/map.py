"""The mapper's side. It sees the rig as code with comments removed, or as a protocol sheet cut from the
same file by code, and one prompt. Nothing else.

    python map.py jobs <group> <work dir>      three calls per rig and arm
    python map.py keep <group> <work dir>      copy the replies into replies/<group>/

group is trial, warm_up, counted or known (the hand-made rigs).
"""
import json
import pathlib
import shutil
import sys

RUN = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RUN.parents[1] / "src"))
from blindspot import coderig as cr  # noqa: E402

MODEL, REPLIES = "sonnet", 3
# view, name of the arm, the paragraph on how to decide
ARMS = (("code", "question2", "question2"), ("code", "question1", "question1"), ("code", "plain", "plain"),
        ("code", "spelled", "spelled"), ("sheet", "sheet-question2", "question2"), ("sheet", "sheet-question1", "question1"),
        ("sheet", "sheet-plain", "plain"))
mode, group, work = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3]) / "map"
work.mkdir(parents=True, exist_ok=True)
folder = RUN / "known" if group == "known" else RUN / "rigs" / group
P = RUN / "prompts"
if mode == "jobs":
    jobs = []
    for path in sorted(folder.glob("*.py")):
        rig = cr.load(path.read_text())
        body = {"code": cr.shown(rig["source"]), "sheet": cr.sheet(rig)}
        for view, arm, how in ARMS:
            pf = work / f"{group}-{path.stem}-{arm}.prompt.txt"
            pf.write_text((P / f"reading_{view}.txt").read_text() + (P / f"{how}.txt").read_text() + (P / f"reply_{view}.txt").read_text() + body[view])
            for k in range(1, REPLIES + 1):
                jobs.append({"id": f"{group}-{path.stem}-{arm}-{k}", "model": MODEL, "prompt_file": str(pf),
                             "out_file": str(work / f"{group}-{path.stem}-{arm}-{k}.txt")})
    (work / f"{group}.jobs.jsonl").write_text("".join(json.dumps(j) + "\n" for j in jobs))
    print(len(jobs), "jobs")
else:
    dest = RUN / "replies" / group
    dest.mkdir(parents=True, exist_ok=True)
    n = 0
    for f in sorted(work.glob(f"{group}-*-[0-9].txt")):
        shutil.copy(f, dest / f.name[len(group) + 1:])
        n += 1
    print(n, "replies kept")
