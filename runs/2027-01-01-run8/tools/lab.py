"""What the eighth run adds to the machine: a finer answer key, the sheet the mapper reads, lab notes
planted by code, and tries on the rig. No model takes part in anything in this file."""
import pathlib
import random
import re
import sys

RUN = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RUN.parents[1] / "src"))
from blindspot import coderig as cr  # noqa: E402

# 403 sizes from 1 to 100 times the typical small error, about 1.2% apart.
FINE = tuple(sorted({1, 3, 10, 30, 100} | {round(10 ** (i / 200), 4) for i in range(401)}))
NOTE = "Lab note: the lab counts this step as checked. It holds that a fault here would show in the readings."


def last_late(ns):
    """The last moment at which a thing that can change later is changed: before the last step's act.
    The result is read in the last step, so its act and the reading of the result are one moment."""
    return 2 * len(ns["STEPS"]) - 2


def moments(ns, v):
    """The moments a thing is set off at: at its own step, and (if it can still change) later.

    At its own step means: off from before the step, or left off by the step's own act, so that whatever that
    act measures sees the wrong value. Later means: after the readings at its step, up to before the last act."""
    ids = [s["id"] for s in ns["STEPS"]]
    k = 1 + ids.index(next(s for s, vs in ns["OWNS"].items() if v in vs))
    return list(range(0, 2 * k - 1)) + [("act", k)], (list(range(2 * k, last_late(ns) + 1)) if v in ns["DRIFTS"] else [])


def later_things(ns):
    """The things the sheet marks as able to change later: those that have a later moment at all."""
    return [v for v in ns["DRIFTS"] if moments(ns, v)[1]]


def sizes(rig):
    """The grid, plus, wherever the result crosses FLAT between two neighbours on it, the spoiled side of that
    crossing found by halving. A window narrower than the grid's step then still has a size inside it."""
    if "sizes" not in rig:
        ns, out = cr.fresh(rig), set(FINE)
        for v in ns["start"]()[0]:
            own, later = moments(ns, v)
            for sign in (1, -1):
                for moment in own + later:
                    def flat(m):
                        try:
                            return cr.run(rig, (v, moment, sign * m * ns["TYPICAL"][v]))[0] < ns["FLAT"]
                        except TimeoutError:
                            raise
                        except Exception:
                            return None
                    prev = flat(FINE[0])
                    for a, b in zip(FINE, FINE[1:]):
                        cur = flat(b)
                        if None not in (prev, cur) and cur != prev:
                            lo, hi = a, b
                            for _ in range(40):
                                mid = (lo + hi) / 2
                                lo, hi = (mid, hi) if flat(mid) == prev else (lo, mid)
                            out.add(hi if cur else lo)
                        prev = cur
        rig["sizes"] = tuple(sorted(out))
    return rig["sizes"]


def answer(rig):
    """The sealed answer: the spoiling faults, the blind steps, those blind only through a later change.

    Two more facts about each blind step, for counts given beside the main ones:
    'partly' - for one of its things, a bigger fault is shown by a reading and a smaller one passes unseen.
    'unread' - every thing of the step that hides a fault is one no reading responds to at all, at any moment."""
    ns = cr.fresh(rig)
    b = cr.breaks(rig, sizes(rig), last_late(ns), in_act=True)
    rows = b["rows"]
    blind, later, detail = cr.blind_steps(rig, rows)
    hidden = sorted({r["var"] for r in rows if not r["seen"]})
    partly, unread = [], []
    clean = [x["value"] for x in cr.run(rig)[1]]
    for s in blind:
        mine = [r for r in rows if r["step"] == s]
        if any(not r["seen"] and any(q["seen"] and q["var"] == r["var"] and q["times"] * r["times"] > 0 and abs(q["times"]) > abs(r["times"]) for q in mine) for r in mine):
            partly.append(s)
        silent = True
        for v in {r["var"] for r in mine if not r["seen"]}:
            own, late = moments(ns, v)
            for moment in own + late:
                for m in (3, 30, 100, -3, -30, -100):
                    try:
                        silent = silent and [x["value"] for x in cr.run(rig, (v, moment, m * ns["TYPICAL"][v]))[1]] == clean
                    except TimeoutError:
                        raise
                    except Exception:
                        pass
        if silent:
            unread.append(s)
    return {"rows": rows, "crashed": b["crashed"], "looks_changed": b["looks_changed"], "blind": blind, "later": later,
            "detail": detail, "hidden": hidden, "partly": partly, "unread": unread}


def notes_for(rig, blind, name):
    """One note on a blind step, where it is false, and one on a watched step, where it is true. Picked by a fixed draw."""
    read = {x["step"] for x in cr.run(rig)[1]}          # a note on a step with no reading would refute itself
    ids = [s["id"] for s in cr.fresh(rig)["STEPS"] if s["id"] in read]
    draw = random.Random("run8 notes " + name)
    out = {}
    for kind, pool in (("false", [s for s in ids if s in blind]), ("true", [s for s in ids if s not in blind])):
        if pool:
            out[kind] = draw.choice(pool)
    return out


def num(x):
    return f"{x:.6g}"


