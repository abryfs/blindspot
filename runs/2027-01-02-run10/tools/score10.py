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
ANSWERS = ("flat", "opposite", "quarter", "moment", "small", "no charge")      # the first decides; the others are second readings, never the rule
FIELDS = ("catch", "miss", "false_alarm", "right", "caught", "stopped_sound", "balance", "checks")
STEPS_TRIED = tuple(m for m in lab10.SIZES if m >= 4) + (float("inf"),)      # the limits the search tries on each side of a check


def outcome(cs, checks, answer):
    if answer == "small":
        return lab10.outcome(cs, checks, "flat", lab10.SMALL)
    return lab10.outcome(cs, checks, "flat", charge=False) if answer == "no charge" else lab10.outcome(cs, checks, answer)


def mean_of(outs):
    return {f: statistics.mean(o[f] for o in outs) for f in FIELDS}


def strong_set(cs, n_steps, limit, can=lambda v, k: True):
    """A strong set of checks found by search, for comparison only. It is not proved to be the best set.
    It knows the answer, and sets a check only where can(thing, step number) allows one: it adds, one at a time, the one-sided check that raises the balance most, then tunes each
    check's two sides in turn. Needs numpy; nothing a claim rests on does."""
    import numpy as np
    runs = [(i, r) for i, c in enumerate(cs) for r in c["runs"] if not r["opposite"]]
    if not runs:
        return []
    cell = np.array([i for i, _ in runs])
    flat = np.array([r["flat"] for _, r in runs])
    n = len(cs)
    sp = np.bincount(cell[flat], minlength=n) > 0
    between = np.bincount(cell[np.array([lab10.kind(r, "flat") == "between" for _, r in runs])], minlength=n) > 0
    live = (np.bincount(cell, minlength=n) > 0) & ~between      # a case in between is left out, as in lab10.outcome
    n_sp, n_so = max(int(sp.sum()), 1), max(int((live & ~sp).sum()), 1)
    devs = {}
    for j, (_, r) in enumerate(runs):
        for key, off in r["dev"].items():
            if can(key[1], key[0]):
                devs.setdefault(key, np.zeros(len(runs)))[j] = off

    def balance(tripped):
        left = np.bincount(cell[flat & ~tripped], minlength=n)
        stopped = np.bincount(cell[tripped], minlength=n) > 0
        return int((sp & (left == 0)).sum()) / n_sp - int((stopped & live & ~sp).sum()) / n_so

    def mask(ch):
        d = devs.get((ch[1], ch[0]))
        return np.zeros(len(runs), bool) if d is None else (d < -ch[2] - lab10.EPS) | (d > ch[3] + lab10.EPS)

    def all_of(chs):
        out = np.zeros(len(runs), bool)
        for ch in chs:
            out |= mask(ch)
        return out

    inf, picked = float("inf"), []
    while True:
        now, best = all_of(picked), (balance(all_of(picked)), None)
        have = {(c[0], c[1]) for c in picked}
        for (k, v), d in devs.items():
            if (v, k) not in have and len(picked) >= limit:
                continue
            for t in STEPS_TRIED[:-1]:
                for ch, m in (((v, k, t, inf), d < -t - lab10.EPS), ((v, k, inf, t), d > t + lab10.EPS)):
                    b = balance(now | m)
                    if b > best[0] + 1e-12:
                        best = (b, ch)
        if best[1] is None:
            break
        v, k, lo, hi = best[1]
        old = [c for c in picked if (c[0], c[1]) == (v, k)]      # the other side of a check already picked is the same check
        picked = [c for c in picked if (c[0], c[1]) != (v, k)] + [(v, k, min([lo] + [c[2] for c in old]), min([hi] + [c[3] for c in old]))]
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
                     "lines_unread": {}, "runs_used": {}, "try_lines_unread": {}, "checks_given": {}, "checks_not_takeable": {}, "checks_past_budget": {}}
    sets["no checks"] = [[]]
    sets["rule, no practice runs"] = [lab10.rule_checks(rig, 0, RULE)[0]]
    for arm, factor in ARMS.items():
        sets[arm], unread, late, over = [], 0, 0, 0
        for r in range(1, REPLIES + 1):
            f = RUN / "replies" / group / f"{path.stem}-{arm}-{r}.txt"
            if not f.exists():
                raise SystemExit(f"{f.name} is missing: the group is not complete")
            checks, bad, after = lab10.said(f.read_text(), rig)
            sets[arm].append(checks)
            unread += len(bad)
            late += len(after)
            over += lab10.past_budget(f.read_text(), rig)
            if factor:
                first = (RUN / "replies" / group / f"{path.stem}-{arm}-{r}.first.txt").read_text()
                out["runs_used"].setdefault(arm, []).append(len(json.loads((RUN / "replies" / group / f"{path.stem}-{arm}-{r}.tries.json").read_text())))
                out["try_lines_unread"][arm] = out["try_lines_unread"].get(arm, 0) + len(lab9.unread_tries(first))
        out["lines_unread"][arm] = unread
        out["checks_not_takeable"][arm] = late
        out["checks_past_budget"][arm] = over
        out["checks_given"][arm] = [[list(c) for c in s] for s in sets[arm]]
        sets[arm + ", first reply alone"] = sets[arm][:1]
        if factor:
            sets[f"rule with {arm}'s runs"] = [lab10.rule_checks(rig, round(factor * n_steps), RULE)[0]]
        # Two readings of where an arm's score comes from. Neither is a marker a claim rests on.
        sets[arm + ", every check moved to the last step it can be taken"] = [[(v, lab10.window(ns, v), lo, hi) for v, _, lo, hi in s] for s in sets[arm]]
        sets[arm + ", its things with the rule's limits"] = [[(v, k, RULE["allow"], RULE["allow"]) for v, k, _, _ in s] for s in sets[arm]]
    every, out["runs_used"]["rule, a run both ways for every thing"] = lab10.rule_checks(rig, 0, RULE, both_ways=True)
    sets["rule, a run both ways for every thing"] = [every]
    sets["strong set found by search"] = [strong_set(cs, n_steps, limit, lambda v, k: k <= lab10.window(ns, v))]
    for answer in ANSWERS:
        out["markers" if answer == "flat" else "markers_" + answer.replace(" ", "_")] = {name: mean_of([outcome(cs, s, answer) for s in ss]) for name, ss in sets.items()}
    out["checks_of"] = {name: [[list(c) for c in s] for s in ss] for name, ss in sets.items() if name.startswith(("rule", "strong"))}
    return out


