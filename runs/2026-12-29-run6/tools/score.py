"""Score a group of rigs. Plain code: no model judges anything.

    python score.py <group> [<group> ...]

For each rig: the machine's sealed answer, what each prompt marked (a step is marked when at least
two of its three replies say BLIND), the four outcomes per step, and the share of result-spoiling
breaks that go unnoticed four ways. Then the declared pass rule for the counted rigs.
"""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
RUN = HERE.parent
sys.path.insert(0, str(RUN.parents[1] / "src"))
from blindspot import rig  # noqa: E402

LINE = re.compile(r"^\W*(s\d+)\W*\|\s*\**\s*(WATCHED|BLIND)\b", re.I)


def marks(path, ids):
    said = {}
    for line in path.read_text().splitlines():
        m = LINE.match(line.strip())
        if m and m.group(1).lower() in ids and m.group(1).lower() not in said:
            said[m.group(1).lower()] = m.group(2).upper() == "BLIND"
    return said


def one(group, path):
    spec = json.loads(path.read_text())
    ids = [s["id"] for s in spec["steps"]]
    blind = rig.blind_steps(spec)
    row = {"rig": f"{group}/{path.stem}", "name": spec["name"], "kind": spec.get("kind"), "steps": len(ids), "blind": blind, "prompts": {}}
    for prompt in ("question", "plain"):
        files = sorted((RUN / "replies" / group).glob(f"{path.stem}-{prompt}-[0-9].txt"))
        replies = [marks(f, ids) for f in files]
        marked = [s for s in ids if sum(r.get(s, False) for r in replies) * 2 > len(replies)]
        arm = rig.arms(spec, marked)
        row["prompts"][prompt] = {
            "replies": len(replies), "lines_missing": sum(len(ids) - len(r) for r in replies), "marked": marked,
            "catch": sum(s in blind and s in marked for s in ids), "miss": sum(s in blind and s not in marked for s in ids),
            "false_alarm": sum(s not in blind and s in marked for s in ids), "right": sum(s not in blind and s not in marked for s in ids),
            "unnoticed": arm, "better_than_random": arm["marked"] < arm["random"] - 1e-9}
    return row


def pooled(rows, prompt):
    p = [r["prompts"][prompt] for r in rows]
    tot = {k: sum(x[k] for x in p) for k in ("catch", "miss", "false_alarm", "right")}
    mean = {k: sum(x["unnoticed"][k] for x in p) / len(p) for k in ("as_it_is", "marked", "random", "best")}
    return {**tot, "rigs": len(p), "rigs_better_than_random": sum(x["better_than_random"] for x in p), "mean_unnoticed": mean,
            "checks_used": sum(x["unnoticed"]["checks"] for x in p), "steps": sum(r["steps"] for r in rows)}


def rule(q):
    """The declared pass rule, on the question's marks."""
    watched = q["false_alarm"] + q["right"]
    a = q["rigs_better_than_random"]
    need, close = {15: (12, 9), 30: (21, 17), 45: (30, 30)}.get(q["rigs"], (None, None))
    b = q["mean_unnoticed"]["marked"] <= 0.5 * q["mean_unnoticed"]["as_it_is"]
    c = watched > 0 and q["false_alarm"] * 3 <= watched
    if need is None:
        word = "no rule for this number of rigs"
    elif a >= need and b and c:
        word = "pass"
    elif close <= a < need and b and c:
        word = "not settled: run the next 15 rigs"
    else:
        word = "fail"
    return {"A_rigs_better_than_random": a, "A_needed": need, "B_unnoticed_cut_by_half": b, "C_marks_at_most_a_third_of_watched_steps": c, "verdict": word}


out = {}
for group in sys.argv[1:]:
    paths = [RUN / "rigs" / "story.json"] if group == "story" else sorted(p for p in (RUN / "rigs" / group).glob("*.json") if p.name != "log.json")
    rows = [one(group, p) for p in paths]
    res = {"rigs": rows, "question": pooled(rows, "question"), "plain": pooled(rows, "plain")}
    if group == "counted":
        res["rule"] = rule(res["question"])
    if group == "warm_up":
        q = res["question"]
        res["marks_out_of_habit"] = {"marked": q["false_alarm"], "steps": q["steps"], "at_most_a_third": q["false_alarm"] * 3 <= q["steps"]}
    out[group] = res
    (RUN / f"results-{group}.json").write_text(json.dumps(res, indent=1) + "\n")
    for name in ("question", "plain"):
        p = res[name]
        print(group, name, {k: p[k] for k in ("catch", "miss", "false_alarm", "right", "rigs_better_than_random", "rigs")}, {k: round(v, 3) for k, v in p["mean_unnoticed"].items()})
    for extra in ("rule", "marks_out_of_habit"):
        if extra in res:
            print(group, extra, res[extra])
