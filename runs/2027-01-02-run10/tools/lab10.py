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
QUARTER = 0.25             # a run that has lost less than a quarter of the effect is sound
SMALL = 30                 # a second reading counts only sizes up to 30 small errors
EPS = 1e-9


def traced(rig, fault=None, lim=None):
    """One run, and what every thing really was at each step, at the moment that step's readings are taken."""
    ns, snaps, inside = cr.fresh(rig), [], []
    for s in ns["STEPS"]:
        def both(w, d, look, inner=ns.get("check_" + s["id"])):
            if not inside:      # a rig's own check may call another step's check to take a reading again: not a new step
                snaps.append(dict(w))
            inside.append(1)
            try:
                if inner:
                    inner(w, d, look)
            finally:
                inside.pop()
        ns["check_" + s["id"]] = both
    res, looks, _ = cr.run(rig, fault, ns=ns, limits=lim)
    if len(snaps) != len(ns["STEPS"]):
        raise RuntimeError("the trace does not hold one snapshot for each step")
    return res, looks, snaps


def cases(rig):
    """Every fault the rig's own readings do not show.

    A case is one thing, one direction, one size. The fault can come in at several moments. A moment at which some
    reading of the rig goes out of range is dropped: the rig shows that one by itself. A fault set before a step
    whose own work then sets the thing afresh never took hold, and is not a run at all. What is left is kept as
    runs: was the result flat, did it read as the opposite of the effect (below a no-effect result by more than a
    quarter of the effect), how much of the effect was lost, and how far every thing was from its normal value at
    each step, in small errors. Runs that are the same in all of this are kept once, with a count.
    A case with no run left is not a case: it cannot happen, or the rig always shows it."""
    ns = cr.fresh(rig)
    clean, zero = lab9.ends(rig)
    _, base_looks, base = traced(rig)
    seen = [x["value"] for x in base_looks]
    owner = {v: k for k, s in enumerate(ns["STEPS"], 1) for v in ns["OWNS"][s["id"]]}
    typ, out = ns["TYPICAL"], []
    for v in ns["start"]()[0]:
        own, later = moments(ns, v)
        for sign in (1, -1):
            for m in SIZES:
                runs, possible = {}, 0
                for moment in own + later:
                    try:
                        res, looks, snaps = traced(rig, (v, moment, sign * m * typ[v]), lab9.limits(ns, v))
                    except (TimeoutError, RuntimeError):
                        raise
                    except Exception:
                        continue
                    dev = tuple(sorted(((k, t), float((a[t] - b[t]) / typ[t])) for k, (a, b) in enumerate(zip(snaps, base), 1)
                                       for t in a if a[t] != b[t]))
                    if res == clean and [x["value"] for x in looks] == seen and not any(k >= owner[v] for (k, _), _ in dev):
                        continue      # wiped out by the step's own work: the fault never took hold
                    possible += 1
                    if not all(x["ok"] for x in looks):
                        continue
                    lost = (clean - res) / (clean - zero)
                    key = (res < ns["FLAT"], lost > 1 + QUARTER, min(1.0, max(0.0, lost)), dev)
                    runs[key] = runs.get(key, 0) + 1
                out.append({"thing": v, "sign": sign, "size": m, "possible": possible,
                            "runs": [{"flat": f, "opposite": opp, "loss": loss, "dev": dict(dev), "n": n} for (f, opp, loss, dev), n in runs.items()]})
    return out


def trips(check, run):
    """A check is (thing, step number, small errors allowed below, small errors allowed above)."""
    off = run["dev"].get((check[1], check[0]), 0.0)
    return off < -check[2] - EPS or off > check[3] + EPS


def kind(run, answer):
    """One run as spoiled, sound, between the two, or opposite.
    Spoiled: a real effect reads flat. Sound: less than a quarter of the effect is lost. Between: the result still
    reads as an effect but a quarter or more of it is gone; stopping such a run is neither a catch nor a false alarm.
    Opposite: the result reads below what no treatment at all gives. The lab sees that something is off, so it is
    not a flat result and is not counted. With answer 'opposite' it is counted as flat all the same.
    With answer 'quarter' there is no between: a quarter or more lost counts as spoiled."""
    if run["opposite"]:
        return "spoiled" if answer == "opposite" else "opposite"
    if run["flat"] or (answer == "quarter" and run["loss"] >= QUARTER):
        return "spoiled"
    return "sound" if run["loss"] < QUARTER else "between"


def wobble(checks):
    """The share of ordinary runs a set of checks stops. In an ordinary run every thing is a little off: about one
    small error, as often up as down, spread as a normal curve. A check that allows 2 small errors each side stops
    about 1 ordinary run in 20; one that allows 3, about 1 in 400."""
    sides = {}      # one thing wobbles once, however many checks are set on it: its tightest limit on each side counts
    for v, _, below, above in checks:
        low, high = sides.get(v, (math.inf, math.inf))
        sides[v] = (min(low, below), min(high, above))
    passed = 1.0
    for below, above in sides.values():
        passed *= max(0.0, 1.0 - 0.5 * math.erfc(below / math.sqrt(2)) - 0.5 * math.erfc(above / math.sqrt(2)))
    return 1.0 - passed