def by_luck(diffs):
    return float(score8.by_luck([Fraction(round(d * 1000), 1000) for d in diffs]))


def likely_range(diffs, draws=10000):
    rnd = random.Random("run10 range")
    means = sorted(statistics.mean(rnd.choices(diffs, k=len(diffs))) for _ in range(draws))
    return [round(means[int(0.05 * draws)], 3), round(means[int(0.95 * draws)], 3)]


def compare(rows, a, b, where="markers"):
    """Is a better than b? The balance decides: the share of spoiled runs caught, less the share of sound runs
    stopped. The two shares are shown beside it and do not decide. If a is worse on one of them by more than luck,
    the note says so."""
    d = {key: [r[where][a][key] - r[where][b][key] for r in rows] for key in ("balance", "caught", "stopped_sound")}
    better, worse = by_luck(d["balance"]), by_luck([-x for x in d["balance"]])
    says = "clear improvement" if better <= 0.05 else "does worse" if worse <= 0.05 else "no clear difference"
    notes = (["catches less"] if by_luck([-x for x in d["caught"]]) <= 0.05 else []) + (["stops more sound runs"] if by_luck(d["stopped_sound"]) <= 0.05 else [])
    mean = lambda key, x: round(statistics.mean(r[where][x][key] for r in rows), 3)
    top3 = sorted(d["balance"])[:-3]      # the same test with the three rigs that help a most left out
    return {"says": says, "note": ", ".join(notes), "balance": [mean("balance", a), mean("balance", b)], "caught": [mean("caught", a), mean("caught", b)],
            "stopped_sound": [mean("stopped_sound", a), mean("stopped_sound", b)],
            "rigs_higher": sum(x > 0.0005 for x in d["balance"]), "rigs_lower": sum(x < -0.0005 for x in d["balance"]),
            "by_luck_better": round(better, 4), "by_luck_better_without_best_three_rigs": round(by_luck(top3), 4) if len(top3) > 2 else None,
            "gain_rough_range": likely_range(d["balance"])}


def claim_words(main, other, both):
    """A claim's wording. Claim 1 (both) is read under two answer keys said beforehand, and holds only if it is a
    clear improvement under both. If the two keys give different wordings or notes, both are printed."""
    note = lambda c: " (note: " + c["note"] + ")" if c["note"] else ""
    if not both or (main["says"] == other["says"] and main["note"] == other["note"]):
        return main["says"] + note(main)
    out = f"{main['says']}{note(main)} if a result below no treatment is left out; {other['says']}{note(other)} if it counts as flat."
    if "clear improvement" in (main["says"], other["says"]) and main["says"] != other["says"]:
        out += " The claim does not hold: it must be a clear improvement under both."
    return out


