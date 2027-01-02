"""Seventh run: a rig is a small program, and the machine breaks it by running it.

A rig's source defines NAME, SUMMARY, STEPS, start(), OWNS, TYPICAL, DRIFTS, act_<step>(w, d),
optional check_<step>(w, d, look), result(w, d, effect) and FLAT. `w` holds what is physically
true, `d` what devices and people hold. The machine knocks one number in `w` off, at one moment,
by one size, runs the rig, and records two things: did a real effect come out below FLAT, and did
any look fall out of its range. No model takes part in anything in this file.
"""
import ast
import copy
import io
import itertools
import math
import tokenize

# How far off, in multiples of the rig's typical small error: 103 sizes from 1 to 100, about 5% apart.
SIZES = tuple(sorted({1, 3, 10, 30, 100} | {round(10 ** (i / 50), 3) for i in range(101)}))
ALLOWED = {f.__name__: f for f in (abs, min, max, round, len, range, sum, float, int, bool, dict, list, tuple,
                                   sorted, any, all, zip, enumerate, isinstance, str)}
ATTRS = {n for n in dir(math) if not n.startswith("_")} | {"append", "get", "items", "keys", "values", "copy"}
BANNED = (ast.Import, ast.ImportFrom, ast.Global, ast.Nonlocal, ast.Yield, ast.YieldFrom, ast.Await,
          ast.AsyncFunctionDef, ast.ClassDef, ast.Try, ast.With, ast.Match)


def shown(source):
    """The source as the mapper sees it in the code view: the same code with comments removed."""
    out = [t for t in tokenize.generate_tokens(io.StringIO(source).readline) if t.type != tokenize.COMMENT]
    lines = tokenize.untokenize(out).splitlines()
    return "\n".join(line.rstrip() for line in lines if line.strip()) + "\n"


def load(source):
    """Check the source uses only plain arithmetic, and compile it. Nothing is kept between runs."""
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, BANNED):
            raise ValueError(f"{type(node).__name__} is not allowed")
        if isinstance(node, ast.Attribute) and (node.attr not in ATTRS or not isinstance(node.ctx, ast.Load)):
            raise ValueError(f".{node.attr} is not allowed")
        if isinstance(node, ast.Name) and node.id.startswith("__"):
            raise ValueError(f"{node.id} is not allowed")
    rig = {"source": source, "code": compile(source, "rig", "exec")}
    fresh(rig)
    return rig


def fresh(rig):
    ns = {"__builtins__": dict(ALLOWED), "math": math}
    exec(rig["code"], ns)
    return ns


class _Pinned(dict):
    """A w in which one key, whenever it is set, takes a fixed value (or, with no value, just notes the set)."""

    def __init__(self, base, key, value=None):
        super().__init__(base)
        self.key, self.value, self.wrote = key, value, False

    def __setitem__(self, k, v):
        if k == self.key:
            self.wrote = True
            v = v if self.value is None else self.value
        super().__setitem__(k, v)


class Impossible(Exception):
    """The fault would take the number outside the limits given for it."""


def run(rig, fault=None, effect=1.0, ns=None, limits=None):
    """One run, from a fresh copy of the rig. fault is (name in w, moment, amount).

    limits, if given, is (lowest, highest) for the faulted number. A fault that would take it outside
    is not applied: Impossible is raised. With limits given, Impossible is also raised for an ("act", k)
    fault when that act does not set the number: no fault was set, so it is not a run with a fault.

    A moment may also be ("act", k): step k's act itself leaves the number off by the amount, so whatever
    that act measures and stores sees the wrong value. If the act does not set the number, nothing happens.

    Moment 0 is before the first step. Moment 2k-1 is after step k's act and before its looks.
    Moment 2k is after step k's looks. The result is read in the last step, after its act and
    before its looks. A look counts whether or not it would stop the run: the run always goes on.
    A value exactly on low or high is in range.
    """
    ns = fresh(rig) if ns is None else ns
    w, d = ns["start"]()
    w, d = dict(w), dict(d)
    looks, at = [], [None]

    def look(name, value, low, high, stops=True):
        value = float(value)
        if value != value:
            raise ValueError("a look is not a number")
        looks.append({"step": at[0], "name": str(name), "value": value, "low": low, "high": high,
                      "stops": bool(stops), "ok": bool(low <= value <= high)})

    def allowed(value):
        if limits is not None and not limits[0] <= value <= limits[1]:
            raise Impossible(fault[0])
        return value

    def knock(moment):
        if fault and fault[1] == moment:
            w[fault[0]] = allowed(w[fault[0]] + fault[2])

    knock(0)
    last = len(ns["STEPS"])
    for k, s in enumerate(ns["STEPS"], 1):
        at[0] = s["id"]
        if fault and fault[1] == ("act", k):
            probe, held = _Pinned(copy.deepcopy(w), fault[0]), copy.deepcopy(d)
            ns["act_" + s["id"]](probe, held)
            if probe.wrote:
                w, held = _Pinned(w, fault[0], allowed(probe[fault[0]] + fault[2])), dict(d)
                ns["act_" + s["id"]](w, held)
            elif limits is not None:
                raise Impossible(fault[0])
            else:
                w = probe
            w, d = dict(w), held
        else:
            ns["act_" + s["id"]](w, d)
        knock(2 * k - 1)
        if k == last:
            cw, cd = dict(w), dict(d)
            res = float(ns["result"](cw, cd, effect))
            if cw != w or cd != d:
                raise ValueError("result() changes w or d")
        if "check_" + s["id"] in ns:
            cw, cd = dict(w), dict(d)
            ns["check_" + s["id"]](cw, cd, look)
            if cw != w or cd != d:
                raise ValueError(f"check_{s['id']} changes w or d; a check only looks")
        if k < last:
            knock(2 * k)
    if res != res:
        raise ValueError("the result is not a number")
    return res, looks, w