def outcome(cs, checks, answer="flat", upto=None, charge=True):
    """The four outcomes for one rig and one set of checks.

    A flat result comes back with every reading of the rig in range. With the checks added:
      catch        a spoiled run that a check stops.      miss    a spoiled run no check stops.
      false alarm  a sound run that a check stops.         right   a sound run no check stops.
    A case counts as spoiled if the fault spoils the run at some moment. It is caught only if a check stops it at
    every moment at which it spoils. A case that never spoils and is sound at every moment is a false alarm if a
    check stops it at any moment. A case in between is left out.
    Checks set so tight that they stop ordinary runs are charged for it: see wobble. That share of the sound cases
    no check stopped counts as false alarms too.
    With answer 'moment', every moment is a case of its own, and the moments of one case share its weight.
    With answer 'quarter', spoiled means a quarter of the effect lost, in place of a result read as flat.
    With answer 'opposite', a result that reads as the opposite of the effect counts as flat.
    With upto, only sizes up to that many small errors are counted. With charge off, too-tight checks are not charged."""
    c = {"catch": 0.0, "miss": 0.0, "false_alarm": 0.0, "right": 0.0}
    for case in cs:
        runs = [r for r in case["runs"] if kind(r, answer) != "opposite"]
        if not runs or (upto is not None and case["size"] > upto):
            continue
        if answer == "moment":
            total = sum(r["n"] for r in runs)
            for r in runs:
                hit, k = any(trips(ch, r) for ch in checks), kind(r, answer)
                if k != "between":
                    c[("catch" if hit else "miss") if k == "spoiled" else ("false_alarm" if hit else "right")] += r["n"] / total
            continue
        kinds = [kind(r, answer) for r in runs]
        if "spoiled" in kinds:
            c["catch" if all(any(trips(ch, r) for ch in checks) for r, k in zip(runs, kinds) if k == "spoiled") else "miss"] += 1
        elif "between" not in kinds:
            c["false_alarm" if any(trips(ch, r) for r in runs for ch in checks) else "right"] += 1
    w = wobble(checks) if charge else 0.0
    c["false_alarm"], c["right"] = c["false_alarm"] + w * c["right"], (1 - w) * c["right"]
    sp, so = c["catch"] + c["miss"], c["false_alarm"] + c["right"]
    c["caught"] = c["catch"] / sp if sp else 0.0
    c["stopped_sound"] = c["false_alarm"] / so if so else 0.0
    c["balance"] = c["caught"] - c["stopped_sound"]
    c["checks"] = len(checks)
    return c


def key(rig, cs=None):
    """What is fixed about one rig before the mapper is asked: for each thing, how many of its cases cannot happen,
    how many the rig shows by itself, how many only ever read as the opposite of the effect, how many spoil the run
    in silence, how many are sound, how many lie between, and the smallest size that spoils in each direction."""
    ns = cr.fresh(rig)
    cs = cases(rig) if cs is None else cs
    owner = {v: s for s, vs in ns["OWNS"].items() for v in vs}
    names = ("cannot", "shown", "opposite", "spoiled", "between", "sound")
    things = {v: dict({n: 0 for n in names}, spoils_from={"up": None, "down": None}) for v in ns["start"]()[0]}
    for case in cs:
        t = things[case["thing"]]
        kinds = [x for x in (kind(r, "flat") for r in case["runs"]) if x != "opposite"]
        k = ("cannot" if not case["possible"] else ("opposite" if case["runs"] else "shown") if not kinds else
             "spoiled" if "spoiled" in kinds else "between" if "between" in kinds else "sound")
        t[k] += 1
        way = "up" if case["sign"] > 0 else "down"
        if k == "spoiled" and (t["spoils_from"][way] is None or case["size"] < t["spoils_from"][way]):
            t["spoils_from"][way] = case["size"]
    return dict({"name": ns["NAME"], "steps": [s["id"] for s in ns["STEPS"]], "owner": owner, "later": lab8.later_things(ns), "things": things},
                **{n: sum(t[n] for t in things.values()) for n in names})


def budget(rig):
    """The most checks a marker may add: one for each step of the rig."""
    return len(cr.fresh(rig)["STEPS"])


def window(ns, v):
    """The number of the last step at which a separate look at this thing can be taken. A rig written by the
    world-maker sets no such limit: the last step. The hand-made rig of the founder's case sets one for each thing."""
    ids = [s["id"] for s in ns["STEPS"]]
    if v not in ns.get("READ", {}):
        return len(ids)
    return ids.index(ns["READ"][v]) + 1 if ns["READ"][v] else 0      # 0: no look can be taken at all


