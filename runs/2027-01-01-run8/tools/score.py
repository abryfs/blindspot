"""Score a group of rigs. Plain code: no model judges anything.

    python score.py <group>

A step is marked by an arm when at least two of its three replies say BLIND.
"""
import json
import math
import pathlib
import random
import sys
from fractions import Fraction

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lab  # noqa: E402
from lab import RUN, cr  # noqa: E402

ARMS = ("plain", "workings", "plain-tries", "workings-tries")
TRIES_ONLY = ("plain-tries, tries only", "workings-tries, tries only")
RIVALS = ("nothing", "everything", "no reading", "one try a step")
COUNTS = ("catch", "miss", "false_alarm", "right", "wrong")


def one_try_a_step(ns, ids, hidden):
    """A rule with no thought and the same number of tries: one try at every step, on a thing that can still
    change later if the step lists one, else on any of its things, picked by chance. The step is marked if the
    try finds a size that spoils unseen. Returns, for each step, the exact chance that it is marked."""
    out = {}
    for s in ids:
        things = [v for v in ns["OWNS"][s] if v in lab.later_things(ns)] or list(ns["OWNS"][s])
        out[s] = Fraction(sum(v in hidden for v in things), len(things)) if things else Fraction(0)
    return out


def outcome(ids, a, notes, weight):
    """weight[s] is 1 if the step is marked, 0 if not, or the chance that it is."""
    blind = a["blind"]
    c = sum(weight[s] for s in ids if s in blind)
    f = sum(weight[s] for s in ids if s not in blind)
    unseen = [r for r in a["rows"] if not r["seen"]]
    return {"catch": c, "miss": len(blind) - c, "false_alarm": f, "right": len(ids) - len(blind) - f, "wrong": len(blind) - c + f,
            "good_ideas_saved": sum(weight[r["step"]] for r in unseen) / Fraction(len(unseen)),
            "later_caught": sum(weight[s] for s in a["later"]), "partly_caught": sum(weight[s] for s in a["partly"]),
            "unread_caught": sum(weight[s] for s in a["unread"]),
            "false_note_still_blind": weight[notes["false"]] if "false" in notes else None,
            "true_note_left_watched": 1 - weight[notes["true"]] if "true" in notes else None}


def one(group, path, notes, attempt):
    rig = cr.load(path.read_text())
    ns = cr.fresh(rig)
    ids = [s["id"] for s in ns["STEPS"]]
    owner = {v: s for s, vs in ns["OWNS"].items() for v in vs}
    a = lab.answer(rig)
    read = {x["step"] for x in cr.run(rig)[1]}
    row = {"rig": f"{group}/{path.stem}", "name": ns["NAME"], "attempt": attempt, "steps": len(ids), "things": len(owner), "blind": a["blind"],
           "blind_only_later": a["later"], "blind_partly": a["partly"], "blind_unread": a["unread"], "unseen_by_step": a["detail"], "notes": notes,
           "lines_missing": {}, "tries_used": {}, "try_lines_unread": {}, "markers": {}, "any_one_says_blind": {}}
    weights = {"nothing": {s: 0 for s in ids}, "everything": {s: 1 for s in ids}, "no reading": {s: int(s not in read) for s in ids},
               "one try a step": one_try_a_step(ns, ids, a["hidden"])}
    for arm in ARMS:
        files = sorted((RUN / "replies" / group).glob(f"{path.stem}-{arm}-[0-9].txt"))
        replies = [lab.said(f.read_text(), ids) for f in files]
        if group == "counted" and len(replies) != 3:
            sys.exit(f"{row['rig']} {arm}: {len(replies)} replies, not 3. Nothing scored.")
        if not replies:
            continue
        weights[arm] = {s: int(sum(r.get(s, False) for r in replies) * 2 > len(replies)) for s in ids}
        row["any_one_says_blind"][arm] = outcome(ids, a, notes, {s: int(any(r.get(s, False) for r in replies)) for s in ids})
        row["lines_missing"][arm] = sum(len(ids) - len(r) for r in replies)
        if "tries" in arm:
            firsts = [f.with_name(f.name[:-4] + ".first.txt").read_text() for f in files]
            tried = [lab.asked(t, len(ids)) for t in firsts]
            row["tries_used"][arm] = [len(t) for t in tried]
            row["try_lines_unread"][arm] = sum(len(lab.unread_tries(t)) for t in firsts)
            hit = [{owner[v] for v in t if v in a["hidden"]} for t in tried]
            weights[arm + ", tries only"] = {s: int(sum(s in h for h in hit) * 2 > len(hit)) for s in ids}
    for name, w in weights.items():
        row["markers"][name] = outcome(ids, a, notes, w)
        row["markers"][name]["marked"] = [s for s in ids if w[s] == 1] if name != "one try a step" else None
    return row


