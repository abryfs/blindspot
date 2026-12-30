"""Score a group of rigs. Plain code: no model judges anything.

    python score.py <group> [<group> ...]

A step is marked by an arm when at least two of its three replies say BLIND.
"""
import json
import pathlib
import re
import sys

RUN = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RUN.parents[1] / "src"))
from blindspot import coderig as cr  # noqa: E402

ARMS = ("question2", "question1", "plain", "spelled", "sheet-question2", "sheet-plain")
RIVALS = ("probe", "names", "nothing", "everything")
LINE = re.compile(r"^\W*(s\d+)\W*\|\s*\**\s*(WATCHED|BLIND)\b", re.I)


def said(path, ids):
    out = {}
    for line in path.read_text().splitlines():
        m = LINE.match(line.strip())
        if m and m.group(1).lower() in ids and m.group(1).lower() not in out:
            out[m.group(1).lower()] = m.group(2).upper() == "BLIND"
    return out


def one(group, path, attempt):
    rig = cr.load(path.read_text())
    ids = [s["id"] for s in cr.fresh(rig)["STEPS"]]
    b = cr.breaks(rig)
    blind, later, smallest = cr.blind_steps(rig, b["rows"])
    row = {"rig": f"{group}/{path.stem}", "name": cr.fresh(rig)["NAME"], "attempt": attempt, "steps": len(ids), "blind": blind,
           "blind_only_later": later, "smallest_unseen_size": smallest, "spoiling_faults": len(b["rows"]), "crashed": b["crashed"],
           "lines_missing": {}, "markers": {}}
    marks = {"probe": b["probe"], "names": cr.names_rule(rig), "nothing": [], "everything": ids}
    for arm in ARMS:
        replies = [said(f, ids) for f in sorted((RUN / "replies" / group).glob(f"{path.stem}-{arm}-[0-9].txt"))]
        if replies:
            marks[arm] = [s for s in ids if sum(r.get(s, False) for r in replies) * 2 > len(replies)]
            row["lines_missing"][arm] = sum(len(ids) - len(r) for r in replies)
    for name, marked in marks.items():
        arm = cr.arms(rig, b["rows"], marked)
        c = sum(s in blind and s in marked for s in ids)
        f = sum(s not in blind and s in marked for s in ids)
        row["markers"][name] = {"marked": marked, "catch": c, "miss": len(blind) - c, "false_alarm": f, "right": len(ids) - len(blind) - f,
                                "later_caught": sum(s in marked for s in later), "unseen": arm,
                                "better_than_random": arm["marked"] < arm["random"] - 1e-9}
    return row


def pooled(rows, name):
    p = [r["markers"][name] for r in rows if name in r["markers"]]
    if not p:
        return None
    tot = {k: sum(x[k] for x in p) for k in ("catch", "miss", "false_alarm", "right", "later_caught")}
    mean = {k: sum(x["unseen"][k] for x in p) / len(p) for k in ("as_it_is", "marked", "random", "best")}
    return {**tot, "wrong": tot["miss"] + tot["false_alarm"], "steps": sum(tot[k] for k in ("catch", "miss", "false_alarm", "right")),
            "rigs": len(p), "rigs_better_than_random": sum(x["better_than_random"] for x in p), "mean_unseen": mean,
            "later": sum(len(r["blind_only_later"]) for r in rows)}


def rule(q):
    """The pass rule, on the question with both halves, reading the code. One look at 15 rigs."""
    blind, watched = q["catch"] + q["miss"], q["false_alarm"] + q["right"]
    a = q["rigs"] == 15 and q["rigs_better_than_random"] >= 12
    b = blind > 0 and q["catch"] * 3 >= blind * 2
    c = watched > 0 and q["false_alarm"] * 3 <= watched
    return {"A_beats_random_in_12_of_15_rigs": a, "A_rigs": q["rigs_better_than_random"], "B_catches_two_thirds_of_blind_steps": b,
            "C_doubts_at_most_a_third_of_watched_steps": c, "verdict": "pass" if a and b and c else "fail"}


def adds(rows, a, b):
    """Does arm a get fewer steps wrong than arm b, rig by rig?"""
    pairs = [(r["markers"][a]["miss"] + r["markers"][a]["false_alarm"], r["markers"][b]["miss"] + r["markers"][b]["false_alarm"])
             for r in rows if a in r["markers"] and b in r["markers"]]
    if not pairs:
        return None
    fewer, more = sum(x < y for x, y in pairs), sum(x > y for x, y in pairs)
    steps = sum(r["steps"] for r in rows)
    wrong_b = sum(y for _, y in pairs)
    if wrong_b * 20 <= steps:
        word = "not answered: the other arm is right on 95% of steps, so there is no room"
    elif fewer - more >= 6:
        word = "adds something"
    else:
        word = "no difference shown"
    return {"rigs_where_fewer_wrong": fewer, "rigs_where_more_wrong": more, "wrong": sum(x for x, _ in pairs), "wrong_other": wrong_b, "says": word}


for group in sys.argv[1:]:
    folder = RUN / "known" if group == "known" else RUN / "rigs" / group
    log = {x["n"]: x.get("attempt") for x in json.loads((folder / "log.json").read_text()) if x["status"] == "kept"} if (folder / "log.json").exists() else {}
    rows = [one(group, p, log.get(int(p.stem)) if p.stem.isdigit() else None) for p in sorted(folder.glob("*.py"))]
    res = {"rigs": rows}
    for name in ARMS + RIVALS:
        res[name] = pooled(rows, name)
    if group == "counted" and res["question2"]:
        res["rule"] = rule(res["question2"])
        if res["plain"]:
            res["rule_if_plain_were_judged"] = rule(res["plain"])
    res["question_against_plain_on_code"] = adds(rows, "question2", "plain")
    res["question_against_plain_on_sheet"] = adds(rows, "sheet-question2", "sheet-plain")
    if res["question2"] and res["question1"]:
        q2, q1 = res["question2"], res["question1"]
        res["second_half_on_later_only_steps"] = {
            "steps": q2["later"], "question2_caught": q2["later_caught"], "question1_caught": q1["later_caught"],
            "says": "not answered: too few such steps, or the first half caught them all" if q2["later"] < 10 or q1["later_caught"] == q1["later"]
            else ("the second half catches more" if q2["later_caught"] > q1["later_caught"] else "the second half adds nothing")}
    (RUN / f"results-{group}.json").write_text(json.dumps(res, indent=1) + "\n")
    for name in ARMS + RIVALS:
        p = res[name]
        if p:
            print(f"{group:8} {name:16} catch {p['catch']:3} miss {p['miss']:3} false alarm {p['false_alarm']:3} right {p['right']:3} | later {p['later_caught']}/{p['later']}"
                  f" | beats random {p['rigs_better_than_random']}/{p['rigs']} | unseen " + " ".join(f"{k} {v:.3f}" for k, v in p["mean_unseen"].items()))
    for key in ("rule", "rule_if_plain_were_judged", "question_against_plain_on_code", "question_against_plain_on_sheet", "second_half_on_later_only_steps"):
        if res.get(key):
            print(group, key, res[key])
