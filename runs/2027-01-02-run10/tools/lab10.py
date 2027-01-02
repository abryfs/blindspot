"""What the tenth run adds to the machine: checks, and the two flats.
No model takes part in anything in this file. The ninth run's machine is used as it was."""
import math
import pathlib
import re
import sys

RUN = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RUN.parent / "2027-01-02-run9" / "tools"))
import lab9  # noqa: E402
from lab9 import cr, moments, lab8  # noqa: E402

SIZES = lab9.GRID[::5]     # 81 sizes from 1 to 100 times the small error, evenly spread on a log scale
QUARTER = 0.25             # the second answer: a run counts as spoiled once a quarter of the effect is lost
EPS = 1e-9


def traced(rig, fault=None, lim=None):
    """One run, and what every thing really was at each step, at the moment that step's readings are taken."""
    ns, snaps = cr.fresh(rig), []
    for s in ns["STEPS"]:
        def both(w, d, look, inner=ns.get("check_" + s["id"])):
            snaps.append(dict(w))
            if inner:
                inner(w, d, look)
        ns["check_" + s["id"]] = both
    res, looks, _ = cr.run(rig, fault, ns=ns, limits=lim)
    return res, looks, snaps


def cases(rig):
    """Every fault the rig's own readings do not show.

    A case is one thing, one direction, one size. The fault can come in at several moments. A moment at which some
    reading of the rig goes out of range is dropped: the rig shows that one by itself. What is left is kept as runs:
    was the result flat, how much of the effect was lost, and how far every thing was from its normal value at each
    step, in small errors. Runs that are the same in all of this are kept once, with a count.
    A case with no run left is not a case: it cannot happen, or the rig always shows it."""
    ns = cr.fresh(rig)
    clean, zero = lab9.ends(rig)
    base = traced(rig)[2]
    typ, out = ns["TYPICAL"], []
    for v in ns["start"]()[0]:
        own, later = moments(ns, v)
        for sign in (1, -1):
            for m in SIZES:
                runs, possible = {}, 0
                for moment in own + later:
                    try:
                        res, looks, snaps = traced(rig, (v, moment, sign * m * typ[v]), lab9.limits(ns, v))
                    except TimeoutError:
                        raise
                    except Exception:
                        continue
                    possible += 1
                    if not all(x["ok"] for x in looks):
                        continue
                    dev = tuple(sorted(((k, t), (a[t] - b[t]) / typ[t]) for k, (a, b) in enumerate(zip(snaps, base), 1)
                                       for t in a if a[t] != b[t]))
                    loss = min(1.0, max(0.0, (clean - res) / (clean - zero)))
                    key = (res < ns["FLAT"], loss, dev)
                    runs[key] = runs.get(key, 0) + 1
                out.append({"thing": v, "sign": sign, "size": m, "possible": possible,
                            "runs": [{"flat": f, "loss": loss, "dev": dict(dev), "n": n} for (f, loss, dev), n in runs.items()]})
    return out


def trips(check, run):
    """A check is (thing, step number, small errors allowed below, small errors allowed above)."""
    off = run["dev"].get((check[1], check[0]), 0.0)
    return off < -check[2] - EPS or off > check[3] + EPS


def spoiled(run, answer):
    return run["loss"] >= QUARTER if answer == "quarter" else run["flat"]


def outcome(cs, checks, answer="flat"):
    """The four outcomes for one rig and one set of checks.

    A flat result comes back with every reading of the rig in range. With the checks added:
      catch        a spoiled run that a check stops.      miss    a spoiled run no check stops.
      false alarm  a sound run that a check stops.         right   a sound run no check stops.
    A case counts as spoiled if the fault spoils the run at some moment. It is caught only if a check stops it at
    every moment at which it spoils. A sound case is a false alarm if a check stops it at any moment.
    With answer 'moment', every moment is a case of its own, and the moments of one case share its weight.
    With answer 'quarter', spoiled means a quarter of the effect lost, in place of a result read as flat."""
    c = {"catch": 0.0, "miss": 0.0, "false_alarm": 0.0, "right": 0.0}
    for case in cs:
        runs = case["runs"]
        if not runs:
            continue
        if answer == "moment":
            total = sum(r["n"] for r in runs)
            for r in runs:
                hit = any(trips(ch, r) for ch in checks)
                c[("catch" if hit else "miss") if r["flat"] else ("false_alarm" if hit else "right")] += r["n"] / total
            continue
        bad = [r for r in runs if spoiled(r, answer)]
        if bad:
            c["catch" if all(any(trips(ch, r) for ch in checks) for r in bad) else "miss"] += 1
        else:
            c["false_alarm" if any(trips(ch, r) for r in runs for ch in checks) else "right"] += 1
    sp, so = c["catch"] + c["miss"], c["false_alarm"] + c["right"]
    c["caught"] = c["catch"] / sp if sp else 0.0
    c["stopped_sound"] = c["false_alarm"] / so if so else 0.0
    c["balance"] = c["caught"] - c["stopped_sound"]
    c["checks"] = len(checks)
    return c