def problems(rig):
    """What is wrong with a rig. An empty list means it can be used."""
    ns, out = fresh(rig), []
    for key in ("NAME", "SUMMARY", "STEPS", "start", "OWNS", "TYPICAL", "DRIFTS", "result", "FLAT"):
        if key not in ns:
            out.append(f"{key} is missing")
    if out:
        return out
    steps = ns["STEPS"]
    ids = [s.get("id") for s in steps]
    if not 6 <= len(steps) <= 9 or ids != [f"s{i}" for i in range(1, len(steps) + 1)]:
        out.append("STEPS must be 6 to 9 steps with ids s1, s2, ... in order")
    for s in steps:
        if "act_" + str(s.get("id")) not in ns:
            out.append(f"act_{s.get('id')} is missing")
    if out:
        return out
    try:
        w, d = ns["start"]()
        if not all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in list(w.values()) + list(d.values())):
            out.append("every value in w and d must be a number")
        owned = [v for s in ids for v in ns["OWNS"].get(s, [])]
        if sorted(owned) != sorted(w) or set(ns["OWNS"]) - set(ids):
            out.append("OWNS must list every key of w under exactly one step, and nothing else")
        if any(not ns["OWNS"].get(s) for s in ids):
            out.append("every step must own at least one key of w")
        if set(ns["TYPICAL"]) != set(w) or any(not v > 0 for v in ns["TYPICAL"].values()):
            out.append("TYPICAL must give a number above 0 for every key of w")
        if set(ns["DRIFTS"]) - set(w):
            out.append("DRIFTS must hold only keys of w")
        if "LIMITS" in ns:
            lim = ns["LIMITS"]
            if set(lim) != set(w) or any(len(v) != 2 or not v[0] < v[1] for v in lim.values()):
                out.append("LIMITS must give [lowest, highest], lowest below highest, for every key of w")
                return out
        if out:
            return out
        used = fresh(rig)
        good, looks, w_end = run(rig, None, 1.0, used)
        if any(repr(used[k]) != repr(v) for k, v in ns.items() if isinstance(v, (list, dict, tuple, str, int, float)) and k != "__builtins__"):
            out.append("the run changed something outside w and d")
        bad, looks0, _ = run(rig, None, 0.0)
        if set(w_end) != set(w):
            out.append("the keys of w changed during the run")
        if (good, looks) != run(rig, None, 1.0)[:2]:
            out.append("two runs with nothing wrong gave different numbers")
        if not good >= ns["FLAT"]:
            out.append(f"with nothing wrong and effect 1.0 the result is {good:g}, below FLAT")
        if not bad < ns["FLAT"]:
            out.append(f"with effect 0.0 the result is {bad:g}, not below FLAT")
        off = [x["name"] for x in looks + looks0 if not x["ok"]]
        if off:
            out.append("with nothing wrong these looks are out of range: " + ", ".join(sorted(set(off))))
        if not looks:
            out.append("the rig takes no look at all")
        if "LIMITS" in ns:
            outside = sorted(v for v in w if not all(ns["LIMITS"][v][0] <= x[v] <= ns["LIMITS"][v][1] for x in (w, w_end)))
            if outside:
                out.append("with nothing wrong these numbers of w are outside their own LIMITS: " + ", ".join(outside))
    except Exception as e:
        out.append(f"it does not run: {type(e).__name__}: {e}")
    return out