def pooled(rows, name, where="markers"):
    ms = [r[where][name] for r in rows]
    tot = {f: sum(x[f] for x in ms) for f in ("catch", "miss", "false_alarm", "right")}
    return {"sound_stopped_for_each_spoiled_caught": round(tot["false_alarm"] / tot["catch"], 2) if tot["catch"] else None,
            "caught": round(statistics.mean(x["caught"] for x in ms), 3), "stopped_sound": round(statistics.mean(x["stopped_sound"] for x in ms), 3),
            "balance": round(statistics.mean(x["balance"] for x in ms), 3), "checks_a_rig": round(statistics.mean(x["checks"] for x in ms), 2),
            "all_rigs_as_one": {"catch_miss_false_alarm_right": [round(tot[f], 1) for f in ("catch", "miss", "false_alarm", "right")],
                                "caught": round(tot["catch"] / max(tot["catch"] + tot["miss"], 1e-9), 3),
                                "stopped_sound": round(tot["false_alarm"] / max(tot["false_alarm"] + tot["right"], 1e-9), 3)}}


if __name__ == "__main__":
    group = sys.argv[1]
    paths = sorted((RUN / "rigs" / group).glob("*.py"))
    need = [RUN / "replies" / group / f"{p.stem}-{arm}-{r}{end}" for p in paths for arm, factor in ARMS.items() for r in range(1, REPLIES + 1)
            for end in ((".txt", ".first.txt", ".tries.json") if factor else (".txt",))]
    gone = [f.name for f in need if not f.exists() or not f.read_text().strip()]
    if gone or not paths:
        sys.exit(f"nothing scored: {len(gone)} files missing or empty, {len(paths)} rigs. First: {gone[:3]}")
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 4) as pool:
        rows = pool.map(one, [(p, group) for p in paths])
    names = list(rows[0]["markers"])
    res = {"rigs": len(rows), "things": sum(r["things"] for r in rows), "steps": sum(r["steps"] for r in rows),
           "markers": {n: pooled(rows, n) for n in names},
           **{"markers_" + x.replace(" ", "_"): {n: pooled(rows, n, "markers_" + x.replace(" ", "_")) for n in names} for x in ANSWERS[1:]},
           "check_lines_unread": {a: sum(r["lines_unread"][a] for r in rows) for a in ARMS},
           "checks_not_takeable": {a: sum(r["checks_not_takeable"][a] for r in rows) for a in ARMS},
           "checks_past_budget": {a: sum(r["checks_past_budget"][a] for r in rows) for a in ARMS},
           "try_lines_unread": {a: sum(r["try_lines_unread"].get(a, 0) for r in rows) for a in ARMS if ARMS[a]}, "compare": {}, "per_rig": rows}
    top = RULE["process"]
    pairs = [(top, f"rule with {top}'s runs"), (top, "plain"), ("plain", f"rule with {top}'s runs"), ("plain", "rule, no practice runs"),
             (top, "rule, a run both ways for every thing"),
             (top + ", its things with the rule's limits", f"rule with {top}'s runs"), (top, top + ", every check moved to the last step it can be taken"),
             (top + ", first reply alone", f"rule with {top}'s runs"), (top + ", first reply alone", "plain, first reply alone")]
    for a, b in pairs:
        res["compare"][f"{a} against {b}"] = compare(rows, a, b)
    for answer in ANSWERS[1:]:
        for a, b in pairs[:2]:
            res["compare"][f"{a} against {b}, answer '{answer}'"] = compare(rows, a, b, "markers_" + answer.replace(" ", "_"))
    def claim(a, b, both):
        if len(rows) != 30:
            return "not read: not exactly 30 rigs"
        return claim_words(res["compare"][f"{a} against {b}"], res["compare"][f"{a} against {b}, answer 'opposite'"], both)

    res["claims"] = {"1. checks written after practice runs against the rule with the same practice runs": claim(top, f"rule with {top}'s runs", True),
                     "2. checks written after practice runs against checks from asking plainly": claim(top, "plain", False)}
    res["rule_both_ways_runs_a_rig"] = round(statistics.mean(r["runs_used"]["rule, a run both ways for every thing"] for r in rows), 1)
    (RUN / f"results-{group}.json").write_text(json.dumps(res, indent=1) + "\n")
    print(f"{group}: {res['rigs']} rigs, {res['things']} things, {res['steps']} steps")
    for n in names:
        p = res["markers"][n]
        print(f"{n:32} caught {p['caught']:5.0%} stopped sound {p['stopped_sound']:5.1%} balance {p['balance']:+.3f} checks {p['checks_a_rig']:4.1f} | as one c/m/fa/r {p['all_rigs_as_one']['catch_miss_false_alarm_right']} {p['all_rigs_as_one']['caught']:.0%} {p['all_rigs_as_one']['stopped_sound']:.1%} sound stopped for each caught {p['sound_stopped_for_each_spoiled_caught']}")
    for name, c in res["compare"].items():
        print(name, c)
    print("claims", res["claims"])
    print("check lines unread", res["check_lines_unread"], "not takeable", res["checks_not_takeable"], "past the budget", res["checks_past_budget"], "try lines unread", res["try_lines_unread"])
