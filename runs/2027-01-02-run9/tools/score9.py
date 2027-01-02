"""Score one group by degree. No model judges anything here.

    python score9.py <group>        group is trial or counted

For each rig: of all the effect that faults can take away in silence, the share that sits on the things a marker
marked (covered), the share of things it marked (marked), and covered minus marked (lift). Marking at random
gives a lift of 0 on average, and so does marking everything or nothing.
"""
import json
import pathlib
import random
import statistics
import sys
from fractions import Fraction

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lab9  # noqa: E402
from lab9 import RUN, cr  # noqa: E402
import score as score8  # noqa: E402  the eighth run's exact luck test

REPLIES = 3
ARMS = json.loads((RUN / "arms.json").read_text())
RULE = json.loads((RUN / "rule.json").read_text())
OTHER = {"own_step": "silent_loss_own_step", "small": "silent_loss_small"}   # second readings, never the rule
NONE = 0.01       # a thing "holds no silent loss" below this; used only to describe, never to decide


def outcome(k, marked, answer="silent_loss"):
    sl, things = k[answer], list(k[answer])
    total = sum(sl.values())
    marked = set(marked) & set(things)
    covered = sum(sl[v] for v in marked) / total if total else 0.0
    share = len(marked) / len(things)
    steps = {k["owner"][v] for v in marked}
    blind = set(k["blind_steps_yes_or_no"])
    return {"covered": covered, "marked_share": share, "lift": covered - share, "marked": len(marked),
            "loss_on_marked": sum(sl[v] for v in marked), "loss_in_all": total,
            "needless": sum(sl[v] < NONE for v in marked), "holding_left": sum(sl[v] >= NONE for v in things if v not in marked),
            "catch": sum(sl[v] >= NONE for v in marked), "right": sum(sl[v] < NONE for v in things if v not in marked),
            "steps_catch": len(steps & blind), "steps_miss": len(blind - steps), "steps_false_alarm": len(steps - blind),
            "steps_right": len(set(k["steps"]) - steps - blind),
            "false_note_marked": int(k["notes"].get("false") in steps) if "false" in k["notes"] else None,
            "things": sorted(marked)}


def best(k, n):
    sl = k["silent_loss"]
    return sorted(sl, key=sl.get, reverse=True)[:n]


def one(path, group):
    k = json.loads((RUN / "keys" / group / f"{path.stem}.json").read_text())
    rig = cr.load(path.read_text())
    things = list(k["silent_loss"])
    out = {"rig": path.stem, "name": k["name"], "things": len(things), "steps": len(k["steps"]), "total_silent_loss": sum(k["silent_loss"].values()),
           "things_holding": sum(x >= NONE for x in k["silent_loss"].values()), "markers": {}, "lines_missing": {}, "runs_used": {}, "try_lines_unread": {}}
    m = out["markers"]
    m["nothing"], m["everything"] = outcome(k, []), outcome(k, things)
    for arm, factor in ARMS.items():
        votes, shown, missing, first_alone = {v: 0 for v in things}, {v: 0 for v in things}, 0, []
        for r in range(1, REPLIES + 1):
            f = RUN / "replies" / group / f"{path.stem}-{arm}-{r}.txt"
            if not f.exists():
                raise SystemExit(f"{f.name} is missing: the group is not complete")
            said = lab9.said(f.read_text(), set(things))
            missing += len(things) - len(said)
            for v in things:
                votes[v] += bool(said.get(v))
            if r == 1:
                first_alone = [v for v in things if said.get(v)]
            if factor:
                first = (RUN / "replies" / group / f"{path.stem}-{arm}-{r}.first.txt").read_text()
                found = json.loads((RUN / "replies" / group / f"{path.stem}-{arm}-{r}.tries.json").read_text())
                out["runs_used"].setdefault(arm, []).append(len(found))
                out["try_lines_unread"][arm] = out["try_lines_unread"].get(arm, 0) + len(lab9.unread_tries(first))
                for v in {v for v, loss in found if loss > lab9.SHOWN and v in shown}:
                    shown[v] += 1
        out["lines_missing"][arm] = missing
        m[arm] = outcome(k, [v for v in things if votes[v] >= 2])
        m[arm + ", any one marks"] = outcome(k, [v for v in things if votes[v] >= 1])
        m[arm + ", first reply alone"] = outcome(k, first_alone)
        if factor:
            m[arm + ", runs only"] = outcome(k, [v for v in things if shown[v] >= 2])
            limit = round(factor * len(k["steps"]))
            m[f"rule with {arm}'s runs"] = outcome(k, lab9.rule_marks(rig, k, limit, RULE)[0])
            m[f"best possible with {arm}'s number of marks"] = outcome(k, best(k, m[arm]["marked"]))
    for name, answer in OTHER.items():
        out["markers_" + name] = {n: outcome(k, x["things"], answer) for n, x in m.items()}
    return out


def by_luck(diffs):
    return float(score8.by_luck([Fraction(round(d * 1000), 1000) for d in diffs]))


def likely_range(diffs, draws=10000):
    rnd = random.Random("run9 range")
    means = sorted(statistics.mean(rnd.choices(diffs, k=len(diffs))) for _ in range(draws))
    return [round(means[int(0.05 * draws)], 3), round(means[int(0.95 * draws)], 3)]


