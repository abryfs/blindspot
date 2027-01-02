"""Score one group. No model judges anything here.

    python score10.py <group> [workers]      group is trial or counted

A flat result comes back with every reading of the rig in range. Each marker's checks are added to the rig and every
such run is sorted into catch, miss, false alarm or right. See lab10.outcome.
"""
import json
import pathlib
import random
import statistics
import sys
from fractions import Fraction
from multiprocessing import Pool

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lab10  # noqa: E402
from lab10 import RUN, cr, lab9  # noqa: E402
import score as score8  # noqa: E402  the eighth run's exact luck test

REPLIES = 3
ARMS = json.loads((RUN / "arms.json").read_text())
RULE = json.loads((RUN / "rule.json").read_text())
ANSWERS = ("flat", "quarter", "moment")      # the first decides; the other two are second readings, never the rule
FIELDS = ("catch", "miss", "false_alarm", "right", "caught", "stopped_sound", "balance", "checks")
STEPS_TRIED = lab10.SIZES[::2] + (float("inf"),)      # the limits the search tries on each side of a check


def mean_of(outs):
    return {f: statistics.mean(o[f] for o in outs) for f in FIELDS}


def strong_set(cs, n_steps, limit):
    """A strong set of checks found by search, for comparison only. It is not proved to be the best set.
    It knows the answer: it adds, one at a time, the one-sided check that raises the balance most, then tunes each
    check's two sides in turn. Needs numpy; nothing a claim rests on does."""
    import numpy as np
    runs = [(i, r) for i, c in enumerate(cs) for r in c["runs"]]
    if not runs:
        return []
    cell = np.array([i for i, _ in runs])
    flat = np.array([r["flat"] for _, r in runs])
    n = len(cs)
    sp = np.bincount(cell[flat], minlength=n) > 0
    live = np.bincount(cell, minlength=n) > 0
    n_sp, n_so = max(int(sp.sum()), 1), max(int((live & ~sp).sum()), 1)
    devs = {}
    for j, (_, r) in enumerate(runs):
        for key, off in r["dev"].items():
            devs.setdefault(key, np.zeros(len(runs)))[j] = off

    def balance(tripped):
        left = np.bincount(cell[flat & ~tripped], minlength=n)
        stopped = np.bincount(cell[tripped], minlength=n) > 0
        return int((sp & (left == 0)).sum()) / n_sp - int((stopped & ~sp).sum()) / n_so

    def mask(ch):
        d = devs.get((ch[1], ch[0]))
        return np.zeros(len(runs), bool) if d is None else (d < -ch[2] - lab10.EPS) | (d > ch[3] + lab10.EPS)

    def all_of(chs):
        out = np.zeros(len(runs), bool)
        for ch in chs:
            out |= mask(ch)
        return out

    inf, picked = float("inf"), []
    for _ in range(limit):
        now, best = all_of(picked), (balance(all_of(picked)), None)
        for (k, v), d in devs.items():
            for t in STEPS_TRIED[:-1]:
                for ch, m in (((v, k, t, inf), d < -t - lab10.EPS), ((v, k, inf, t), d > t + lab10.EPS)):
                    b = balance(now | m)
                    if b > best[0] + 1e-12:
                        best = (b, ch)
        if best[1] is None:
            break
        picked.append(best[1])
    for _ in range(2):
        for i in range(len(picked)):
            rest = all_of(picked[:i] + picked[i + 1:])
            v, k = picked[i][0], picked[i][1]
            picked[i] = max(((v, k, lo, hi) for lo in STEPS_TRIED for hi in STEPS_TRIED), key=lambda ch: balance(rest | mask(ch)))
    return picked


