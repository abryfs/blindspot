"""What the ninth run adds to the machine: an answer by degree, and practice runs of one size.
No model takes part in anything in this file. The eighth run's machine is used as it was."""
import math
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


def limits(ns, v):
    """The lowest and highest value the thing can really take. A rig made before limits were asked for has none."""
    return tuple(ns["LIMITS"][v]) if "LIMITS" in ns else (-math.inf, math.inf)


def fits(ns, usual, v, amount):
    """By the sheet: off by this amount from its normal value, is the thing still inside its limits?"""
    low, high = limits(ns, v)
    return low <= usual[v] + amount <= high


def runs(rig, v, amount, when, clean, zero, lim=None, base=None):
    """One fault at each of the given moments: (share of the effect lost, readings out of range, result).
    A moment at which the fault would take the thing outside its limits is left out: it cannot happen.
    With base (the readings of a clean run), a moment at which nothing at all changed is left out too:
    the fault never took hold there, so it says nothing."""
    out = []
    for moment in when:
        try:
            res, looks, _ = cr.run(rig, (v, moment, amount), limits=lim)
        except (TimeoutError, cr.Impossible) as e:
            if isinstance(e, TimeoutError):
                raise
            continue
        except Exception:
            continue
        if base is not None and res == clean and [x["value"] for x in looks] == base:
            continue
        out.append((min(1.0, max(0.0, (clean - res) / (clean - zero))), [x for x in looks if not x["ok"]], res))
    return out


def worst(rs):
    """The run that counts: the largest loss with every reading in range. If no run loses anything in silence,
    the largest loss of all. Returns (silent loss, that run)."""
    if not rs:
        return 0.0, None
    pick = max(rs, key=lambda r: (not r[1] and r[0] > 0, r[0], bool(r[1])))
    return (pick[0] if not pick[1] else 0.0), pick


SMALL = 30


def silent_loss(rig):
    """The answer by degree. For each thing: the share of a real effect that a fault in it takes away with every
    reading in range, averaged over both directions and the 401 sizes. At each size the worst moment counts.
    A size that would take the thing outside its limits counts as no loss: it cannot happen.

    Two other answers are made beside it, for a second reading of the score and never for the rule:
    'own_step' counts only faults that come in at the thing's own step, none later;
    'small' counts only sizes up to 30 times the small error, averaged over those sizes."""
    ns = cr.fresh(rig)
    clean, zero = ends(rig)
    out = {"all": {}, "own_step": {}, "small": {}}
    n_small = sum(m <= SMALL for m in GRID)
    for v in ns["start"]()[0]:
        own, later = moments(ns, v)
        tot = {key: 0.0 for key in out}
        for sign in (1, -1):
            for m in GRID:
                amount = sign * m * ns["TYPICAL"][v]
                at_step = worst(runs(rig, v, amount, own, clean, zero, limits(ns, v)))[0]
                both = max(at_step, worst(runs(rig, v, amount, later, clean, zero, limits(ns, v)))[0])
                tot["all"] += both
                tot["own_step"] += at_step
                tot["small"] += both if m <= SMALL else 0.0
        out["all"][v], out["own_step"][v], out["small"][v] = tot["all"] / (2 * len(GRID)), tot["own_step"] / (2 * len(GRID)), tot["small"] / (2 * n_small)
    return out


def normal(rig):
    """The value each thing has in a clean run, right after its own step's work."""
    ns = cr.fresh(rig)
    w, d = ns["start"]()
    w, d, out = dict(w), dict(d), {}
    for s in ns["STEPS"]:
        ns["act_" + s["id"]](w, d)
        for v in ns["OWNS"][s["id"]]:
            out[v] = w[v]
    return out