def breaks(rig, sizes=None, last_late=None, in_act=False):
    """Every fault that makes a real effect read as no effect, and whether any look shows it.

    A fault is one number in w, off in one direction by one size. A number in DRIFTS is tried at every
    moment up to the reading of the result. Any other number is tried at every moment up to the end of
    its own step's act, which is before that step's looks: once done, it stays as it is. A fault counts
    once however many moments it is tried at. It spoils if it spoils at some moment. It is unseen if at
    some moment it spoils with every look in range.

    'probe' is the rival that runs the same faults but reads no range and no FLAT: a step is marked
    if some fault to a number it owns changes the result while no look's value changes at all.
    """
    ns = fresh(rig)
    w0, _ = ns["start"]()
    owner = {v: s for s, vs in ns["OWNS"].items() for v in vs}
    place = {s["id"]: k for k, s in enumerate(ns["STEPS"], 1)}
    clean_res, clean_looks, _ = run(rig)
    clean_values = [x["value"] for x in clean_looks]
    clean_names = [x["name"] for x in clean_looks]
    rows, crashed, skipped, tried, probe = [], 0, 0, 0, set()
    for v in w0:
        own = 2 * place[owner[v]] - 1
        late = 2 * len(ns["STEPS"]) - 1 if last_late is None else last_late
        end = max(own, late) if v in ns["DRIFTS"] else own
        for m in (sizes or SIZES):
            for sign in (1, -1):
                spoils, unseen_from = False, None
                for moment in range(end + 1):
                    tried += 1
                    when = ("act", place[owner[v]]) if in_act and moment == own else moment
                    try:
                        res, looks, _ = run(rig, (v, when, sign * m * ns["TYPICAL"][v]))
                    except TimeoutError:
                        raise
                    except Exception:
                        crashed += 1
                        continue
                    if [x["name"] for x in looks] != clean_names:
                        skipped += 1
                    if res != clean_res and [x["value"] for x in looks] == clean_values:
                        probe.add(owner[v])
                    if res < ns["FLAT"]:
                        spoils = True
                        if unseen_from is None and all(x["ok"] for x in looks):
                            unseen_from = moment
                if spoils:
                    rows.append({"var": v, "step": owner[v], "times": sign * m, "seen": unseen_from is None, "unseen_from": unseen_from})
    return {"rows": rows, "tried": tried, "crashed": crashed, "looks_changed": skipped, "probe": [s["id"] for s in ns["STEPS"] if s["id"] in probe]}


def blind_steps(rig, rows):
    """The sealed answer. A step is blind if a fault to something it owns spoils the result unseen.

    Returns the blind steps, those blind only through a change after the step's own looks ('later'),
    and for each blind step the smallest size that goes unseen and how many of its faults go unseen."""
    ids = [s["id"] for s in fresh(rig)["STEPS"]]
    blind, later, smallest = [], [], {}
    for k, s in enumerate(ids, 1):
        unseen = [r for r in rows if r["step"] == s and not r["seen"]]
        if unseen:
            blind.append(s)
            smallest[s] = {"smallest_size": min(abs(r["times"]) for r in unseen), "unseen_faults": len(unseen)}
            if min(r["unseen_from"] for r in unseen) >= 2 * k:
                later.append(s)
    return blind, later, smallest


def unseen_share(rows, checked=()):
    """Of the spoiling faults, the share nothing shows. An added check on a step shows every fault to what it owns."""
    return sum(not r["seen"] and r["step"] not in checked for r in rows) / len(rows) if rows else 0.0


def arms(rig, rows, marked):
    ids = [s["id"] for s in fresh(rig)["STEPS"]]
    marked = [s for s in ids if s in set(marked)]
    every = [unseen_share(rows, c) for c in itertools.combinations(ids, len(marked))]
    return {"checks": len(marked), "as_it_is": unseen_share(rows), "marked": unseen_share(rows, marked),
            "random": sum(every) / len(every), "best": min(every)}


def names_rule(rig):
    """The rival that reads names only: a step is marked unless some check reads one of its true numbers by name."""
    ns, read = fresh(rig), set()
    for node in ast.walk(ast.parse(rig["source"])):
        if isinstance(node, ast.FunctionDef) and node.name.startswith("check_") and node.args.args:
            first = node.args.args[0].arg
            for sub in ast.walk(node):
                if isinstance(sub, ast.Subscript) and isinstance(sub.value, ast.Name) and sub.value.id == first \
                        and isinstance(sub.slice, ast.Constant):
                    read.add(sub.slice.value)
    return [s["id"] for s in ns["STEPS"] if not read & set(ns["OWNS"][s["id"]])]


def sheet(rig):
    """The rig as a protocol sheet, cut from the same file by code: the steps, what can be off at each, and
    the readings taken at each with the range the lab accepts. It does not say how any reading gets its
    number or what the result depends on. Nothing in it was written for it by a model."""
    ns = fresh(rig)
    _, looks, _ = run(rig)
    lines = [f"RIG: {ns['NAME']}", ns["SUMMARY"].strip(), "", "STEPS, IN ORDER"]
    for s in ns["STEPS"]:
        lines.append(f"{s['id']}. {s['does'].strip()}")
        lines.append("   Can be off here: " + ", ".join(v + (" (can still change later)" if v in ns["DRIFTS"] else "") for v in ns["OWNS"][s["id"]]) + ".")
        mine = [x for x in looks if x["step"] == s["id"]]
        for x in mine:
            lines.append(f"   Reading: {x['name']}. Accepted from {x['low']:g} to {x['high']:g}. "
                         + ("The run stops if it is outside." if x["stops"] else "The number is only saved."))
        if not mine:
            lines.append("   No reading is taken at this step.")
    return "\n".join(lines) + "\n"