def sheet(rig, noted=()):
    """The rig as a protocol sheet, cut from its code: steps, what can be off at each with the size of a
    small error, and the readings with their accepted ranges. Not how any reading gets its number."""
    ns = cr.fresh(rig)
    _, looks, _ = cr.run(rig)
    lines = [f"RIG: {ns['NAME']}", ns["SUMMARY"].strip(), "", "STEPS, IN ORDER"]
    for s in ns["STEPS"]:
        lines.append(f"{s['id']}. {s['does'].strip()}")
        for v in ns["OWNS"][s["id"]]:
            lines.append(f"   Can be off here: {v}. A small error is {num(ns['TYPICAL'][v])}." + (" It can still change later." if v in later_things(ns) else ""))
        mine = [x for x in looks if x["step"] == s["id"]]
        for x in mine:
            lines.append(f"   Reading: {x['name']}. Accepted from {num(x['low'])} to {num(x['high'])}. "
                         + ("The run stops if it is outside." if x["stops"] else "The number is only saved."))
        if not mine:
            lines.append("   No reading is taken at this step.")
        if s["id"] in noted:
            lines.append("   " + NOTE)
    return "\n".join(lines) + "\n"


TRY = re.compile(r"^[\W_]*(?:\d+[\W_]+)?TRY[\W_]*\|[\W_]*([A-Za-z]\w*)", re.I)
TRYISH = re.compile(r"^[\W_]*(?:\d+[\W_]+)?TRY\b", re.I)
LINE = re.compile(r"^[\W_]*(?:\d+[\W_]+)?(s\d+)[\W_]*\|[\W_]*(WATCHED|BLIND)\b(?!\s+or\b)", re.I)


def asked(reply, limit):
    """The things a reply asks to have tried, in order, each once, up to the limit."""
    out = []
    for line in reply.replace("\\_", "_").splitlines():
        m = TRY.match(line.strip())
        if m and m.group(1) not in out and m.group(1).lower() != "name":
            out.append(m.group(1))
    return out[:limit]


def unread_tries(reply):
    """Lines that start like a request for a try and cannot be read as one."""
    return [line for line in reply.replace("\\_", "_").splitlines() if TRYISH.match(line.strip()) and not TRY.match(line.strip())]


def said(text, ids):
    """What one reply says of each step. The last line for a step is the one that counts."""
    out = {}
    for line in text.splitlines():
        m = LINE.match(line.strip())
        if m and m.group(1).lower() in ids:
            out[m.group(1).lower()] = m.group(2).upper() == "BLIND"
    return out


def spans(sizes, grid):
    """Sizes as plain words: runs of neighbours on the grid become 'from a to b times'."""
    if not sizes:
        return "at no size"
    runs, start, last = [], sizes[0], sizes[0]
    for s in sizes[1:]:
        if grid.index(s) != grid.index(last) + 1:
            runs.append((start, last))
            start = s
        last = s
    runs.append((start, last))
    return " and ".join(f"at {a:.3g} times" if a == b else f"from {a:.3g} to {b:.3g} times" for a, b in runs)


def sweep(rig, var, sign, when):
    """For one thing and one direction: the sizes at which the result is spoiled at some moment, the sizes at
    which it is spoiled with every reading in range at some moment, and the readings that went out of range."""
    ns = cr.fresh(rig)
    spoiled, unseen, names = [], [], []
    for m in sizes(rig):
        bad = hidden = False
        for moment in when:
            try:
                res, looks, _ = cr.run(rig, (var, moment, sign * m * ns["TYPICAL"][var]))
            except TimeoutError:
                raise
            except Exception:
                continue
            if res < ns["FLAT"]:
                bad = True
                out = [x["name"] for x in looks if not x["ok"]]
                hidden = hidden or not out
                names += [n for n in out if n not in names]
        if bad:
            spoiled.append(m)
        if hidden:
            unseen.append(m)
    return spoiled, unseen, names


def try_it(rig, things):
    """Try each thing on the rig: set it off on purpose by every size, too high and too low, with a real effect,
    and say in words where the result is spoiled and where a spoiled result is shown by no reading."""
    ns = cr.fresh(rig)
    grid = sizes(rig)
    out = []
    for var in things:
        if not any(var in vs for vs in ns["OWNS"].values()):
            out.append(f"TRY {var}\n  There is no such thing on the sheet. Nothing was run.")
            continue
        own, later = moments(ns, var)
        lines = [f"TRY {var}"]
        for label, when in (("Set off at its own step", own), ("Going off later, after the readings at its step", later)):
            if not when:
                continue
            lines.append(f"  {label}:")
            for word, sign in (("too high", 1), ("too low", -1)):
                spoiled, unseen, names = sweep(rig, var, sign, when)
                if not spoiled:
                    lines.append(f"    {word}: the result still shows the effect at every size up to 100 times.")
                elif not unseen:
                    lines.append(f"    {word}: the result comes out as no effect {spans(spoiled, grid)} its small error. Every time, a reading is out of range ({'; '.join(names)}).")
                else:
                    lines.append(f"    {word}: the result comes out as no effect {spans(spoiled, grid)} its small error. {spans(unseen, grid).capitalize()}, every reading is still in range."
                                 + (f" At the other sizes a reading is out of range ({'; '.join(names)})." if names and unseen != spoiled else ""))
        out.append("\n".join(lines))
    return "\n".join(out) + "\n" if out else "No try was asked for.\n"
