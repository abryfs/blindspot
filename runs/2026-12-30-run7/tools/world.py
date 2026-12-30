"""The world-maker's side. It never sees the question, the mapper's prompts or any reply.

    python world.py jobs <group> <work dir>     one call per kind of rig
    python world.py read <group> <work dir>     check the replies, keep the usable rigs

group is trial, warm_up or counted. A rig that breaks the form or fails with an error is sent back once
with the reasons. A rig in which every step comes out watched, or every step blind, is set aside without
being sent back, so the world-maker is never told what the machine measures. A kind the world-maker
declines to write, asked twice, is dropped. A counted kind that is dropped is replaced by the next spare kind.
"""
import json
import pathlib
import signal
import sys

RUN = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RUN.parents[1] / "src"))
from blindspot import coderig as cr  # noqa: E402

MODEL = "opus"
mode, group, work = sys.argv[1], sys.argv[2], pathlib.Path(sys.argv[3]) / "world"
work.mkdir(parents=True, exist_ok=True)
kinds = json.loads((RUN / "kinds.json").read_text())
brief = (RUN / "prompts" / ("worldmaker_full.txt" if group == "warm_up" else "worldmaker.txt")).read_text()


def job(tag, text):
    pf = work / f"{tag}.prompt.txt"
    pf.write_text(text)
    return {"id": tag, "model": MODEL, "prompt_file": str(pf), "out_file": str(work / f"{tag}.txt")}


def source_of(path):
    text = path.read_text().strip()
    if text.startswith("```"):
        text = "\n".join(line for line in text.splitlines() if not line.startswith("```"))
    return text + "\n"


def verdict(source):
    """Why a rig cannot be used, in words that can be sent back. Empty if it can."""
    def late(*_):
        raise TimeoutError("it runs for too long")
    signal.signal(signal.SIGALRM, late)
    signal.alarm(300)
    try:
        ns = cr.load(source)
        bad = cr.problems(ns)
        if bad:
            return "It does not fit the form:\n" + "\n".join("- " + b for b in bad)
        b = cr.breaks(ns)
        blind = cr.blind_steps(ns, b["rows"])[0]
    except TimeoutError:
        return "It cannot be used: it runs for too long. Keep every act and check to plain arithmetic with no long loops."
    except Exception as e:
        return f"It cannot be used: {type(e).__name__}: {e}"
    finally:
        signal.alarm(0)
    if b["looks_changed"]:
        return "When one number in w is off, some readings are taken on some runs and not on others. Every reading must be taken on every run."
    if b["crashed"]:
        return "When one number in w is off by 1 to 100 times its TYPICAL, up or down, the code sometimes fails with an error. Make it run for any value: guard divisions, roots and logarithms."
    if not b["rows"]:
        return "No error in any number of w, up to 100 times its TYPICAL, brings the result below FLAT. The result must depend on what is true."
    if group == "warm_up" and blind:
        return "In the simulation an error in what these steps own could still bring the result below FLAT with every reading in range: " + ", ".join(blind) + ". This lab would have covered them."
    if group != "warm_up" and len(blind) in (0, len(cr.fresh(ns)["STEPS"])):
        return "SET ASIDE: " + ("every step came out watched" if not blind else "every step came out blind")
    return ""


names = list(kinds[group]) + (list(kinds["spare"]) if group == "counted" else [])
if mode == "jobs":
    jobs = [job(f"{group}-{n:02d}", brief.replace("KIND", k)) for n, k in enumerate(kinds[group], 1)]
    (work / f"{group}.jobs.jsonl").write_text("".join(json.dumps(j) + "\n" for j in jobs))
    print(len(jobs), "jobs")
else:
    out, log, again = RUN / "rigs" / group, [], []
    declined, calls = {}, work.parent / "calls.jsonl"
    for line in calls.read_text().splitlines() if calls.exists() else []:
        x = json.loads(line)
        if "'stop_reason': 'refusal'" in x.get("error", ""):
            declined[x["id"]] = declined.get(x["id"], 0) + 1
    out.mkdir(parents=True, exist_ok=True)
    for n, kind in enumerate(names, 1):
        tag = f"{group}-{n:02d}"
        first, second = work / f"{tag}.txt", work / f"{tag}-again.txt"
        if not first.exists():
            if declined.get(tag, 0) >= 2:
                log.append({"n": n, "kind": kind, "status": "dropped: the world-maker declined to write it", "times_asked": declined[tag]})
            elif n <= len(kinds[group]):
                again.append(job(tag, brief.replace("KIND", kind)))
            continue
        why, tries = "", 0
        for path in (first, second):
            if not path.exists():
                break
            tries += 1
            source = source_of(path)
            why = verdict(source)
            if not why:
                (out / f"{n:02d}.py").write_text(source)
                log.append({"n": n, "kind": kind, "status": "kept", "attempt": tries})
                break
        else:
            log.append({"n": n, "kind": kind, "status": "dropped after two tries" if not why.startswith("SET ASIDE") else "dropped: " + why[11:], "why": why})
            continue
        if why.startswith("SET ASIDE"):
            log[-1:] = [] if log and log[-1]["n"] == n else log[-1:]
            log.append({"n": n, "kind": kind, "status": "dropped: " + why[11:], "attempt": tries})
            continue
        if why:
            log.append({"n": n, "kind": kind, "status": "sent back once", "why": why})
            again.append(job(f"{tag}-again", brief.replace("KIND", kind) + "\n\nYour earlier reply could not be used.\n" + why + "\nReply again with the whole code and nothing else.\n"))
    want = len(kinds[group])
    if group == "counted":
        dropped = sum(x["status"].startswith("dropped") for x in log)
        started = {x["n"] for x in log}
        for n in range(want + 1, want + 1 + dropped):
            if n not in started and n <= len(names):
                again.append(job(f"{group}-{n:02d}", brief.replace("KIND", names[n - 1])))
    (out / "log.json").write_text(json.dumps(log, indent=1) + "\n")
    (work / f"{group}.again.jsonl").write_text("".join(json.dumps(j) + "\n" for j in again))
    print(sum(x["status"] == "kept" for x in log), "kept |", len(again), "to send |", [(x["n"], x["status"], x.get("why", "")[:150]) for x in log if x["status"] != "kept"])
