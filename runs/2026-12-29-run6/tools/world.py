"""The world-maker's side. It never sees the question or the mapper's prompts.

    python world.py jobs <group> <work dir>     write one call per kind of rig
    python world.py read <group> <work dir>     read the replies, check them, keep the usable rigs

group is trial, warm_up or counted. A reply that cannot be used is sent back once with the reasons.
A counted kind that fails twice is replaced by the next spare kind. See PROTOCOL.md.
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
RUN = HERE.parent
sys.path.insert(0, str(RUN.parents[1] / "src"))
from blindspot import rig  # noqa: E402

MODEL = "opus"
mode, group, work = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3]) / "world"
work.mkdir(parents=True, exist_ok=True)
kinds = json.loads((RUN / "kinds.json").read_text())
brief = (RUN / "prompts" / ("worldmaker_full.txt" if group == "warm_up" else "worldmaker.txt")).read_text()


def job(tag, text):
    pf = work / f"{tag}.prompt.txt"
    pf.write_text(text)
    return {"id": tag, "model": MODEL, "prompt_file": str(pf), "out_file": str(work / f"{tag}.txt")}


def verdict(spec):
    """Why a rig cannot be used, in words that can be sent back. Empty if it can."""
    bad = rig.problems(spec)
    if bad:
        return "It does not fit the form:\n" + "\n".join("- " + b for b in bad)
    blind = rig.blind_steps(spec)
    if group == "warm_up" and blind:
        return "In the simulation these quantities could still go wrong with no instrument's number showing it: " + ", ".join(blind) + ". This lab would have covered them."
    if group != "warm_up" and not blind:
        return "In the simulation every quantity came out fully covered. An ordinary working rig is not like that. Describe it as an ordinary lab really has it."
    if group != "warm_up" and len(blind) == len(spec["steps"]):
        return "In the simulation no quantity came out covered at all. An ordinary working rig has some real checks. Describe it as an ordinary lab really has it."
    return ""


def parse(path):
    text = path.read_text()
    return json.loads(text[text.index("{"):text.rindex("}") + 1])


names = list(kinds[group]) + (list(kinds["spare"]) if group == "counted" else [])
if mode == "jobs":
    jobs = [job(f"{group}-{n:02d}", brief.replace("KIND", k)) for n, k in enumerate(kinds[group], 1)]
    (work / f"{group}.jobs.jsonl").write_text("".join(json.dumps(j) + "\n" for j in jobs))
    print(len(jobs), "jobs")
else:
    out, log, again = RUN / "rigs" / group, [], []
    out.mkdir(parents=True, exist_ok=True)
    for n, kind in enumerate(names, 1):
        tag = f"{group}-{n:02d}"
        first, second = work / f"{tag}.txt", work / f"{tag}-again.txt"
        if not first.exists():
            continue
        why = ""
        for attempt, path in ((1, first), (2, second)):
            if not path.exists():
                break
            try:
                spec = parse(path)
                why = verdict(spec)
            except Exception as e:  # not JSON
                spec, why = None, f"It is not one JSON object ({type(e).__name__})."
            if not why:
                spec["kind"] = kind
                (out / f"{n:02d}.json").write_text(json.dumps(spec, indent=1) + "\n")
                log.append({"n": n, "kind": kind, "status": "kept", "attempt": attempt})
                break
        else:
            log.append({"n": n, "kind": kind, "status": "dropped after two tries", "why": why})
            continue
        if why:
            log.append({"n": n, "kind": kind, "status": "sent back once", "why": why})
            again.append(job(f"{tag}-again", brief.replace("KIND", kind) + "\n\nYour earlier reply could not be used.\n" + why + "\nReply again with the whole JSON object and nothing else.\n"))
    kept = [x for x in log if x["status"] == "kept"]
    want = len(kinds[group])
    if group == "counted":
        dropped = sum(x["status"].startswith("dropped") for x in log if x["n"] <= want + len(kinds["spare"]))
        started = {x["n"] for x in log}
        for n in range(want + 1, want + 1 + dropped):
            if n not in started and n <= len(names):
                again.append(job(f"{group}-{n:02d}", brief.replace("KIND", names[n - 1])))
    (out / "log.json").write_text(json.dumps(log, indent=1) + "\n")
    (work / f"{group}.again.jsonl").write_text("".join(json.dumps(j) + "\n" for j in again))
    print(len(kept), "kept |", len(again), "to send |", [(x["n"], x["status"]) for x in log if x["status"] != "kept"])
