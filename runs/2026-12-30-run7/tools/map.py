"""The mapper's side. It sees the rig's code with comments removed, and one of three prompts. Nothing else.

    python map.py jobs <group> <work dir>      three calls per rig and prompt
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

MODEL, REPLIES, PROMPTS = "sonnet", 3, ("question2", "question1", "plain")
mode, group, work = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3]) / "map"
work.mkdir(parents=True, exist_ok=True)
folder = RUN / "known" if group == "known" else RUN / "rigs" / group
P = RUN / "prompts"
if mode == "jobs":
    jobs = []
    for path in sorted(folder.glob("*.py")):
        code = cr.shown(path.read_text())
        for prompt in PROMPTS:
            pf = work / f"{group}-{path.stem}-{prompt}.prompt.txt"
            pf.write_text((P / "reading.txt").read_text() + (P / f"{prompt}.txt").read_text() + (P / "reply.txt").read_text() + code)
            for k in range(1, REPLIES + 1):
                jobs.append({"id": f"{group}-{path.stem}-{prompt}-{k}", "model": MODEL, "prompt_file": str(pf),
                             "out_file": str(work / f"{group}-{path.stem}-{prompt}-{k}.txt")})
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