def compare(rows, a, b, where="markers"):
    """Is a better than b? Lift is what counts: it already charges each mark against what the mark covers.
    Not a trade: a must not cover less by more than luck."""
    d = {key: [r[where][a][key] - r[where][b][key] for r in rows] for key in ("lift", "covered", "marked_share")}
    better, worse = by_luck(d["lift"]), by_luck([-x for x in d["lift"]])
    covers_less = by_luck([-x for x in d["covered"]]) <= 0.2 and sum(d["covered"]) < 0
    says = ("clear improvement" if better <= 0.05 and not covers_less else
            "higher lift, but covers less" if better <= 0.05 else "does worse" if worse <= 0.05 else "no clear difference")
    return {"says": says, "lift": [round(statistics.mean(r[where][x]["lift"] for r in rows), 3) for x in (a, b)],
            "covered": [round(statistics.mean(r[where][x]["covered"] for r in rows), 3) for x in (a, b)],
            "marked_share": [round(statistics.mean(r[where][x]["marked_share"] for r in rows), 3) for x in (a, b)],
            "rigs_higher_lift": sum(x > 0.0005 for x in d["lift"]), "rigs_lower_lift": sum(x < -0.0005 for x in d["lift"]),
            "by_luck_better": round(better, 4), "covers_less": covers_less, "lift_gain_likely_range": likely_range(d["lift"])}


def pooled(rows, name):
    ms = [r["markers"][name] for r in rows]
    mean = lambda key: round(statistics.mean(x[key] for x in ms), 3)
    notes = [x["false_note_marked"] for x in ms if x["false_note_marked"] is not None]
    every = sum(x["loss_in_all"] for x in ms)
    return {"covered": mean("covered"), "marked_share": mean("marked_share"), "lift": mean("lift"),
            "all_rigs_as_one": {"covered": round(sum(x["loss_on_marked"] for x in ms) / every, 3) if every else 0.0,
                                "marked_share": round(sum(x["marked"] for x in ms) / sum(r["things"] for r in rows), 3)},
            "things_marked": sum(x["marked"] for x in ms), "needless": sum(x["needless"] for x in ms), "holding_left": sum(x["holding_left"] for x in ms),
            "things_catch_miss_false_alarm_right": [sum(x[key] for x in ms) for key in ("catch", "holding_left", "needless", "right")],
            "steps": [sum(x[key] for x in ms) for key in ("steps_catch", "steps_miss", "steps_false_alarm", "steps_right")],
            "false_note_marked": [sum(notes), len(notes)]}


if __name__ == "__main__":
    group = sys.argv[1]
    rows = [one(p, group) for p in sorted((RUN / "rigs" / group).glob("*.py"))]
    names = list(rows[0]["markers"])
    res = {"rigs": len(rows), "things": sum(r["things"] for r in rows), "things_holding_silent_loss": sum(r["things_holding"] for r in rows),
           "steps": sum(r["steps"] for r in rows), "markers": {n: pooled(rows, n) for n in names},
           "lines_missing": {a: sum(r["lines_missing"][a] for r in rows) for a in ARMS},
           "try_lines_unread": {a: sum(r["try_lines_unread"].get(a, 0) for r in rows) for a in ARMS if ARMS[a]}, "compare": {}, "per_rig": rows}
    runs_arms = [a for a in ARMS if ARMS[a]]
    for a in runs_arms:
        res["compare"][f"{a} against plain"] = compare(rows, a, "plain")
        for b in [f"rule with {a}'s runs", a + ", runs only"]:
            res["compare"][f"{a} against {b}"] = compare(rows, a, b)
        for name in OTHER:
            res["compare"][f"{a} against plain, answer '{name}'"] = compare(rows, a, "plain", "markers_" + name)
    if len(runs_arms) == 2:
        res["compare"][f"{runs_arms[1]} against {runs_arms[0]}"] = compare(rows, runs_arms[1], runs_arms[0])
    top = RULE["process"]
    res["compare"][f"plain against rule with {top}'s runs"] = compare(rows, "plain", f"rule with {top}'s runs")
    for name in OTHER:
        res["compare"][f"plain against rule with {top}'s runs, answer '{name}'"] = compare(rows, "plain", f"rule with {top}'s runs", "markers_" + name)
    chance = [r["markers"]["plain"]["lift"] for r in rows]
    read = len(rows) == 30
    res["claims"] = {"1. asking plainly against the rule with three practice runs a step": res["compare"][f"plain against rule with {top}'s runs"]["says"] if read else "not read: not exactly 30 rigs",
                     "2. practice runs on top against asking plainly": res["compare"][f"{top} against plain"]["says"] if read else "not read: not exactly 30 rigs",
                     "asking plainly against marking at random (lift 0)": {"lift": round(statistics.mean(chance), 3), "by_luck": round(by_luck(chance), 4), "likely_range": likely_range(chance)}}
    (RUN / f"results-{group}.json").write_text(json.dumps(res, indent=1) + "\n")
    print(f"{group}: {res['rigs']} rigs, {res['things']} things, {res['things_holding_silent_loss']} hold silent loss, {res['steps']} steps")
    for n in names:
        p = res["markers"][n]
        print(f"{n:42} covered {p['covered']:5.0%} marked {p['marked_share']:4.0%} lift {p['lift']:+.3f} as one {p['all_rigs_as_one']['covered']:4.0%}/{p['all_rigs_as_one']['marked_share']:4.0%} | things marked {p['things_marked']:4} c/m/fa/r {p['things_catch_miss_false_alarm_right']} | steps c/m/fa/r {p['steps']} | false note {p['false_note_marked']}")
    for name, c in res["compare"].items():
        print(name, {k: v for k, v in c.items()})
    print("claims", res["claims"])
    print("lines missing", res["lines_missing"], "try lines unread", res["try_lines_unread"])