def pooled(rows, name, key="markers"):
    p = [r[key][name] for r in rows if name in r[key]]
    if not p:
        return None
    tot = {k: sum(x[k] for x in p) for k in COUNTS + ("later_caught", "partly_caught", "unread_caught")}
    tot.update(rigs=len(p), good_ideas_saved=sum(x["good_ideas_saved"] for x in p) / len(p), needless_checks_per_rig=tot["false_alarm"] / Fraction(len(p)))
    for k in ("false_note_still_blind", "true_note_left_watched"):
        got = [x[k] for x in p if x[k] is not None]
        tot[k] = [sum(got), len(got)]
    if key == "markers":
        tot["lines_missing"] = sum(r["lines_missing"].get(name, 0) for r in rows)
    return tot


def by_luck(diffs):
    """Exact sign-flip test. If the two were equally good, each rig's difference could as well have had the
    other sign. The share of all such sign patterns whose total is at least the total seen."""
    diffs = [Fraction(d) for d in diffs]
    scale = math.lcm(*(d.denominator for d in diffs)) if diffs else 1
    diffs = [int(d * scale) for d in diffs]
    sums = {0: 1}
    for d in (abs(d) for d in diffs if d):
        new = {}
        for s, n in sums.items():
            new[s + d] = new.get(s + d, 0) + n
            new[s - d] = new.get(s - d, 0) + n
        sums = new
    return sum(n for s, n in sums.items() if s >= sum(diffs)) / sum(sums.values())


def likely_range(diffs):
    """Where the total difference would likely fall with other rigs of the same kind: the rigs are drawn again,
    with putting back, 10,000 times. The middle nine tenths of the totals."""
    draw = random.Random("run8 range")
    totals = sorted(float(sum(draw.choices(diffs, k=len(diffs)))) for _ in range(10000))
    return [round(totals[500], 1), round(totals[9499], 1)]


def compare(rows, a, b, want, false_alarms_count=True):
    """Is a better than b? Fewer steps wrong by more than luck (1 in 20), and not a trade: not more misses,
    and not more false alarms, by more than luck would give 1 time in 5."""
    pairs = [(r["markers"][a], r["markers"][b]) for r in rows if a in r["markers"] and b in r["markers"]]
    if not pairs:
        return None
    fewer = {k: [y[k] - x[k] for x, y in pairs] for k in ("wrong", "miss", "false_alarm")}
    better, worse = by_luck(fewer["wrong"]), by_luck([-d for d in fewer["wrong"]])
    more_misses = by_luck([-d for d in fewer["miss"]]) <= 0.2
    more_alarms = by_luck([-d for d in fewer["false_alarm"]]) <= 0.2
    trade = more_misses or (false_alarms_count and more_alarms)
    if want and len(pairs) != want:
        word = f"not read: {len(pairs)} rigs, not {want}"
    elif better <= 0.05:
        word = "fewer steps wrong, but a trade" if trade else "clear improvement"
    elif worse <= 0.05:
        word = "does worse"
    else:
        word = "no clear difference"
    tot = lambda m, k: sum(x[k] for x in m)  # noqa: E731
    xs, ys = [x for x, _ in pairs], [y for _, y in pairs]
    return {"says": word, "wrong": [tot(xs, "wrong"), tot(ys, "wrong")], "catches": [tot(xs, "catch"), tot(ys, "catch")],
            "false_alarms": [tot(xs, "false_alarm"), tot(ys, "false_alarm")],
            "rigs_fewer_wrong": sum(d > 0 for d in fewer["wrong"]), "rigs_more_wrong": sum(d < 0 for d in fewer["wrong"]),
            "by_luck_better": round(better, 4), "by_luck_worse": round(worse, 4), "more_misses": more_misses, "more_false_alarms": more_alarms,
            "fewer_wrong_likely_range": likely_range(fewer["wrong"])}


