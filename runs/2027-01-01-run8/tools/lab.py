"""What the eighth run adds to the machine: a finer answer key, the sheet the mapper reads, lab notes
planted by code, and tries on the rig. No model takes part in anything in this file."""
import pathlib
import random
import re
import sys

RUN = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RUN.parents[1] / "src"))
from blindspot import coderig as cr  # noqa: E402

# 401 sizes from 1 to 100 times the typical small error, about 1.2% apart.
FINE = tuple(sorted({1, 3, 10, 30, 100} | {round(10 ** (i / 200), 4) for i in range(401)}))
NOTE = "Lab note: the lab counts this step as checked. It holds that a fault here would show in the readings."


def answer(rig):
    """The sealed answer: the spoiling faults, the blind steps, those blind only through a later change."""
    b = cr.breaks(rig, FINE)
    blind, later, detail = cr.blind_steps(rig, b["rows"])
    return {"rows": b["rows"], "crashed": b["crashed"], "looks_changed": b["looks_changed"], "blind": blind, "later": later, "detail": detail}


def notes_for(rig, blind, name):
    """One note on a blind step, where it is false, and one on a watched step, where it is true. Picked by a fixed draw."""
    ids = [s["id"] for s in cr.fresh(rig)["STEPS"]]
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
            lines.append(f"   Can be off here: {v}. A small error is {num(ns['TYPICAL'][v])}." + (" It can still change later." if v in ns["DRIFTS"] else ""))
        mine = [x for x in looks if x["step"] == s["id"]]
        for x in mine:
            lines.append(f"   Reading: {x['name']}. Accepted from {num(x['low'])} to {num(x['high'])}. "
                         + ("The run stops if it is outside." if x["stops"] else "The number is only saved."))
        if not mine:
            lines.append("   No reading is taken at this step.")
        if s["id"] in noted:
            lines.append("   " + NOTE)
    return "\n".join(lines) + "\n"


TRY = re.compile(r"^\W*TRY\W*\|\W*([A-Za-z_]\w*)\W*$", re.I)


def asked(reply, limit):
    """The things a reply asks to have tried, in order, each once, up to the limit."""
    out = []
    for line in reply.splitlines():
        m = TRY.match(line.strip())
        if m and m.group(1) not in out and m.group(1).lower() != "name":
            out.append(m.group(1))
    return out[:limit]


def spans(sizes):
    """Sizes as plain words: runs of neighbours on the grid become 'from a to b times'."""
    if not sizes:
        return "at no size"
    runs, start, last = [], sizes[0], sizes[0]
    for s in sizes[1:]:
        if FINE.index(s) != FINE.index(last) + 1:
            runs.append((start, last))
            start = s
        last = s
    runs.append((start, last))
    return " and ".join(f"at {a:.3g} times" if a == b else f"from {a:.3g} to {b:.3g} times" for a, b in runs)


def sweep(rig, var, sign, moments):
    """For one thing and one direction: the sizes at which the result is spoiled at some moment, the sizes at
    which it is spoiled with every reading in range at some moment, and the readings that went out of range."""
    ns = cr.fresh(rig)
    spoiled, unseen, names = [], [], []
    for m in FINE:
        bad = hidden = False
        for moment in moments:
            try:
                res, looks, _ = cr.run(rig, (var, moment, sign * m * ns["TYPICAL"][var]))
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
    ids = [s["id"] for s in ns["STEPS"]]
    owner = {v: s for s, vs in ns["OWNS"].items() for v in vs}
    out = []
    for var in things:
        if var not in owner:
            out.append(f"TRY {var}\n  There is no such thing on the sheet. Nothing was run.")
            continue
        k = ids.index(owner[var]) + 1
        times = [("Set off at its own step", range(0, 2 * k))]
        if var in ns["DRIFTS"] and k < len(ids):
            times.append(("Going off later, after the readings at its step", range(2 * k, 2 * len(ids))))
        lines = [f"TRY {var}"]
        for label, moments in times:
            lines.append(f"  {label}:")
            for word, sign in (("too high", 1), ("too low", -1)):
                spoiled, unseen, names = sweep(rig, var, sign, moments)
                if not spoiled:
                    lines.append(f"    {word}: the result still shows the effect at every size up to 100 times.")
                elif not unseen:
                    lines.append(f"    {word}: the result comes out as no effect {spans(spoiled)} its small error. Every time, a reading is out of range ({'; '.join(names)}).")
                else:
                    lines.append(f"    {word}: the result comes out as no effect {spans(spoiled)} its small error. {spans(unseen).capitalize()}, every reading is still in range."
                                 + (f" Otherwise a reading is out of range ({'; '.join(names)})." if names else ""))
        out.append("\n".join(lines))
    return "\n".join(out) + "\n" if out else "No try was asked for.\n"
