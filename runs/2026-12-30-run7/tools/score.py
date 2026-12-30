"""Score a group of rigs. Plain code: no model judges anything.

    python score.py <group> [<group> ...]

A step is marked when at least two of a prompt's three replies say BLIND.
"""
import json
import pathlib
import re
import sys

RUN = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RUN.parents[1] / "src"))
from blindspot import coderig as cr  # noqa: E402

PROMPTS = ("question2", "question1", "plain")
LINE = re.compile(r"^\W*(s\d+)\W*\|\s*\**\s*(WATCHED|BLIND)\b", re.I)


def said(path, ids):
    out = {}
    for line in path.read_text().splitlines():
        m = LINE.match(line.strip())
        if m and m.group(1).lower() in ids and m.group(1).lower() not in out:
            out[m.group(1).lower()] = m.group(2).upper() == "BLIND"
    return out


def four(ids, blind, marked):
    return {"catch": sum(s in blind and s in marked for s in ids), "miss": sum(s in blind and s not in marked for s in ids),
            "false_alarm": sum(s not in blind and s in marked for s in ids), "right": sum(s not in blind and s not in marked for s in ids)}


def one(group, path):
    source = path.read_text()
    ns = cr.load(source)
    ids = [s["id"] for s in ns["STEPS"]]
    b = cr.breaks(ns)
    blind, later = cr.blind_steps(ns, b["rows"])
    row = {"rig": f"{group}/{path.stem}", "name": ns["NAME"], "steps": len(ids), "blind": blind, "blind_only_later": later,
           "spoiling_knocks": len(b["rows"]), "crashed": b["crashed"], "markers": {}}
    marks = {"mechanical": cr.mechanical(source, ns)}
    for prompt in PROMPTS:
        replies = [said(f, ids) for f in sorted((RUN / "replies" / group).glob(f"{path.stem}-{prompt}-[0-9].txt"))]
        if replies:
            marks[prompt] = [s for s in ids if sum(r.get(s, False) for r in replies) * 2 > len(replies)]
            row.setdefault("lines_missing", {})[prompt] = sum(len(ids) - len(r) for r in replies)
    for name, marked in marks.items():
        arm = cr.arms(ns, b["rows"], marked)
        row["markers"][name] = {"marked": marked, **four(ids, blind, marked), "later_caught": sum(s in marked for s in later),
                                "unseen": arm, "better_than_random": arm["marked"] < arm["random"] - 1e-9}
    return row


def pooled(rows, name):
    p = [r["markers"][name] for r in rows if name in r["markers"]]
    if not p:
        return None
    tot = {k: sum(x[k] for x in p) for k in ("catch", "miss", "false_alarm", "right", "later_caught")}
    mean = {k: sum(x["unseen"][k] for x in p) / len(p) for k in ("as_it_is", "marked", "random", "best")}
    return {**tot, "wrong": tot["miss"] + tot["false_alarm"], "rigs": len(p), "rigs_better_than_random": sum(x["better_than_random"] for x in p),
            "mean_unseen": mean, "later": sum(len(r["blind_only_later"]) for r in rows)}


def rule(q, mech):
    watched = q["false_alarm"] + q["right"]
    a = q["rigs_better_than_random"]
    need, close = {15: (12, 9), 30: (21, 17), 45: (30, 30)}.get(q["rigs"], (None, None))
    c = watched > 0 and q["false_alarm"] * 3 <= watched
    d = q["wrong"] < mech["wrong"]
    if need is None:
        word = "no rule for this number of rigs"
    elif a >= need and c and d:
        word = "pass"
    elif close <= a < need and c and d:
        word = "not settled: run the next 15 rigs"
    else:
        word = "fail"
    return {"A_rigs_better_than_random": a, "A_needed": need, "C_doubts_at_most_a_third_of_watched_steps": c,
            "D_fewer_wrong_steps_than_the_mechanical_rule": d, "verdict": word}


for group in sys.argv[1:]:
    folder = RUN / "known" if group == "known" else RUN / "rigs" / group
    rows = [one(group, p) for p in sorted(folder.glob("*.py"))]
    res = {"rigs": rows}
    for name in PROMPTS + ("mechanical",):
        res[name] = pooled(rows, name)
    if group == "counted" and res["question2"]:
        res["rule"] = rule(res["question2"], res["mechanical"])
    (RUN / f"results-{group}.json").write_text(json.dumps(res, indent=1) + "\n")
    for name in PROMPTS + ("mechanical",):
        p = res[name]
        if p:
            print(f"{group:8} {name:10}", {k: p[k] for k in ("catch", "miss", "false_alarm", "right")}, f"later {p['later_caught']}/{p['later']}",
                  f"beats random {p['rigs_better_than_random']}/{p['rigs']}", {k: round(v, 3) for k, v in p["mean_unseen"].items()})
    if "rule" in res:
        print(group, "rule", res["rule"])
