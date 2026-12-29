"""The mapper's side. It sees the rig as described by code and one of two prompts. Nothing else.

    python map.py jobs <group> <work dir>      three calls per rig and prompt
    python map.py keep <group> <work dir>      copy the replies into replies/<group>/
"""
import json
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
RUN = HERE.parent
sys.path.insert(0, str(RUN.parents[1] / "src"))
from blindspot import rig  # noqa: E402

MODEL, REPLIES = "sonnet", 3
mode, group, work = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3]) / "map"
work.mkdir(parents=True, exist_ok=True)
rigs = sorted(p for p in (RUN / "rigs" / group).glob("*.json") if p.name != "log.json") if group != "story" else [RUN / "rigs" / "story.json"]
if mode == "jobs":
    jobs = []
    for path in rigs:
        text = rig.describe(json.loads(path.read_text()))
        for prompt in ("question", "plain"):
            pf = work / f"{group}-{path.stem}-{prompt}.prompt.txt"
            pf.write_text((RUN / "prompts" / f"{prompt}.txt").read_text() + text)
            for k in range(1, REPLIES + 1):
                jobs.append({"id": f"{group}-{path.stem}-{prompt}-{k}", "model": MODEL, "prompt_file": str(pf), "out_file": str(work / f"{group}-{path.stem}-{prompt}-{k}.txt")})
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