def one(args):
    path, group = args
    rig = cr.load(path.read_text())
    cs = lab10.cases(rig)
    ns = cr.fresh(rig)
    n_steps, limit = len(ns["STEPS"]), lab10.budget(rig)
    sets, out = {}, {"rig": path.stem, "name": ns["NAME"], "things": len(ns["start"]()[0]), "steps": n_steps, "budget": limit,
                     "lines_unread": {}, "runs_used": {}, "try_lines_unread": {}, "checks_given": {}}
    sets["no checks"] = [[]]
    sets["rule, no practice runs"] = [lab10.rule_checks(rig, 0, RULE)[0]]
    for arm, factor in ARMS.items():
        sets[arm], unread = [], 0
        for r in range(1, REPLIES + 1):
            f = RUN / "replies" / group / f"{path.stem}-{arm}-{r}.txt"
            if not f.exists():
                raise SystemExit(f"{f.name} is missing: the group is not complete")
            checks, bad = lab10.said(f.read_text(), rig)
            sets[arm].append(checks)
            unread += len(bad)
            if factor:
                first = (RUN / "replies" / group / f"{path.stem}-{arm}-{r}.first.txt").read_text()
                out["runs_used"].setdefault(arm, []).append(len(json.loads((RUN / "replies" / group / f"{path.stem}-{arm}-{r}.tries.json").read_text())))
                out["try_lines_unread"][arm] = out["try_lines_unread"].get(arm, 0) + len(lab9.unread_tries(first))
        out["lines_unread"][arm] = unread
        out["checks_given"][arm] = [[list(c) for c in s] for s in sets[arm]]
        sets[arm + ", first reply alone"] = sets[arm][:1]
        if factor:
            sets[f"rule with {arm}'s runs"] = [lab10.rule_checks(rig, round(factor * n_steps), RULE)[0]]
    every, out["runs_used"]["rule, a run both ways for every thing"] = lab10.rule_checks(rig, 0, RULE, both_ways=True)
    sets["rule, a run both ways for every thing"] = [every]
    sets["strong set found by search"] = [strong_set(cs, n_steps, limit)]
    for answer in ANSWERS:
        out["markers" if answer == "flat" else "markers_" + answer] = {name: mean_of([lab10.outcome(cs, s, answer) for s in ss]) for name, ss in sets.items()}
    out["checks_of"] = {name: [[list(c) for c in s] for s in ss] for name, ss in sets.items() if name.startswith(("rule", "strong"))}
    return out


def by_luck(diffs):
    return float(score8.by_luck([Fraction(round(d * 1000), 1000) for d in diffs]))


def likely_range(diffs, draws=10000):
    rnd = random.Random("run10 range")
    means = sorted(statistics.mean(rnd.choices(diffs, k=len(diffs))) for _ in range(draws))
    return [round(means[int(0.05 * draws)], 3), round(means[int(0.95 * draws)], 3)]


def compare(rows, a, b, where="markers"):
    """Is a better than b? The balance is what counts: the share of spoiled runs caught, less the share of sound runs
    stopped. Not a trade: a must not catch less, and must not stop more sound runs, by more than luck."""
    d = {key: [r[where][a][key] - r[where][b][key] for r in rows] for key in ("balance", "caught", "stopped_sound")}
    better, worse = by_luck(d["balance"]), by_luck([-x for x in d["balance"]])
    catches_less = by_luck([-x for x in d["caught"]]) <= 0.2 and sum(d["caught"]) < 0
    stops_more = by_luck(d["stopped_sound"]) <= 0.2 and sum(d["stopped_sound"]) > 0
    says = ("clear improvement" if better <= 0.05 and not catches_less and not stops_more else
            "better on balance, but catches less" if better <= 0.05 and catches_less else
            "better on balance, but stops more sound runs" if better <= 0.05 else
            "does worse" if worse <= 0.05 else "no clear difference")
    mean = lambda key, x: round(statistics.mean(r[where][x][key] for r in rows), 3)
    return {"says": says, "balance": [mean("balance", a), mean("balance", b)], "caught": [mean("caught", a), mean("caught", b)],
            "stopped_sound": [mean("stopped_sound", a), mean("stopped_sound", b)],
            "rigs_higher": sum(x > 0.0005 for x in d["balance"]), "rigs_lower": sum(x < -0.0005 for x in d["balance"]),
            "by_luck_better": round(better, 4), "catches_less": catches_less, "stops_more": stops_more,
            "gain_likely_range": likely_range(d["balance"])}