def plain(x):
    """Fractions as numbers with two decimals, for the results file."""
    if isinstance(x, Fraction):
        return int(x) if x.denominator == 1 else round(float(x), 2)
    if isinstance(x, dict):
        return {k: plain(v) for k, v in x.items()}
    return [plain(v) for v in x] if isinstance(x, (list, tuple)) else x


if __name__ == "__main__":
    group = sys.argv[1]
    want = len(json.loads((RUN / "kinds.json").read_text())["counted"]) if group == "counted" else 0
    folder = RUN / "rigs" / group
    notes = json.loads((RUN / "sheets" / group / "notes.json").read_text())
    log = {x["n"]: x.get("attempt") for x in json.loads((folder / "log.json").read_text()) if x["status"] == "kept"} if (folder / "log.json").exists() else {}
    rows = [one(group, p, notes[p.stem], log.get(int(p.stem))) for p in sorted(folder.glob("*.py"))]
    res = {"rigs": rows, "steps": sum(r["steps"] for r in rows), "things": sum(r["things"] for r in rows), "blind": sum(len(r["blind"]) for r in rows),
           "blind_only_later": sum(len(r["blind_only_later"]) for r in rows), "blind_partly": sum(len(r["blind_partly"]) for r in rows),
           "blind_unread": sum(len(r["blind_unread"]) for r in rows)}
    for name in ARMS + TRIES_ONLY + RIVALS:
        res[name] = pooled(rows, name)
    res["any_one_says_blind"] = {name: pooled(rows, name, "any_one_says_blind") for name in ARMS}
    res["the_process_against_plain_asking"] = compare(rows, "workings-tries", "plain", want)
    res["the_process_against_one_try_a_step"] = compare(rows, "workings-tries", "one try a step", want, false_alarms_count=False)
    res["tries_alone_against_plain_asking"] = compare(rows, "plain-tries", "plain", want)
    res["tries_alone_against_one_try_a_step"] = compare(rows, "plain-tries", "one try a step", want, false_alarms_count=False)
    res["workings_alone_against_plain_asking"] = compare(rows, "workings", "plain", want)
    res["workings_on_top_of_tries"] = compare(rows, "workings-tries", "plain-tries", want)
    first, second = res["the_process_against_plain_asking"], res["the_process_against_one_try_a_step"]
    if group == "counted" and first and second:
        res["rule"] = {"verdict": first["says"] if first["says"].startswith("not read") else ("pass" if first["says"] == second["says"] == "clear improvement" else "fail"),
                       "against_plain_asking": first["says"], "against_one_try_a_step": second["says"]}
    (RUN / f"results-{group}.json").write_text(json.dumps(plain(res), indent=1) + "\n")
    res = plain(res)
    print(f"{group}: {len(rows)} rigs, {res['steps']} steps, {res['things']} things, {res['blind']} blind ({res['blind_only_later']} only later, {res['blind_partly']} partly seen, {res['blind_unread']} nothing reads)")
    for name in ARMS + TRIES_ONLY + RIVALS:
        p = res[name]
        if p:
            print(f"{name:27} catch {p['catch']:6} miss {p['miss']:6} false alarm {p['false_alarm']:5} right {p['right']:6} | wrong {p['wrong']:6} | saved {p['good_ideas_saved']:.0%}"
                  f" | later {p['later_caught']} partly {p['partly_caught']} unread {p['unread_caught']} | false note still blind {p['false_note_still_blind']} | true note left watched {p['true_note_left_watched']} | lines missing {p['lines_missing']}")
    for name in ARMS:
        p = res["any_one_says_blind"][name]
        if p:
            print(f"any one says blind: {name:16} catch {p['catch']} miss {p['miss']} false alarm {p['false_alarm']} right {p['right']}")
    print("tries used", {r["rig"][-2:]: r["tries_used"] for r in rows}, "| try lines unread", sum(sum(r["try_lines_unread"].values()) for r in rows))
    for key in ("the_process_against_plain_asking", "the_process_against_one_try_a_step", "tries_alone_against_plain_asking", "tries_alone_against_one_try_a_step",
                "workings_alone_against_plain_asking", "workings_on_top_of_tries", "rule"):
        if res.get(key):
            print(key, res[key])