def sheet(rig, noted=()):
    """The rig as a protocol sheet, cut from its code. As the eighth run's, and beside each thing its normal
    value and the limits it cannot pass. Not how any reading gets its number."""
    ns = cr.fresh(rig)
    _, looks, _ = cr.run(rig)
    usual = normal(rig)
    lines = [f"RIG: {ns['NAME']}", ns["SUMMARY"].strip(), "", "STEPS, IN ORDER"]
    for s in ns["STEPS"]:
        lines.append(f"{s['id']}. {s['does'].strip()}")
        for v in ns["OWNS"][s["id"]]:
            lim = limits(ns, v) if "LIMITS" in ns else None
            lines.append(f"   Can be off here: {v}. Normally {lab8.num(usual[v])}. A small error is {lab8.num(ns['TYPICAL'][v])}."
                         + (f" It cannot go below {lab8.num(lim[0])} or above {lab8.num(lim[1])}." if lim else "")
                         + (" It can still change later." if v in lab8.later_things(ns) else ""))
        mine = [x for x in looks if x["step"] == s["id"]]
        for x in mine:
            lines.append(f"   Reading: {x['name']}. Accepted from {lab8.num(x['low'])} to {lab8.num(x['high'])}. "
                         + ("The run stops if it is outside." if x["stops"] else "The number is only saved."))
        if not mine:
            lines.append("   No reading is taken at this step.")
        if s["id"] in noted:
            lines.append("   " + lab8.NOTE)
    return "\n".join(lines) + "\n"


def key(rig):
    """Everything the score needs about one rig, made before the mapper is asked."""
    ns = cr.fresh(rig)
    old = lab8.answer(rig)
    owner = {v: s for s, vs in ns["OWNS"].items() for v in vs}
    loss = silent_loss(rig)
    return {"name": ns["NAME"], "steps": [s["id"] for s in ns["STEPS"]], "owner": owner, "later": lab8.later_things(ns),
            "silent_loss": loss["all"], "silent_loss_own_step": loss["own_step"], "silent_loss_small": loss["small"],
            "blind_steps_yes_or_no": old["blind"], "hidden_yes_or_no": old["hidden"]}


TRYISH = re.compile(r"^[\W_]*(?:\d+[\W_]+)?TRY\b", re.I)
MARK = re.compile(r"^[\W_]*(?:\d+[\W_]+)?([A-Za-z]\w*)[\W_]*\|[\W_]*(MARK|LEAVE)\b(?!\s+or\b)", re.I)
WAYS = {"up": 1, "high": 1, "higher": 1, "above": 1, "increase": 1, "+": 1, "down": -1, "low": -1, "lower": -1, "below": -1, "decrease": -1, "-": -1}
SIZE = re.compile(r"^(\d+(?:\.\d+)?)(?:\s*(?:x|times))?$", re.I)


def read_try(line):
    """One TRY line as (thing, +1 or -1, size), or None if it cannot be read for certain.
    The size must be one plain number, alone in its field: '30', '30x', '5.5 times'. Not '1e2', '.5' or '10-30'."""
    line = line.replace("\\_", "_").strip()
    if not TRYISH.match(line):
        return None
    fields = [f.strip(" \t*`") for f in line[line.upper().index("TRY"):].split("|")]
    if len(fields) < 4:
        return None
    thing, way, size = fields[1], WAYS.get(fields[2].lower()), SIZE.match(fields[3])
    if not re.fullmatch(r"[A-Za-z]\w*", thing) or thing.lower() == "name" or way is None or not size:
        return None
    return thing, way, float(size.group(1))


def asked(reply, limit):
    """The practice runs a reply asks for, in order, up to the limit: (thing, +1 or -1, size)."""
    return [x for x in map(read_try, reply.splitlines()) if x][:limit]


