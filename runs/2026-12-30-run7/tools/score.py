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

ARMS = ("question2", "question1", "plain", "spelled", "sheet-question2", "sheet-question1", "sheet-plain")
RIVALS = ("probe", "names", "nothing", "everything")
LINE = re.compile(r"^\W*(s\d+)\W*\|\s*\**\s*(WATCHED|BLIND)\b(?!\s+or\b)", re.I)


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
    thin = [s for s in blind if smallest[s]["unseen_faults"] < 3]
    row = {"rig": f"{group}/{path.stem}", "name": cr.fresh(rig)["NAME"], "attempt": attempt, "steps": len(ids), "blind": blind,
           "blind_only_later": later, "blind_on_fewer_than_3_faults": thin, "unseen_by_step": smallest, "spoiling_faults": len(b["rows"]), "crashed": b["crashed"],
           "lines_missing": {}, "markers": {}}
    marks = {"probe": b["probe"], "names": cr.names_rule(rig), "nothing": [], "everything": ids}
    for arm in ARMS:
        replies = [said(f, ids) for f in sorted((RUN / "replies" / group).glob(f"{path.stem}-{arm}-[0-9].txt"))]
        if group == "counted" and len(replies) != 3:
            sys.exit(f"{group}/{path.stem} {arm}: {len(replies)} replies, not 3. Nothing scored.")
        if replies:
            marks[arm] = [s for s in ids if sum(r.get(s, False) for r in replies) * 2 > len(replies)]
            row["lines_missing"][arm] = sum(len(ids) - len(r) for r in replies)
    for name, marked in marks.items():
        arm = cr.arms(rig, b["rows"], marked)
        c = sum(s in blind and s in marked for s in ids)
        f = sum(s not in blind and s in marked for s in ids)
        row["markers"][name] = {"marked": marked, "catch": c, "miss": len(blind) - c, "false_alarm": f, "right": len(ids) - len(blind) - f,
                                "later_caught": sum(s in marked for s in later), "thin_caught": sum(s in marked for s in thin), "unseen": arm,
                                "better_than_random": arm["marked"] < arm["random"] - 1e-9}
    return row


def pooled(rows, name):
    p = [r["markers"][name] for r in rows if name in r["markers"]]
    if not p:
        return None
    tot = {k: sum(x[k] for x in p) for k in ("catch", "miss", "false_alarm", "right", "later_caught", "thin_caught")}
    tot["lines_missing"] = sum(r["lines_missing"].get(name, 0) for r in rows)
    tot["thin"] = sum(len(r["blind_on_fewer_than_3_faults"]) for r in rows)
    tot["without_thin"] = {"catch": tot["catch"] - tot["thin_caught"], "miss": tot["miss"] - (tot["thin"] - tot["thin_caught"])}
    mean = {k: sum(x["unseen"][k] for x in p) / len(p) for k in ("as_it_is", "marked", "random", "best")}
    return {**tot, "wrong": tot["miss"] + tot["false_alarm"], "steps": sum(tot[k] for k in ("catch", "miss", "false_alarm", "right")),
            "rigs": len(p), "rigs_better_than_random": sum(x["better_than_random"] for x in p), "mean_unseen": mean,
            "later": sum(len(r["blind_only_later"]) for r in rows)}


def rule(q):
    """The pass rule, on the question with both halves, reading the code. One look at 15 rigs."""
    if q["rigs"] != 15:
        return {"verdict": "not read: fewer than 15 rigs", "rigs": q["rigs"]}
    blind, watched = q["catch"] + q["miss"], q["false_alarm"] + q["right"]
    a = q["rigs_better_than_random"] >= 12
    b = blind > 0 and q["catch"] * 3 >= blind * 2
    c = watched > 0 and q["false_alarm"] * 3 <= watched
    return {"A_beats_random_in_12_of_15_rigs": a, "A_rigs": q["rigs_better_than_random"], "B_catches_two_thirds_of_blind_steps": b,
            "C_doubts_at_most_a_third_of_watched_steps": c, "verdict": "pass" if a and b and c else "fail"}


