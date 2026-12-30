"""Seventh run: a rig is a small program, and the machine breaks it by running it.

A rig's source defines NAME, SUMMARY, STEPS, start(), OWNS, TYPICAL, DRIFTS, act_<step>(w, d),
optional check_<step>(w, d, look), result(w, d, effect) and FLAT. `w` holds what is physically
true, `d` what devices and people hold. The machine knocks one number in `w` off, at one moment,
by one size, runs the rig, and records two things: did a real effect come out below FLAT, and did
any look fall out of its range. No model takes part in anything in this file.
"""
import ast
import io
import itertools
import math
import tokenize

SIZES = (1, 3, 10, 30, 100)  # how far off, in multiples of the rig's typical small error
ALLOWED = {f.__name__: f for f in (abs, min, max, round, len, range, sum, float, int, bool, dict, list, tuple,
                                   sorted, any, all, zip, enumerate, isinstance, str)}


def shown(source):
    """The source as the mapper sees it: the same code with comments removed."""
    out = [t for t in tokenize.generate_tokens(io.StringIO(source).readline) if t.type != tokenize.COMMENT]
    lines = tokenize.untokenize(out).splitlines()
    return "\n".join(line.rstrip() for line in lines if line.strip()) + "\n"


def load(source):
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            raise ValueError("imports are not allowed")
        if isinstance(node, ast.Attribute) and node.attr.startswith("_"):
            raise ValueError("names starting with an underscore are not allowed")
    ns = {"__builtins__": dict(ALLOWED), "math": math}
    exec(compile(source, "rig", "exec"), ns)
    return ns


def run(ns, fault=None, effect=1.0):
    """One run. fault is (name in w, moment, amount). Moment 0 is before the first step,
    2k-1 is between step k's act and its check, 2k is after step k's check. The result is read
    in the last step, after its act and before its check, so a look in the last check is taken
    at the time of reading."""
    w, d = ns["start"]()
    w, d = dict(w), dict(d)
    looks, at = [], [None]

    def look(name, value, low, high, stops=True):
        value = float(value)
        looks.append({"step": at[0], "name": str(name), "value": value, "low": low, "high": high,
                      "stops": bool(stops), "ok": bool(low <= value <= high)})

    def knock(moment):
        if fault and fault[1] == moment:
            w[fault[0]] += fault[2]

    knock(0)
    last = len(ns["STEPS"])
    for k, s in enumerate(ns["STEPS"], 1):
        at[0] = s["id"]
        ns["act_" + s["id"]](w, d)
        knock(2 * k - 1)
        if k == last:
            res = float(ns["result"](w, d, effect))
        if "check_" + s["id"] in ns:
            ns["check_" + s["id"]](w, d, look)
        if k < last:
            knock(2 * k)
    if res != res:
        raise ValueError("the result is not a number")
    return res, looks, w


def problems(ns):
    """What is wrong with a rig. An empty list means it can be used."""
    out = []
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
        numbers = all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in list(w.values()) + list(d.values()))
        if not numbers:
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
        if out:
            return out
        good, looks, w_end = run(ns, None, 1.0)
        bad, looks0, _ = run(ns, None, 0.0)
        again = run(ns, None, 1.0)
        if set(w_end) != set(w):
            out.append("the keys of w changed during the run")
        if (good, looks) != again[:2]:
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
    except Exception as e:
        out.append(f"it does not run: {type(e).__name__}: {e}")
    return out


def breaks(ns):
    """Every knock that makes a real effect read as no effect, and whether any look showed it.

    A number in DRIFTS can be knocked at any moment up to the reading of the result. Any other
    number can be knocked only up to the end of its own step's act: once done, it stays as it is."""
    w0, _ = ns["start"]()
    owner = {v: s for s, vs in ns["OWNS"].items() for v in vs}
    place = {s["id"]: k for k, s in enumerate(ns["STEPS"], 1)}
    rows, crashed, tried = [], 0, 0
    for v in w0:
        end = 2 * len(ns["STEPS"]) - 1 if v in ns["DRIFTS"] else 2 * place[owner[v]] - 1
        for moment in range(end + 1):
            for m in SIZES:
                for sign in (1, -1):
                    tried += 1
                    try:
                        res, looks, _ = run(ns, (v, moment, sign * m * ns["TYPICAL"][v]))
                    except Exception:
                        crashed += 1
                        continue
                    if res < ns["FLAT"]:
                        rows.append({"var": v, "step": owner[v], "moment": moment, "times": sign * m,
                                     "seen": any(not x["ok"] for x in looks)})
    return {"rows": rows, "tried": tried, "crashed": crashed}


def blind_steps(ns, rows):
    """The sealed answer. A step is blind if a knock to something it owns spoils the result unseen.
    'later' holds the blind steps where that only happens after the step's own looks are taken."""
    ids = [s["id"] for s in ns["STEPS"]]
    blind, later = [], []
    for k, s in enumerate(ids, 1):
        unseen = [r["moment"] for r in rows if r["step"] == s and not r["seen"]]
        if unseen:
            blind.append(s)
            if min(unseen) >= 2 * k:
                later.append(s)
    return blind, later


def unseen_share(rows, checked=()):
    """Of the spoiling knocks, the share nothing shows. An added check on a step shows every knock to what it owns."""
    return sum(not r["seen"] and r["step"] not in checked for r in rows) / len(rows) if rows else 0.0


def arms(ns, rows, marked):
    ids = [s["id"] for s in ns["STEPS"]]
    marked = [s for s in ids if s in set(marked)]
    every = [unseen_share(rows, c) for c in itertools.combinations(ids, len(marked))]
    return {"checks": len(marked), "as_it_is": unseen_share(rows), "marked": unseen_share(rows, marked),
            "random": sum(every) / len(every), "best": min(every)}


def mechanical(source, ns):
    """The rival that understands nothing: a step is marked blind unless some check reads one of its true numbers by name."""
    read = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.FunctionDef) and node.name.startswith("check_"):
            for sub in ast.walk(node):
                if isinstance(sub, ast.Subscript) and isinstance(sub.value, ast.Name) and sub.value.id == "w" \
                        and isinstance(sub.slice, ast.Constant):
                    read.add(sub.slice.value)
    return [s["id"] for s in ns["STEPS"] if not read & set(ns["OWNS"][s["id"]])]
