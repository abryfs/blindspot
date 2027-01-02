"""The founder's case with nothing named. The sheet gives the steps and the readings and not what can be off.

    python unnamed10.py jobs <work dir> <group>     ten calls; group is trial or counted
    python unnamed10.py read <work dir> <group>     keep the replies and count them by a rule of words

No model reads the replies. A reply names the shift if one of its lines, before the word CHECK, speaks of the hold
(hold, wait, pause, prepar, s2) and of something that moved (shift, drift, moved, movement, reposition, slip, bump,
knock, displac, nudg). It gives the check if any of its lines, after the word CHECK, says to look again (re-touch, touch
again, repeat, re-zero, re-check, re-measure, re-reference, back to, return to) at the zero (bregma, zero, landmark,
reference). Every reply is kept so the count can be read against the words.

The rule was mended once, after a reviewer read the ten try-out replies as a person and counted 7 and 9 where the
first rule counted 8 and 7. So it is fitted to those ten replies. On the counted replies it is used as it stands.
"""
import json
import pathlib
import re
import shutil
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lab10  # noqa: E402
from lab10 import RUN, cr  # noqa: E402

MODEL, REPLIES = "sonnet", 10
HOLD = re.compile(r"\b(hold\w*|wait\w*|paus\w*|prepar\w*|s2)\b", re.I)
MOVES = re.compile(r"(shift|drift|moved|movement|reposition|slip|bump|knock|displac|nudg)", re.I)
AGAIN = re.compile(r"(re-?touch|touch\w*[^|]{0,40}\bagain|repeat|re-?zero|re-?check|re-?measure|re-?reference|back to|return to)", re.I)
ZERO = re.compile(r"(bregma|zero|landmark|reference)", re.I)


def names_it(line):
    head = line[:line.upper().index("CHECK")] if "CHECK" in line.upper() else line
    return bool(HOLD.search(head) and MOVES.search(head))


def gives_check(line):
    tail = line[line.upper().index("CHECK"):] if "CHECK" in line.upper() else ""
    return bool(AGAIN.search(tail) and ZERO.search(tail))


if __name__ == "__main__":
    mode, work, group = sys.argv[1], pathlib.Path(sys.argv[2]) / "unnamed", sys.argv[3]
    work.mkdir(parents=True, exist_ok=True)
    if mode == "jobs":
        rig = cr.load((RUN / "rigs" / "founder" / "story.py").read_text())
        sheet = "\n".join(x for x in lab10.sheet(rig).splitlines() if "Can be off here:" not in x) + "\n"
        pf = work / f"{group}.prompt.txt"
        pf.write_text((RUN / "prompts" / "unnamed.txt").read_text().replace("SHEET\n", sheet).replace("LIMIT", str(len(cr.fresh(rig)["STEPS"]))))
        jobs = [{"id": f"unnamed-{group}-{k}", "model": MODEL, "prompt_file": str(pf), "out_file": str(work / f"{group}-{k}.txt")} for k in range(1, REPLIES + 1)]
        (work / f"{group}.jsonl").write_text("".join(json.dumps(j) + "\n" for j in jobs))
        print(len(jobs), "jobs")
    else:
        dest = RUN / "replies" / f"founder-unnamed-{group}"
        dest.mkdir(parents=True, exist_ok=True)
        shutil.copy(work / f"{group}.prompt.txt", dest / "prompt.txt")
        rows = []
        for k in range(1, REPLIES + 1):
            f = work / f"{group}-{k}.txt"
            if not f.exists():
                raise SystemExit(f"{f.name} is missing")
            shutil.copy(f, dest / f"{k}.txt")
            lines = [x for x in f.read_text().splitlines() if x.strip()]
            rows.append({"reply": k, "names_the_shift": any(map(names_it, lines)), "gives_the_check": any(map(gives_check, lines)),
                         "line": next((x for x in lines if names_it(x)), "")})
        out = {"replies": len(rows), "name_the_shift": sum(r["names_the_shift"] for r in rows), "give_the_check": sum(r["gives_the_check"] for r in rows), "rows": rows}
        (RUN / f"results-founder-unnamed-{group}.json").write_text(json.dumps(out, indent=1) + "\n")
        print(out["name_the_shift"], "of", out["replies"], "name the shift;", out["give_the_check"], "give the check")
