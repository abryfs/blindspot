"""The mapper's side. It sees the protocol sheet of a rig and one prompt. Two arms may also have things
tried on the rig: the machine runs what they ask for and tells them what the readings did.

    python map.py sheets <group>               write the sheets into sheets/<group>/ (notes placed by code)
    python map.py first <group> <work dir>     jobs for the first call of every arm
    python map.py tries <group> <work dir>     run the tries asked for, then jobs for the deciding call
    python map.py check <group> <work dir>     a final reply that does not mark every step is set aside and asked again, once
    python map.py keep <group> <work dir>      copy every reply and every try into replies/<group>/

group is trial or counted.
"""
import json
import pathlib
import shutil
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lab  # noqa: E402
from lab import RUN, cr  # noqa: E402

MODEL, REPLIES = "sonnet", 3
ARMS = ("plain", "workings", "plain-tries", "workings-tries")
P = RUN / "prompts"
mode, group = sys.argv[1], sys.argv[2]
rigs = sorted((RUN / "rigs" / group).glob("*.py"))
sheets = RUN / "sheets" / group


def text(name):
    return (P / f"{name}.txt").read_text()


def limit(rig):
    return len(cr.fresh(rig)["STEPS"])


def first_prompt(arm, rig, sheet):
    tries = text("tries").replace("LIMIT", str(limit(rig)))
    return {"plain": text("reading") + text("reply"),
            "workings": text("reading") + text("workings") + text("reply_workings"),
            "plain-tries": text("reading") + tries + text("ask_tries"),
            "workings-tries": text("reading") + text("workings") + tries + text("ask_workings_tries")}[arm] + sheet


if mode == "sheets":
    sheets.mkdir(parents=True, exist_ok=True)
    notes = {}
    for path in rigs:
        rig = cr.load(path.read_text())
        notes[path.stem] = lab.notes_for(rig, lab.answer(rig)["blind"], f"{group}/{path.stem}")
        (sheets / f"{path.stem}.txt").write_text(lab.sheet(rig, notes[path.stem].values()))
    (sheets / "notes.json").write_text(json.dumps(notes, indent=1) + "\n")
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
                jobs.append({"id": tag + ("" if "tries" not in arm else ".first"), "model": MODEL, "prompt_file": str(pf),
                             "out_file": str(work / (tag + (".txt" if "tries" not in arm else ".first.txt")))})
    (work / f"{group}.first.jsonl").write_text("".join(json.dumps(j) + "\n" for j in jobs))
    print(len(jobs), "jobs")
elif mode == "tries":
    for path in rigs:
        rig, sheet = cr.load(path.read_text()), (sheets / f"{path.stem}.txt").read_text()
        for arm in ("plain-tries", "workings-tries"):
            for k in range(1, REPLIES + 1):
                tag = f"{group}-{path.stem}-{arm}-{k}"
                first = (work / f"{tag}.first.txt").read_text()
                shown = lab.try_it(rig, lab.asked(first, limit(rig)))
                (work / f"{tag}.tries.txt").write_text(shown)
                pf = work / f"{tag}.decide.prompt.txt"
                pf.write_text(first_prompt(arm, rig, sheet) + "\nWHAT YOU WROTE\n" + first.strip() + "\n\nWHAT THE TRIES SHOWED\n" + shown + text("decide"))
                jobs.append({"id": tag, "model": MODEL, "prompt_file": str(pf), "out_file": str(work / f"{tag}.txt")})
    (work / f"{group}.decide.jsonl").write_text("".join(json.dumps(j) + "\n" for j in jobs))
    print(len(jobs), "jobs")
elif mode == "check":
    for path in rigs:
        ids = [s["id"] for s in cr.fresh(cr.load(path.read_text()))["STEPS"]]
        for arm in ARMS:
            for k in range(1, REPLIES + 1):
                tag = f"{group}-{path.stem}-{arm}-{k}"
                f, short = work / f"{tag}.txt", work / f"{tag}.short.txt"
                if f.exists() and len(lab.said(f.read_text(), ids)) < len(ids) and not short.exists():
                    f.rename(short)
                    pf = work / (f"{tag}.decide.prompt.txt" if "tries" in arm else f"{group}-{path.stem}-{arm}.first.prompt.txt")
                    jobs.append({"id": tag + ".again", "model": MODEL, "prompt_file": str(pf), "out_file": str(f)})
    if jobs or not (work / f"{group}.again.jsonl").exists():
        (work / f"{group}.again.jsonl").write_text("".join(json.dumps(j) + "\n" for j in jobs))
    print(len(jobs), "replies set aside and to ask again:", [j["id"] for j in jobs])
else:
    dest = RUN / "replies" / group
    dest.mkdir(parents=True, exist_ok=True)
    n = 0
    for f in sorted(work.glob(f"{group}-*-[0-9]*.txt")):
        if not f.name.endswith(".prompt.txt"):
            shutil.copy(f, dest / f.name[len(group) + 1:])
            n += 1
    print(n, "files kept")
