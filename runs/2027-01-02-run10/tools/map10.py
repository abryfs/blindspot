"""The mapper's side. It sees the protocol sheet of a rig and one prompt. The arm with practice runs asks for
them first; the machine runs them and shows what came out; the mapper then writes its checks.

    python map10.py sheets <group>               write sheets/<group>/ and what is fixed about each rig into keys/<group>/
    python map10.py first <group> <work dir>     jobs for the first call of every arm
    python map10.py tries <group> <work dir>     run the practice runs asked for, then jobs for the deciding call
    python map10.py keep <group> <work dir>      copy every reply and every practice run into replies/<group>/
"""
import json
import pathlib
import shutil
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lab10  # noqa: E402
from lab10 import RUN, cr, lab9  # noqa: E402

MODEL, REPLIES = "sonnet", 3
ARMS = json.loads((RUN / "arms.json").read_text())      # arm -> practice runs allowed, as a multiple of the rig's steps
P = RUN / "prompts"
mode, group = sys.argv[1], sys.argv[2]
rigs = sorted((RUN / "rigs" / group).glob("*.py"))
sheets = RUN / "sheets" / group


def text(name):
    return (P / f"{name}.txt").read_text()


def limit(rig, arm):
    return round(ARMS[arm] * len(cr.fresh(rig)["STEPS"]))


def first_prompt(arm, rig, sheet):
    head = text("reading").replace("BUDGET", str(lab10.budget(rig)))
    if not ARMS[arm]:
        return head + text("reply") + sheet
    return head + text("tries").replace("LIMIT", str(limit(rig, arm))) + text("ask_tries") + sheet


if mode == "sheets":
    sheets.mkdir(parents=True, exist_ok=True)
    (RUN / "keys" / group).mkdir(parents=True, exist_ok=True)
    for path in rigs:
        rig = cr.load(path.read_text())
        (RUN / "keys" / group / f"{path.stem}.json").write_text(json.dumps(lab10.key(rig), indent=1) + "\n")
        (sheets / f"{path.stem}.txt").write_text(lab10.sheet(rig))
        print(path.stem, flush=True)
    print(len(rigs), "sheets")
    sys.exit()

work = pathlib.Path(sys.argv[3]) / "map"
work.mkdir(parents=True, exist_ok=True)
jobs = []
if mode == "first":
    for path in rigs:
        rig, sheet = cr.load(path.read_text()), (sheets / f"{path.stem}.txt").read_text()
        for arm in ARMS:
            pf = work / f"{group}-{path.stem}-{arm}.first.prompt.txt"
            pf.write_text(first_prompt(arm, rig, sheet))
            for k in range(1, REPLIES + 1):
                tag = f"{group}-{path.stem}-{arm}-{k}"
                jobs.append({"id": tag + (".first" if ARMS[arm] else ""), "model": MODEL, "prompt_file": str(pf),
                             "out_file": str(work / (tag + (".first.txt" if ARMS[arm] else ".txt")))})
    (work / f"{group}.first.jsonl").write_text("".join(json.dumps(j) + "\n" for j in jobs))
    print(len(jobs), "jobs")
elif mode == "tries":
    for path in rigs:
        rig, sheet = cr.load(path.read_text()), (sheets / f"{path.stem}.txt").read_text()
        for arm in [a for a in ARMS if ARMS[a]]:
            for k in range(1, REPLIES + 1):
                tag = f"{group}-{path.stem}-{arm}-{k}"
                first = (work / f"{tag}.first.txt").read_text()
                shown, found = lab9.practice(rig, lab9.asked(first, limit(rig, arm)))
                unread, over = lab9.unread_tries(first), len(lab9.asked(first, 10 ** 9)) - limit(rig, arm)
                if unread or over > 0 or not found:
                    print(f"LOOK {tag}: {len(found)} runs of {limit(rig, arm)} allowed, {len(unread)} TRY lines unread, {max(over, 0)} over the limit", flush=True)
                (work / f"{tag}.tries.txt").write_text(shown)
                (work / f"{tag}.tries.json").write_text(json.dumps(found) + "\n")
                pf = work / f"{tag}.decide.prompt.txt"
                pf.write_text(first_prompt(arm, rig, sheet) + "\nWHAT YOU ASKED FOR\n" + first.strip() + "\n\nWHAT THE PRACTICE RUNS SHOWED\n" + shown + text("decide"))
                jobs.append({"id": tag, "model": MODEL, "prompt_file": str(pf), "out_file": str(work / f"{tag}.txt")})
    (work / f"{group}.decide.jsonl").write_text("".join(json.dumps(j) + "\n" for j in jobs))
    print(len(jobs), "jobs")
else:
    dest = RUN / "replies" / group
    dest.mkdir(parents=True, exist_ok=True)
    n = 0
    for f in sorted(list(work.glob(f"{group}-*-[0-9]*.txt")) + list(work.glob(f"{group}-*.tries.json"))):
        if not f.name.endswith(".prompt.txt"):
            shutil.copy(f, dest / f.name[len(group) + 1:])
            n += 1
    print(n, "files kept")