def sheet(rig):
    """The ninth run's sheet, with no lab note. Where the rig says up to which step a thing can be looked at, so does the sheet."""
    ns, out = cr.fresh(rig), []
    for line in lab9.sheet(rig).splitlines():
        m = re.match(r"   Can be off here: (\w+)\.", line)
        if m and m.group(1) in ns.get("READ", {}):
            line += f" A check on it can be taken up to {ns['READ'][m.group(1)]}, not after." if ns["READ"][m.group(1)] else " No check can be taken on it."
        out.append(line)
    return "\n".join(out) + "\n"


def read_as(ns, run, clean, zero):
    """A practice run's result as a lab would read it, not as an exact number."""
    lost, res = (clean - run[2]) / (clean - zero), run[2]
    if lost > 1 + QUARTER:
        return "below a result with no treatment: read as the opposite of the effect"
    if res < ns["FLAT"]:
        return "flat: read as no effect"
    if lost >= QUARTER:
        return "clearly lower than normal, still read as an effect"
    if lost > lab9.SHOWN:
        return "a little lower than normal"
    return "higher than normal" if lost < -lab9.SHOWN else "about as normal"


lab9.read_as = read_as      # the ninth run's practice runs, told in this run's words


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
    """The checks a reply gives, in order, up to the budget; the CHECK lines that could not be read; and the checks
    set at a step after the last one at which that thing can be looked at. Those are not used and still count
    towards the budget."""
    ns = cr.fresh(rig)
    things, steps = set(ns["start"]()[0]), [s["id"].lower() for s in ns["STEPS"]]
    lines = [x for x in reply.splitlines() if (CHECKISH.match(x.replace("\\_", "_").strip()) or (x.count("|") >= 4 and re.search(r"check", x, re.I)))
             and not re.search(r"name of the thing", x, re.I)]
    got = [read_check(x, things, steps) for x in lines]
    kept = [g for g in got if g][:budget(rig)]
    return [g for g in kept if g[1] <= window(ns, g[0])], [x for x, g in zip(lines, got) if not g], [g for g in kept if g[1] > window(ns, g[0])]


def past_budget(reply, rig):
    """How many readable checks a reply gives beyond the budget. They are not used."""
    ns = cr.fresh(rig)
    things, steps = set(ns["start"]()[0]), [s["id"].lower() for s in ns["STEPS"]]
    lines = [x for x in reply.splitlines() if CHECKISH.match(x.replace("\\_", "_").strip())]
    return max(0, sum(1 for x in lines if read_check(x, things, steps)) - budget(rig))


def order(rig):
    """The order in which a rule with no model takes the things. First the things that can still change later, those
    of later steps first. Then the rest, those of later steps first. Within a step, the order of the sheet.
    Of nine orders tried on the ninth run's 30 rigs, this one gave the rule its highest score."""
    ns = cr.fresh(rig)
    late = lab8.later_things(ns)
    things = [(v in late, k) for k, s in enumerate(ns["STEPS"]) for v in ns["OWNS"][s["id"]]]
    names = [v for s in ns["STEPS"] for v in ns["OWNS"][s["id"]]]
    return [names[i] for i in sorted(range(len(names)), key=lambda i: (not things[i][0], -things[i][1], i))]


def rule_checks(rig, runs_allowed, rule, both_ways=False):
    """The rival with no model. Every check it adds is at the last step at which the thing can be looked at.

    With practice runs: it takes the things in order and gives each one run, too low, at the largest size the sheet
    allows (100 small errors, or as far as the thing's limit if that is nearer); if the thing cannot go even one
    small error lower, too high. A thing whose run came back flat, or as the opposite
    of the effect, with every reading in range gets a check, which allows a fixed number of small errors on both sides. When the runs or the things are used up and
    checks are left over, things it had no run for get them, in order. With no practice runs it checks the first
    things in order.

    With both_ways, for comparison only: every thing gets a run in each direction, however many runs that takes.
    A check then limits only the side, or sides, on which the run came back flat in silence."""
    ns = cr.fresh(rig)
    clean, zero = lab9.ends(rig)
    usual = lab9.normal(rig)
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
                if any(not r[1] and r[2] < ns["FLAT"] for r in rs):      # flat, or the opposite of the effect
                    flagged.setdefault(v, set()).add(sign)
                if not both_ways:
                    break
    a = rule["allow"]
    if both_ways:
        return [(v, window(ns, v), a if -1 in flagged[v] else math.inf, a if 1 in flagged[v] else math.inf)
                for v in [v for v in flagged if window(ns, v)][:budget(rig)]], used
    picks = [v for v in list(flagged) + [v for v in order(rig) if v not in tried] if window(ns, v)][:budget(rig)]
    return [(v, window(ns, v), a, a) for v in picks], used