def key(rig, cs=None):
    """What is fixed about one rig before the mapper is asked: for each thing, how many of its cases the rig shows by
    itself, how many spoil the run in silence, how many are sound, and the smallest size that spoils in each direction."""
    ns = cr.fresh(rig)
    cs = cases(rig) if cs is None else cs
    owner = {v: s for s, vs in ns["OWNS"].items() for v in vs}
    things = {v: {"cannot": 0, "shown": 0, "spoiled": 0, "sound": 0, "spoils_from": {"up": None, "down": None}} for v in ns["start"]()[0]}
    for case in cs:
        t = things[case["thing"]]
        kind = "cannot" if not case["possible"] else "shown" if not case["runs"] else "spoiled" if any(r["flat"] for r in case["runs"]) else "sound"
        t[kind] += 1
        way = "up" if case["sign"] > 0 else "down"
        if kind == "spoiled" and (t["spoils_from"][way] is None or case["size"] < t["spoils_from"][way]):
            t["spoils_from"][way] = case["size"]
    return {"name": ns["NAME"], "steps": [s["id"] for s in ns["STEPS"]], "owner": owner, "later": lab8.later_things(ns), "things": things,
            "spoiled": sum(t["spoiled"] for t in things.values()), "sound": sum(t["sound"] for t in things.values())}


def budget(rig):
    """The most checks a marker may add: one for each step of the rig."""
    return len(cr.fresh(rig)["STEPS"])


def sheet(rig):
    """The ninth run's sheet, with no lab note."""
    return lab9.sheet(rig)


CHECKISH = re.compile(r"^[\W_]*(?:\d+[\W_]+)?CHECK\b", re.I)
AMOUNT = re.compile(r"^(\d+(?:\.\d+)?)(?:\s*(?:x|times|small errors?))?$", re.I)


def read_check(line, things, steps):
    """One CHECK line as (thing, step number, below, above), or None if it cannot be read for certain.
    Each amount is one plain number, or the word 'any' for no limit on that side."""
    line = line.replace("\\_", "_").strip()
    if not CHECKISH.match(line):
        return None
    fields = [f.strip(" \t*`") for f in line[line.upper().index("CHECK"):].split("|")]
    if len(fields) < 5 or fields[1] not in things or fields[2].lower() not in steps:
        return None
    sides = []
    for f in fields[3:5]:
        m = AMOUNT.match(f)
        if f.lower() == "any":
            sides.append(math.inf)
        elif m:
            sides.append(float(m.group(1)))
        else:
            return None
    return fields[1], steps.index(fields[2].lower()) + 1, sides[0], sides[1]


def said(reply, rig):
    """The checks a reply gives, in order, up to the budget; and the CHECK lines that could not be read."""
    ns = cr.fresh(rig)
    things, steps = set(ns["start"]()[0]), [s["id"].lower() for s in ns["STEPS"]]
    lines = [x for x in reply.splitlines() if CHECKISH.match(x.replace("\\_", "_").strip()) and not re.search(r"name of the thing", x, re.I)]
    got = [read_check(x, things, steps) for x in lines]
    return [g for g in got if g][:budget(rig)], [x for x, g in zip(lines, got) if not g]


def order(rig):
    """The order in which a rule with no model takes the things: one thing a step in turn, in the order of the sheet,
    a thing that cannot change later first."""
    ns = cr.fresh(rig)
    late = lab8.later_things(ns)
    per = [sorted(ns["OWNS"][s["id"]], key=lambda v: v in late) for s in ns["STEPS"]]
    return [p[d] for d in range(max(map(len, per))) for p in per if len(p) > d]


def rule_checks(rig, runs_allowed, rule, both_ways=False):
    """The rival with no model. Every check it adds is at the last step.

    With practice runs: it takes the things in order and gives each one run, too low, at the largest size the sheet
    allows (100 small errors, or as far as the thing's limit if that is nearer); if the thing cannot go even one
    small error lower, too high. A thing whose run came back flat with every reading in range gets
    a check, which allows a fixed number of small errors on both sides. When the runs or the things are used up and
    checks are left over, things it had no run for get them, in order. With no practice runs it checks the first
    things in order.

    With both_ways, for comparison only: every thing gets a run in each direction, however many runs that takes.
    A check then limits only the side, or sides, on which the run came back flat in silence."""
    ns = cr.fresh(rig)
    clean, zero = lab9.ends(rig)
    usual, last = lab9.normal(rig), len(ns["STEPS"])
    flagged, tried, used = {}, set(), 0
    for v in order(rig):
        if used >= runs_allowed and not both_ways:
            break
        own, later = moments(ns, v)
        for sign in (-1, 1):
            low, high = lab9.limits(ns, v)
            room = ((usual[v] - low) if sign < 0 else (high - usual[v])) / ns["TYPICAL"][v]
            size = min(rule["size"], room * (1 - 1e-9))
            if size < 1:
                continue
            amount = sign * size * ns["TYPICAL"][v]
            rs = lab9.runs(rig, v, amount, own + later, clean, zero, lab9.limits(ns, v))
            if rs:
                used += 1
                tried.add(v)
                if any(not r[1] and r[2] < ns["FLAT"] for r in rs):
                    flagged.setdefault(v, set()).add(sign)
                if not both_ways:
                    break
    a = rule["allow"]
    if both_ways:
        return [(v, last, a if -1 in flagged[v] else math.inf, a if 1 in flagged[v] else math.inf) for v in list(flagged)[:budget(rig)]], used
    picks = (list(flagged) + [v for v in order(rig) if v not in tried])[:budget(rig)]
    return [(v, last, a, a) for v in picks], used