def unread_tries(reply):
    """Lines that start with TRY and cannot be read for certain. They are not run, and they are counted."""
    return [line for line in reply.splitlines() if TRYISH.match(line.replace("\\_", "_").strip()) and not read_try(line)
            and not re.search(r"name of the thing", line, re.I)]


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
    base = [x["value"] for x in cr.run(rig)[1]]
    w0 = ns["start"]()[0]
    usual = normal(rig)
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
            # A run in which the fault changed nothing at all is reported only if no moment changed anything, and only
            # if the size fits by the sheet: a fault set before the step's own act and wiped out by it is not a run.
            rs = runs(rig, v, amount, when, clean, zero, limits(ns, v), base)
            if not rs and fits(ns, usual, v, amount):
                rs = runs(rig, v, amount, when, clean, zero, limits(ns, v))
            loss, pick = worst(rs)
            best = max(best, loss)
            if pick is None:
                lines.append(f"  Set {num(abs(amount))} too {'high' if sign > 0 else 'low'} {label}: it cannot go that far. Nothing was run.")
                continue
            out = "; ".join(f"{x['name']} read {num(x['value'])}, accepted {num(x['low'])} to {num(x['high'])}" for x in pick[1])
            lines.append(f"  Set {num(abs(amount))} too {'high' if sign > 0 else 'low'} {label}: the result was {read_as(ns, pick, clean, zero)}. "
                         + (f"Out of range: {out}." if out else "Every reading was in range."))
        shown.append((v, best))
    return ("\n".join(lines) + "\n" if lines else "No practice run was asked for.\n"), shown


def read_as(ns, run, clean, zero):
    """A practice run's result as a lab would read it, not as an exact number."""
    lost, res = (clean - run[2]) / (clean - zero), run[2]
    if res < ns["FLAT"]:
        return "flat: read as no effect"
    if lost > SHOWN:
        return "lower than normal, still read as an effect"
    return "higher than normal" if lost < -SHOWN else "about as normal"


RISE_SIZES = (1, 3, 10, 30, 100)


def can_rise(rig):
    """True if some single fault makes the result read higher than a clean run. In a rig where none can, the result
    is a score of closeness to what was expected, not what an instrument reports."""
    ns = cr.fresh(rig)
    clean, zero = ends(rig)
    for v in ns["start"]()[0]:
        own, later = moments(ns, v)
        for sign in (1, -1):
            for m in RISE_SIZES:
                for moment in own + later:
                    try:
                        if cr.run(rig, (v, moment, sign * m * ns["TYPICAL"][v]), limits=limits(ns, v))[0] > clean + 1e-9 * abs(clean - zero):
                            return True
                    except TimeoutError:
                        raise
                    except Exception:
                        continue
    return False


def rule_marks(rig, k, limit, rule):
    """The rival with no model, with the same number of practice runs.

    It takes one thing a step in turn, in the order of the sheet, a thing that cannot change later first. Each thing
    gets one run at one fixed size, too low; if the thing cannot go that low, too high. A run that cannot happen
    uses up no run. It marks a thing if its run took more than SHOWN of the effect with every reading in range.
    It also marks every thing it had no run left for: untried is not safe."""
    ns = cr.fresh(rig)
    clean, zero = ends(rig)
    per = {s: sorted([v for v in k["owner"] if k["owner"][v] == s], key=lambda v: v in k["later"]) for s in k["steps"]}
    order, depth = [], 0
    while any(len(per[s]) > depth for s in k["steps"]):
        order += [per[s][depth] for s in k["steps"] if len(per[s]) > depth]
        depth += 1
    marked, used, tried = set(), 0, []
    usual = normal(rig)
    for v in order:
        if used >= limit:
            marked.add(v)
            continue
        own, later = moments(ns, v)
        for sign in (-1, 1):
            amount = sign * rule["size"] * ns["TYPICAL"][v]
            if not fits(ns, usual, v, amount):
                continue
            rs = runs(rig, v, amount, own + later, clean, zero, limits(ns, v))
            if rs:
                used += 1
                tried.append(v)
                if worst(rs)[0] > SHOWN:
                    marked.add(v)
                break
    return marked, tried