def pooled(rows, name, where="markers"):
    ms = [r[where][name] for r in rows]
    tot = {f: sum(x[f] for x in ms) for f in ("catch", "miss", "false_alarm", "right")}
    return {"caught": round(statistics.mean(x["caught"] for x in ms), 3), "stopped_sound": round(statistics.mean(x["stopped_sound"] for x in ms), 3),
            "balance": round(statistics.mean(x["balance"] for x in ms), 3), "checks_a_rig": round(statistics.mean(x["checks"] for x in ms), 2),
            "all_rigs_as_one": {"catch_miss_false_alarm_right": [round(tot[f], 1) for f in ("catch", "miss", "false_alarm", "right")],
                                "caught": round(tot["catch"] / max(tot["catch"] + tot["miss"], 1e-9), 3),
                                "stopped_sound": round(tot["false_alarm"] / max(tot["false_alarm"] + tot["right"], 1e-9), 3)}}


if __name__ == "__main__":
    group = sys.argv[1]
    paths = sorted((RUN / "rigs" / group).glob("*.py"))
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 4) as pool:
        rows = pool.map(one, [(p, group) for p in paths])
    names = list(rows[0]["markers"])
    res = {"rigs": len(rows), "things": sum(r["things"] for r in rows), "steps": sum(r["steps"] for r in rows),
           "markers": {n: pooled(rows, n) for n in names},
           "markers_quarter": {n: pooled(rows, n, "markers_quarter") for n in names},
           "markers_moment": {n: pooled(rows, n, "markers_moment") for n in names},
           "check_lines_unread": {a: sum(r["lines_unread"][a] for r in rows) for a in ARMS},
           "try_lines_unread": {a: sum(r["try_lines_unread"].get(a, 0) for r in rows) for a in ARMS if ARMS[a]}, "compare": {}, "per_rig": rows}
    top = RULE["process"]
    pairs = [(top, f"rule with {top}'s runs"), (top, "plain"), ("plain", f"rule with {top}'s runs"), ("plain", "rule, no practice runs"),
             (top, "rule, a run both ways for every thing"),
             (top + ", first reply alone", f"rule with {top}'s runs"), (top + ", first reply alone", "plain, first reply alone")]
    for a, b in pairs:
        res["compare"][f"{a} against {b}"] = compare(rows, a, b)
    for answer in ANSWERS[1:]:
        for a, b in pairs[:2]:
            res["compare"][f"{a} against {b}, answer '{answer}'"] = compare(rows, a, b, "markers_" + answer)
    read = len(rows) == 30
    res["claims"] = {"1. checks written after practice runs against the rule with the same practice runs": res["compare"][f"{top} against rule with {top}'s runs"]["says"] if read else "not read: not exactly 30 rigs",
                     "2. checks written after practice runs against checks from asking plainly": res["compare"][f"{top} against plain"]["says"] if read else "not read: not exactly 30 rigs"}
    (RUN / f"results-{group}.json").write_text(json.dumps(res, indent=1) + "\n")
    res["rule_both_ways_runs_a_rig"] = round(statistics.mean(r["runs_used"]["rule, a run both ways for every thing"] for r in rows), 1)
    (RUN / f"results-{group}.json").write_text(json.dumps(res, indent=1) + "\n")
    print(f"{group}: {res['rigs']} rigs, {res['things']} things, {res['steps']} steps")
    for n in names:
        p = res["markers"][n]
        print(f"{n:32} caught {p['caught']:5.0%} stopped sound {p['stopped_sound']:5.1%} balance {p['balance']:+.3f} checks {p['checks_a_rig']:4.1f} | as one c/m/fa/r {p['all_rigs_as_one']['catch_miss_false_alarm_right']} {p['all_rigs_as_one']['caught']:.0%} {p['all_rigs_as_one']['stopped_sound']:.1%}")
    for name, c in res["compare"].items():
        print(name, c)
    print("claims", res["claims"])
    print("check lines unread", res["check_lines_unread"], "try lines unread", res["try_lines_unread"])
