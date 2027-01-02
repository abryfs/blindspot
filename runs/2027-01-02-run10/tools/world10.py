"""The world-maker's side. It never sees the sheet the mapper reads, a mapper prompt or any reply.

    python world10.py jobs <work dir> [group]     one call per kind of rig
    python world10.py read <work dir> [group]     check the replies, keep the usable rigs, say what to ask next

The group is 'counted' unless given. A trial group takes its kinds from kinds-<group>.json.

A rig that breaks the form or fails with an error is sent back once with the reason. A rig in which every
step comes out watched, or every step blind, or fewer than ten faults spoil the run in silence, is set aside without a word, so the world-maker is never told
what the machine measures. A kind the world-maker declines to write, asked twice, is dropped. A dropped
kind is replaced by the next spare kind.
"""
import json
import pathlib
import signal
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lab10  # noqa: E402
from lab10 import RUN, cr, lab9  # noqa: E402
from lab9 import lab8 as lab  # noqa: E402  the keep rule is the ninth run's, with one line added

MODEL, GROUP = "opus", sys.argv[3] if len(sys.argv) > 3 else "counted"
mode, work = sys.argv[1], pathlib.Path(sys.argv[2]) / "world"
work.mkdir(parents=True, exist_ok=True)
kinds = json.loads((RUN / ("kinds.json" if GROUP == "counted" else f"kinds-{GROUP}.json")).read_text())
brief = (RUN / "prompts" / "worldmaker.txt").read_text()


def job(tag, text):
    pf = work / f"{tag}.prompt.txt"
    pf.write_text(text)
    return {"id": tag, "model": MODEL, "prompt_file": str(pf), "out_file": str(work / f"{tag}.txt")}


def source_of(path):
    text = path.read_text().strip()
    if text.startswith("```"):
        text = "\n".join(line for line in text.splitlines() if not line.startswith("```"))
    return text + "\n"


FEWEST = 10      # a rig is kept only if at least this many cases spoil the run in silence


def verdict(source):
    """Why a rig cannot be used, in words that can be sent back. Empty if it can."""
    def late(*_):
        raise TimeoutError("it runs for too long")
    signal.signal(signal.SIGALRM, late)
    signal.alarm(900)
    try:
        rig = cr.load(source)
        bad = cr.problems(rig)
        if "READ" in cr.fresh(rig):
            bad = bad + ["READ is not part of the form: leave it out"]
        if not bad and "LIMITS" not in cr.fresh(rig):
            bad = ["LIMITS is missing"]
        if bad:
            return "It does not fit the form:\n" + "\n".join("- " + b for b in bad)
        a = lab.answer(rig)
    except TimeoutError:
        return "It cannot be used: it runs for too long. Keep every act and check to plain arithmetic with no long loops."
    except Exception as e:
        return f"It cannot be used: {type(e).__name__}: {e}"
    finally:
        signal.alarm(0)
    if a["looks_changed"]:
        return "When one number in w is off, some readings are taken on some runs and not on others. Every reading must be taken on every run."
    if a["crashed"]:
        return "When one number in w is off by 1 to 100 times its TYPICAL, up or down, the code sometimes fails with an error. Make it run for any value: guard divisions, roots and logarithms."
    if not a["rows"]:
        return "No error in any number of w, up to 100 times its TYPICAL, brings the result below FLAT. The result must depend on what is true."
    ns = cr.fresh(rig)
    if sum(len(v) for v in ns["OWNS"].values()) < 3 * len(ns["STEPS"]):
        return "It does not fit the form: OWNS must list at least three numbers of w for every step on average."
    if len(a["blind"]) in (0, len(ns["STEPS"])):
        return "SET ASIDE: " + ("every step came out watched" if not a["blind"] else "every step came out blind")
    signal.alarm(900)
    try:
        if not lab9.can_rise(rig):
            return ("No error in any number of w ever makes the result read higher than a run with nothing wrong. result() must return the number "
                    "the instrument reports, which an error can push up as well as down. It must not be a score of how close the run came to an expected value.")
        if lab10.key(rig)["spoiled"] < FEWEST:
            return f"SET ASIDE: fewer than {FEWEST} faults spoil the run in silence"
    except TimeoutError:
        return "It cannot be used: it runs for too long. Keep every act and check to plain arithmetic with no long loops."
    except Exception as e:
        return f"It cannot be used: {type(e).__name__}: {e}"
    finally:
        signal.alarm(0)
    return ""


