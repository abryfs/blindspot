"""What the ninth run adds to the machine: an answer by degree, and practice runs of one size.
No model takes part in anything in this file. The eighth run's machine is used as it was."""
import pathlib
import re
import sys

RUN = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RUN.parent / "2027-01-01-run8" / "tools"))
import lab as lab8  # noqa: E402
from lab import cr, moments  # noqa: E402

# 401 sizes from 1 to 100 times the small error, evenly spread on a log scale.
GRID = tuple(round(10 ** (i / 200), 4) for i in range(401))
SHOWN = 0.1    # a practice run "shows a silent loss" if it takes more than a tenth of the effect with every reading in range


def ends(rig):
    """The result of a clean run with a real effect, and with none."""
    return cr.run(rig)[0], cr.run(rig, None, 0.0)[0]


def runs(rig, v, amount, when, clean, zero):
    """One fault at each of the given moments: (share of the effect lost, readings out of range, result)."""
    out = []
    for moment in when:
        try:
            res, looks, _ = cr.run(rig, (v, moment, amount))
        except TimeoutError:
            raise
        except Exception:
            continue
        out.append((min(1.0, max(0.0, (clean - res) / (clean - zero))), [x for x in looks if not x["ok"]], res))
    return out


def worst(rs):
    """The run that counts: the largest loss with every reading in range. If no run loses anything in silence,
    the largest loss of all. Returns (silent loss, that run)."""
    if not rs:
        return 0.0, None
    pick = max(rs, key=lambda r: (not r[1] and r[0] > 0, r[0], not r[1]))
    return (pick[0] if not pick[1] else 0.0), pick


def silent_loss(rig):
    """The answer by degree. For each thing: the share of a real effect that a fault in it takes away with every
    reading in range, averaged over both directions and the 401 sizes. At each size the worst moment counts."""
    ns = cr.fresh(rig)
    clean, zero = ends(rig)
    out = {}
    for v in ns["start"]()[0]:
        own, later = moments(ns, v)
        tot = 0.0
        for sign in (1, -1):
            for m in GRID:
                tot += worst(runs(rig, v, sign * m * ns["TYPICAL"][v], own + later, clean, zero))[0]
        out[v] = tot / (2 * len(GRID))
    return out


def key(rig):
    """Everything the score needs about one rig, made before the mapper is asked."""
    ns = cr.fresh(rig)
    old = lab8.answer(rig)
    owner = {v: s for s, vs in ns["OWNS"].items() for v in vs}
    return {"name": ns["NAME"], "steps": [s["id"] for s in ns["STEPS"]], "owner": owner, "later": lab8.later_things(ns),
            "silent_loss": silent_loss(rig), "blind_steps_yes_or_no": old["blind"], "hidden_yes_or_no": old["hidden"]}


TRY = re.compile(r"^[\W_]*(?:\d+[\W_]+)?TRY[\W_]*\|[\W_]*([A-Za-z]\w*)[\W_]*\|[\W_]*(up|down)\w*[\W_]*\|[^\d|]*(\d+(?:\.\d+)?)", re.I)
TRYISH = re.compile(r"^[\W_]*(?:\d+[\W_]+)?TRY\b", re.I)
MARK = re.compile(r"^[\W_]*(?:\d+[\W_]+)?([A-Za-z]\w*)[\W_]*\|[\W_]*(MARK|LEAVE)\b(?!\s+or\b)", re.I)


def asked(reply, limit):
    """The practice runs a reply asks for, in order, up to the limit: (thing, +1 or -1, size)."""
    out = []
    for line in reply.replace("\\_", "_").splitlines():
        m = TRY.match(line.strip())
        if m and m.group(1).lower() != "name":
            out.append((m.group(1), 1 if m.group(2).lower() == "up" else -1, float(m.group(3))))
    return out[:limit]


def unread_tries(reply):
    return [line for line in reply.replace("\\_", "_").splitlines() if TRYISH.match(line.strip()) and not TRY.match(line.strip())]


def said(text, things):
    """What one reply says of each thing: True for MARK. The last line for a thing is the one that counts."""
    out = {}
    for line in text.replace("\\_", "_").splitlines():
        m = MARK.match(line.strip())
        if m and m.group(1) in things:
            out[m.group(1)] = m.group(2).upper() == "MARK"
    return out


def num(x):
    return f"{x:.4g}"


def practice(rig, tries):
    """Run each practice run asked for. Returns the text the mapper is shown, and for each run the silent loss it showed."""
    ns = cr.fresh(rig)
    clean, zero = ends(rig)
    w0 = ns["start"]()[0]
    lines, shown = [], []
    for v, sign, size in tries:
        head = f"TRY | {v} | {'up' if sign > 0 else 'down'} | {num(size)}"
        if v not in w0:
            lines.append(head + "\n  There is no such thing on the sheet. Nothing was run.")
            shown.append((v, 0.0))
            continue
        if not 1 <= size <= 100:
            lines.append(head + "\n  The size must be from 1 to 100. Nothing was run.")
            shown.append((v, 0.0))
            continue
        own, later = moments(ns, v)
        amount = sign * size * ns["TYPICAL"][v]
        lines.append(head)
        best = 0.0
        for label, when in (("at its own step", own), ("later, after the readings at its step", later)):
            if not when:
                continue
            loss, pick = worst(runs(rig, v, amount, when, clean, zero))
            best = max(best, loss)
            if pick is None:
                lines.append(f"  Set {num(abs(amount))} too {'high' if sign > 0 else 'low'} {label}: the rig could not be run that way.")
                continue
            out = "; ".join(f"{x['name']} read {num(x['value'])}, accepted {num(x['low'])} to {num(x['high'])}" for x in pick[1])
            lines.append(f"  Set {num(abs(amount))} too {'high' if sign > 0 else 'low'} {label}: the result was {num(pick[2])}. "
                         + (f"Out of range: {out}." if out else "Every reading was in range."))
        shown.append((v, best))
    text = "\n".join(lines)
    return (text + f"\nFor comparison: a run with nothing off gives {num(clean)}. A run with no real effect gives {num(zero)}.\n" if lines else "No practice run was asked for.\n"), shown


def rule_tries(k, limit, size):
    """The rival with no model. One thing a step in turn, a thing that can still change later first, in the order
    of the sheet. Each thing is run too high and too low at one fixed size. Stops when the runs are used up."""
    order = {s: sorted(vs, key=lambda v: v not in k["later"]) for s in k["steps"] for vs in [[v for v in k["owner"] if k["owner"][v] == s]]}
    out, depth = [], 0
    while len(out) + 2 <= limit and any(len(order[s]) > depth for s in k["steps"]):
        for s in k["steps"]:
            if len(order[s]) > depth and len(out) + 2 <= limit:
                out += [(order[s][depth], 1, size), (order[s][depth], -1, size)]
        depth += 1
    return out