def adds(group, rows, a, b):
    """Does arm a get fewer steps wrong than arm b, rig by rig?"""
    pairs = [(r["markers"][a]["miss"] + r["markers"][a]["false_alarm"], r["markers"][b]["miss"] + r["markers"][b]["false_alarm"])
             for r in rows if a in r["markers"] and b in r["markers"]]
    if not pairs:
        return None
    fewer, more = sum(x < y for x, y in pairs), sum(x > y for x, y in pairs)
    steps = sum(r["steps"] for r in rows)
    wrong_b = sum(y for _, y in pairs)
    if fewer - more >= 6:
        word = "adds something"
    elif more - fewer >= 6:
        word = "does worse"
    elif wrong_b * 20 <= steps:
        word = "not answered: the other arm is right on 95% of steps, so there is no room"
    else:
        word = "no difference shown"
    if group == "counted" and len(pairs) != 15:
        word = "not read: fewer than 15 rigs"
    return {"rigs_where_fewer_wrong": fewer, "rigs_where_more_wrong": more, "wrong": sum(x for x, _ in pairs), "wrong_other": wrong_b, "says": word}


for group in sys.argv[1:]:
    folder = RUN / "known" if group == "known" else RUN / "rigs" / group
    log = {x["n"]: x.get("attempt") for x in json.loads((folder / "log.json").read_text()) if x["status"] == "kept"} if (folder / "log.json").exists() else {}
    rows = [one(group, p, log.get(int(p.stem)) if p.stem.isdigit() else None) for p in sorted(folder.glob("*.py"))]
    res = {"rigs": rows}
    for name in ARMS + RIVALS:
        res[name] = pooled(rows, name)
    first = [r for r in rows if r["attempt"] == 1]
    res["first_try_only"] = {name: pooled(first, name) for name in ARMS} if first and len(first) < len(rows) else None
    if group == "counted" and res["question2"]:
        res["rule"] = rule(res["question2"])
        if res["plain"]:
            res["rule_if_plain_were_judged"] = rule(res["plain"])
            if res["rule"]["verdict"] == res["rule_if_plain_were_judged"]["verdict"] == "pass":
                res["reads"] = "the written-out rig does the work, not the question"
        res["probe_against_question_on_code"] = ("running the rig with faults beats asking" if res["probe"]["wrong"] < res["question2"]["wrong"]
                                                 else "asking is not beaten by running the rig with faults")
    res["question_against_plain_on_code"] = adds(group, rows, "question2", "plain")
    res["question_against_plain_on_sheet"] = adds(group, rows, "sheet-question2", "sheet-plain")
    res["second_half_on_sheet"] = adds(group, rows, "sheet-question2", "sheet-question1")
    if res["question2"] and res["question1"]:
        q2, q1 = res["question2"], res["question1"]
        res["second_half_on_later_only_steps"] = {
            "steps": q2["later"], "question2_caught": q2["later_caught"], "question1_caught": q1["later_caught"],
            "says": "not answered: too few such steps, or the first half caught them all" if q2["later"] < 10 or q1["later_caught"] == q1["later"]
            else ("the second half catches more" if q2["later_caught"] - q1["later_caught"] >= 3 else "no difference shown")}
    (RUN / f"results-{group}.json").write_text(json.dumps(res, indent=1) + "\n")
    for name in ARMS + RIVALS:
        p = res[name]
        if p:
            print(f"{group:8} {name:16} catch {p['catch']:3} miss {p['miss']:3} false alarm {p['false_alarm']:3} right {p['right']:3} | later {p['later_caught']}/{p['later']}"
                  f" | thin {p['thin_caught']}/{p['thin']} | lines missing {p['lines_missing']} | beats random {p['rigs_better_than_random']}/{p['rigs']} | unseen " + " ".join(f"{k} {v:.3f}" for k, v in p["mean_unseen"].items()))
    for key in ("rule", "rule_if_plain_were_judged", "question_against_plain_on_code", "question_against_plain_on_sheet", "second_half_on_sheet", "second_half_on_later_only_steps", "reads", "probe_against_question_on_code"):
        if res.get(key):
            print(group, key, res[key])