names = list(kinds["counted"]) + list(kinds["spare"])
want = len(kinds["counted"])
if mode == "jobs":
    jobs = [job(f"{GROUP}-{n:02d}", brief.replace("KIND", k)) for n, k in enumerate(kinds["counted"], 1)]
    (work / "jobs.jsonl").write_text("".join(json.dumps(j) + "\n" for j in jobs))
    print(len(jobs), "jobs")
else:
    out, log, again = RUN / "rigs" / GROUP, [], []
    out.mkdir(parents=True, exist_ok=True)
    declined, calls = {}, work.parent / "calls.jsonl"
    for line in calls.read_text().splitlines() if calls.exists() else []:
        x = json.loads(line)
        if "refusal" in x.get("error", ""):
            declined[x["id"]] = declined.get(x["id"], 0) + 1
    for n, kind in enumerate(names, 1):
        tag = f"{GROUP}-{n:02d}"
        first, second = work / f"{tag}.txt", work / f"{tag}-again.txt"
        if (out / f"{n:02d}.py").exists():          # already judged and kept on an earlier read
            tries = 2 if second.exists() else 1
            log.append({"n": n, "kind": kind, "status": "kept", "attempt": tries})
            continue
        if not first.exists():
            if declined.get(tag, 0) >= 2:
                log.append({"n": n, "kind": kind, "status": "dropped: the world-maker declined to write it", "times_asked": declined[tag]})
            elif n <= want:
                again.append(job(tag, brief.replace("KIND", kind)))
            continue
        why, tries = "", 0
        for path in (first, second):
            if not path.exists():
                break
            tries += 1
            why = verdict(source_of(path))
            if not why:
                (out / f"{n:02d}.py").write_text(source_of(path))
                log.append({"n": n, "kind": kind, "status": "kept", "attempt": tries})
                break
        else:
            log.append({"n": n, "kind": kind, "status": "dropped: " + why[11:] if why.startswith("SET ASIDE") else "dropped after two tries", "why": "" if why.startswith("SET ASIDE") else why})
            continue
        if why.startswith("SET ASIDE"):
            log.append({"n": n, "kind": kind, "status": "dropped: " + why[11:], "attempt": tries})
        elif why and declined.get(tag + "-again", 0) >= 2:
            log.append({"n": n, "kind": kind, "status": "dropped: the world-maker declined to write it", "times_asked": declined[tag + "-again"]})
        elif why:
            log.append({"n": n, "kind": kind, "status": "sent back once", "why": why})
            again.append(job(f"{tag}-again", brief.replace("KIND", kind) + "\n\nYour earlier reply could not be used.\n" + why + "\nReply again with the whole code and nothing else.\n"))
    dropped = sum(x["status"].startswith("dropped") for x in log)
    started = {x["n"] for x in log} | {int(j["id"][len(GROUP) + 1:len(GROUP) + 3]) for j in again}
    for n in range(want + 1, min(want + dropped, len(names)) + 1):
        if n not in started:
            again.append(job(f"{GROUP}-{n:02d}", brief.replace("KIND", names[n - 1])))
    (out / "log.json").write_text(json.dumps(log, indent=1) + "\n")
    (work / "again.jsonl").write_text("".join(json.dumps(j) + "\n" for j in again))
    print(sum(x["status"] == "kept" for x in log), "kept |", len(again), "to send |", [(x["n"], x["status"], x.get("why", "")[:120]) for x in log if x["status"] != "kept"])
