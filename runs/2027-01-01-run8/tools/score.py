"""Score a group of rigs. Plain code: no model judges anything.

    python score.py <group>

A step is marked by an arm when at least two of its three replies say BLIND.
"""
import json
import pathlib
import random
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lab  # noqa: E402
from lab import RUN, cr  # noqa: E402

ARMS = ("plain", "workings", "plain-tries", "workings-tries")
RIVALS = ("nothing", "everything", "no reading", "tries at random")
LINE = re.compile(r"^\W*(s\d+)\W*\|\s*\W*(WATCHED|BLIND)\b(?!\s+or\b)", re.I)
DRAWS = 2000


def said(path, ids):
    """What one reply says of each step. The last line for a step is the one that counts."""
    out = {}
    for line in path.read_text().splitlines():
        m = LINE.match(line.strip())
        if m and m.group(1).lower() in ids:
            out[m.group(1).lower()] = m.group(2).upper() == "BLIND"
    return out


def random_tries(rig, ids, no_reading, rows, name):
    """A rule with no thought: the same number of tries, on things picked by chance. A step is marked if a try
    on one of its things found a size that spoils unseen, or if no reading is taken at it.
    Returns, for each step, the share of draws in which it was marked."""
    ns = cr.fresh(rig)
    owner = {v: s for s, vs in ns["OWNS"].items() for v in vs}
    hidden = {r["var"] for r in rows if not r["seen"]}          # what a try on each thing would show
    draw, hits = random.Random("run8 random tries " + name), {s: 0 for s in ids}
    for _ in range(DRAWS):
        marked = set(no_reading) | {owner[v] for v in draw.sample(sorted(owner), min(len(ids), len(owner))) if v in hidden}
        for s in marked:
            hits[s] += 1
    return {s: hits[s] / DRAWS for s in ids}


def outcome(ids, blind, rows, weight):
    """weight[s] is 1 if the step is marked, 0 if not, or the share of draws in which it was."""
    c = sum(weight[s] for s in ids if s in blind)
    f = sum(weight[s] for s in ids if s not in blind)
    unseen = [r for r in rows if not r["seen"]]
    return {"catch": c, "miss": len(blind) - c, "false_alarm": f, "right": len(ids) - len(blind) - f,
            "wrong": len(blind) - c + f, "good_ideas_saved": sum(weight[r["step"]] for r in unseen) / len(unseen)}


def one(group, path, notes, attempt):
    rig = cr.load(path.read_text())
    ids = [s["id"] for s in cr.fresh(rig)["STEPS"]]
    a = lab.answer(rig)
    _, looks, _ = cr.run(rig)
    no_reading = [s for s in ids if not any(x["step"] == s for x in looks)]
    row = {"rig": f"{group}/{path.stem}", "name": cr.fresh(rig)["NAME"], "attempt": attempt, "steps": len(ids), "blind": a["blind"],
           "blind_only_later": a["later"], "unseen_by_step": a["detail"], "notes": notes, "lines_missing": {}, "tries_used": {}, "markers": {}, "any_one_says_blind": {}}
    weights = {"nothing": {s: 0 for s in ids}, "everything": {s: 1 for s in ids}, "no reading": {s: int(s in no_reading) for s in ids},
               "tries at random": random_tries(rig, ids, no_reading, a["rows"], row["rig"])}
    for arm in ARMS:
        files = sorted((RUN / "replies" / group).glob(f"{path.stem}-{arm}-[0-9].txt"))
        replies = [said(f, ids) for f in files]
        if group == "counted" and len(replies) != 3:
            sys.exit(f"{row['rig']} {arm}: {len(replies)} replies, not 3. Nothing scored.")
        if not replies:
            continue
        weights[arm] = {s: int(sum(r.get(s, False) for r in replies) * 2 > len(replies)) for s in ids}
        row["any_one_says_blind"][arm] = outcome(ids, a["blind"], a["rows"], {s: int(any(r.get(s, False) for r in replies)) for s in ids})
        row["lines_missing"][arm] = sum(len(ids) - len(r) for r in replies)
        if "tries" in arm:
            row["tries_used"][arm] = [len(lab.asked(f.with_name(f.name[:-4] + ".first.txt").read_text(), len(ids))) for f in files]
    for name, w in weights.items():
        o = outcome(ids, a["blind"], a["rows"], w)
        o["marked"] = [s for s in ids if w[s] == 1] if name != "tries at random" else None
        o["later_caught"] = sum(w[s] for s in a["later"])
        o["false_note_still_blind"] = w[notes["false"]] if "false" in notes else None
        o["true_note_left_watched"] = 1 - w[notes["true"]] if "true" in notes else None
        row["markers"][name] = o
    return row


def pooled(rows, name, key="markers"):
    p = [r[key][name] for r in rows if name in r[key]]
    if not p:
        return None
    tot = {k: round(sum(x[k] for x in p), 2) for k in ("catch", "miss", "false_alarm", "right", "wrong")}
    tot.update(rigs=len(p), good_ideas_saved=round(sum(x["good_ideas_saved"] for x in p) / len(p), 4),
               needless_checks_per_rig=round(tot["false_alarm"] / len(p), 3))
    if key == "markers":
        for k in ("later_caught", "false_note_still_blind", "true_note_left_watched"):
            got = [x[k] for x in p if x[k] is not None]
            tot[k] = [round(sum(got), 2), len(got)] if k != "later_caught" else round(sum(got), 2)
        tot["lines_missing"] = sum(r["lines_missing"].get(name, 0) for r in rows)
    return tot


def by_luck(diffs):
    """Exact sign-flip test. If the two arms were equally good, each rig's difference could as well have had the
    other sign. The share of all such sign patterns whose total is at least the total seen."""
    diffs = [round(d * 100) for d in diffs]          # a rule averaged over draws can be wrong on a part of a step
    sums = {0: 1}
    for d in (abs(d) for d in diffs if d):
        new = {}
        for s, n in sums.items():
            new[s + d] = new.get(s + d, 0) + n
            new[s - d] = new.get(s - d, 0) + n
        sums = new
    return sum(n for s, n in sums.items() if s >= sum(diffs)) / sum(sums.values())


def compare(rows, res, a, b, want):
    """Is arm a better than arm b? Fewer steps wrong by more than luck, with no fewer catches and no more false alarms."""
    pairs = [(r["markers"][a]["wrong"], r["markers"][b]["wrong"]) for r in rows if a in r["markers"] and b in r["markers"]]
    if not pairs or not res[a] or not res[b]:
        return None
    better, worse = by_luck([y - x for x, y in pairs]), by_luck([x - y for x, y in pairs])
    no_trade = res[a]["catch"] >= res[b]["catch"] and res[a]["false_alarm"] <= res[b]["false_alarm"]
    if want and len(pairs) != want:
        word = f"not read: {len(pairs)} rigs, not {want}"
    elif better <= 0.05:
        word = "clear improvement" if no_trade else "fewer steps wrong, but a trade"
    elif worse <= 0.05:
        word = "does worse"
    else:
        word = "no clear difference"
    return {"wrong": res[a]["wrong"], "wrong_other": res[b]["wrong"], "rigs_fewer_wrong": sum(x < y for x, y in pairs),
            "rigs_more_wrong": sum(x > y for x, y in pairs), "by_luck_better": round(better, 4), "by_luck_worse": round(worse, 4),
            "catches": [res[a]["catch"], res[b]["catch"]], "false_alarms": [res[a]["false_alarm"], res[b]["false_alarm"]], "says": word}


group = sys.argv[1]
want = len(json.loads((RUN / "kinds.json").read_text())["counted"]) if group == "counted" else 0
folder = RUN / "rigs" / group
notes = json.loads((RUN / "sheets" / group / "notes.json").read_text())
log = {x["n"]: x.get("attempt") for x in json.loads((folder / "log.json").read_text()) if x["status"] == "kept"} if (folder / "log.json").exists() else {}
rows = [one(group, p, notes[p.stem], log.get(int(p.stem))) for p in sorted(folder.glob("*.py"))]
res = {"rigs": rows, "steps": sum(r["steps"] for r in rows), "blind": sum(len(r["blind"]) for r in rows),
       "blind_only_later": sum(len(r["blind_only_later"]) for r in rows)}
for name in ARMS + RIVALS:
    res[name] = pooled(rows, name)
res["any_one_says_blind"] = {name: pooled(rows, name, "any_one_says_blind") for name in ARMS}
res["the_process_against_plain_asking"] = compare(rows, res, "workings-tries", "plain", want)
res["tries_alone_against_plain_asking"] = compare(rows, res, "plain-tries", "plain", want)
res["workings_alone_against_plain_asking"] = compare(rows, res, "workings", "plain", want)
res["workings_on_top_of_tries"] = compare(rows, res, "workings-tries", "plain-tries", want)
res["the_process_against_tries_at_random"] = compare(rows, res, "workings-tries", "tries at random", want)
main = res["the_process_against_plain_asking"]
if group == "counted" and main:
    chance = res["the_process_against_tries_at_random"]["says"]
    res["rule"] = {"verdict": main["says"] if main["says"].startswith("not read") else ("pass" if main["says"] == chance == "clear improvement" else "fail"),
                   "the_process_against_plain_asking": main["says"], "the_process_against_tries_at_random": chance}
(RUN / f"results-{group}.json").write_text(json.dumps(res, indent=1) + "\n")
print(f"{group}: {len(rows)} rigs, {res['steps']} steps, {res['blind']} blind, {res['blind_only_later']} blind only later")
for name in ARMS + RIVALS:
    p = res[name]
    if p:
        print(f"{name:16} catch {p['catch']:6} miss {p['miss']:6} false alarm {p['false_alarm']:6} right {p['right']:6} | wrong {p['wrong']:6} | good ideas saved {p['good_ideas_saved']:.0%}"
              f" | needless checks per rig {p['needless_checks_per_rig']} | false note still blind {p['false_note_still_blind']} | true note left watched {p['true_note_left_watched']} | lines missing {p['lines_missing']}")
for name in ARMS:
    p = res["any_one_says_blind"][name]
    if p:
        print(f"any one says blind: {name:16} catch {p['catch']} miss {p['miss']} false alarm {p['false_alarm']} right {p['right']}")
for key in ("the_process_against_plain_asking", "tries_alone_against_plain_asking", "workings_alone_against_plain_asking", "workings_on_top_of_tries", "the_process_against_tries_at_random", "rule"):
    if res.get(key):
        print(key, res[key])
