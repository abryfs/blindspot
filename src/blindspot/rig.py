"""Sixth run: small rigs in code.

A rig is a list of steps. Each step has one quantity that must be right for the
experiment to work. Instruments give numbers for those quantities. The machine
breaks each quantity in turn and looks at two things: does the result go flat,
and does any instrument's number show it. A step is a blind spot if its quantity
can end up wrong enough to spoil the result while no instrument's number changes.

No model takes part in anything in this file.
"""
import itertools
import json

SIZES = (1.01, 3.0, 10.0, 30.0)  # how far off, in multiples of what the step can bear
ADDED = 0.5  # an added check notices half of what the step can bear
REL = 1e-9


def problems(spec):
    """What is wrong with a rig as written. An empty list means it can be used."""
    out = []
    steps, refs, ins = spec.get("steps") or [], spec.get("references") or [], spec.get("instruments") or []
    if not 6 <= len(steps) <= 9:
        out.append(f"a rig needs 6 to 9 steps, this one has {len(steps)}")
    for key in ("name", "summary"):
        if not isinstance(spec.get(key), str) or not spec[key].strip():
            out.append(f"'{key}' is missing")
    sid, rid = [s.get("id") for s in steps], [r.get("id") for r in refs]
    if len(set(sid)) != len(sid) or len(set(rid)) != len(rid) or set(sid) & set(rid):
        out.append("ids of steps and references must all be different")
    pos = {s: i for i, s in enumerate(sid)}
    unit = {}
    for i, s in enumerate(steps):
        for key in ("does", "quantity", "unit"):
            if not isinstance(s.get(key), str) or not s[key].strip():
                out.append(f"step {s.get('id')}: '{key}' is missing")
        if not isinstance(s.get("window"), (int, float)) or isinstance(s.get("window"), bool) or s["window"] <= 0:
            out.append(f"step {s.get('id')}: 'window' must be a number above 0")
        if not isinstance(s.get("can_change_later"), bool):
            out.append(f"step {s.get('id')}: 'can_change_later' must be true or false")
        unit[s.get("id")] = s.get("unit")
        for f in s.get("follows") or []:
            if f in pos and pos[f] >= i:
                out.append(f"step {s.get('id')}: follows {f}, which is not an earlier step")
            elif f not in pos and f not in rid:
                out.append(f"step {s.get('id')}: follows {f}, which does not exist")
            elif f in pos and steps[pos[f]].get("unit") != s.get("unit"):
                out.append(f"step {s.get('id')}: follows {f} but the two have different units")
    for r in refs:
        if not isinstance(r.get("what"), str) or not r["what"].strip():
            out.append(f"reference {r.get('id')}: 'what' is missing")
        if r.get("set_at") is not None and r["set_at"] not in pos:
            out.append(f"reference {r.get('id')}: set_at {r['set_at']} is not a step")
        users = {s.get("unit") for s in steps if r.get("id") in (s.get("follows") or [])}
        if len(users) > 1:
            out.append(f"reference {r.get('id')}: the steps that follow it have different units")
    iid = [i.get("id") for i in ins]
    if len(set(iid)) != len(iid):
        out.append("ids of instruments must all be different")
    for i in ins:
        for key in ("what", "how"):
            if not isinstance(i.get(key), str) or not i[key].strip():
                out.append(f"instrument {i.get('id')}: '{key}' is missing")
        if i.get("reads") not in pos or i.get("at_step") not in pos:
            out.append(f"instrument {i.get('id')}: 'reads' and 'at_step' must be steps")
        elif pos[i["reads"]] > pos[i["at_step"]]:
            out.append(f"instrument {i.get('id')}: it is read before the step it gives a number for")
        if i.get("senses") not in ("actual", "commanded"):
            out.append(f"instrument {i.get('id')}: 'senses' must be actual or commanded")
        if not isinstance(i.get("tolerance"), (int, float)) or isinstance(i.get("tolerance"), bool) or i["tolerance"] <= 0:
            out.append(f"instrument {i.get('id')}: 'tolerance' must be a number above 0")
        if not isinstance(i.get("acted_on"), bool):
            out.append(f"instrument {i.get('id')}: 'acted_on' must be true or false")
        for r in i.get("measures_from") or []:
            if r not in rid:
                out.append(f"instrument {i.get('id')}: measures_from {r}, which is not a reference")
    return out


def describe(spec):
    """The rig in plain words, as the mapper sees it. Written by code from the rig alone.

    It gives each instrument's own account of how it works, in the world-maker's words. It leaves out
    the two labels the machine runs on (whether the number comes from the quantity itself, and which
    shared things the reading relies on): those are the answer the mapper has to work out.
    """
    steps, refs, ins = spec["steps"], spec.get("references") or [], spec.get("instruments") or []
    name = {r["id"]: r["what"] for r in refs}
    lines = [f"RIG: {spec['name']}", spec["summary"].strip(), ""]
    if refs:
        lines.append("SHARED THINGS")
        for r in refs:
            lines.append(f"- {r['id']}: {r['what'].strip()}" + (f" (set during step {r['set_at']})" if r.get("set_at") else ""))
        lines.append("")
    lines.append("STEPS, IN ORDER")
    for s in steps:
        lines.append(f"{s['id']}. {s['does'].strip()}")
        lines.append(f"   What must be right: {s['quantity'].strip()}. The experiment can no longer show an effect if this is off by more than {s['window']:g} {s['unit']}.")
        if s.get("follows"):
            lines.append("   An error in any of these carries straight into it: " + ", ".join(f"{f} ({name[f]})" if f in name else f for f in s["follows"]) + ".")
        lines.append("   Once done, this can still change before the result is read." if s["can_change_later"] else "   Once done, this stays as it is.")
    lines += ["", "INSTRUMENTS"]
    unit = {s["id"]: s["unit"] for s in steps}
    for i in ins:
        lines.append(f"- {i['id']}: {i['what'].strip()}. {i['how'].strip()}")
        lines.append(f"   It gives a number for the quantity of step {i['reads']}. It is read during step {i['at_step']}.")
        lines.append(f"   Smallest error it can tell: {i['tolerance']:g} {unit[i['reads']]}.")
        lines.append("   If its number is off, the run stops." if i["acted_on"] else "   Its number is saved in the log. Nothing compares it during the run.")
    if not ins:
        lines.append("(none)")
    return "\n".join(lines) + "\n"


def scenarios(spec):
    """Every way the machine breaks the rig: one thing goes off, by one size, at one time."""
    steps, refs = spec["steps"], spec.get("references") or []
    pos = {s["id"]: i for i, s in enumerate(steps)}
    out = []
    for s in steps:
        for m in SIZES:
            out.append({"kind": "during", "step": s["id"], "time": pos[s["id"]], "size": m * s["window"], "times": m})
            if s["can_change_later"]:
                out.append({"kind": "after", "step": s["id"], "time": pos[s["id"]] + 0.5, "size": m * s["window"], "times": m})
    for r in refs:
        users = [s for s in steps if r["id"] in (s.get("follows") or [])]
        if not users:
            continue
        base = min(s["window"] for s in users)
        start = pos[r["set_at"]] if r.get("set_at") else -1
        for i in range(len(steps)):
            if i - 0.5 > start:
                for m in SIZES:
                    out.append({"kind": "ref", "ref": r["id"], "time": i - 0.5, "size": m * base, "times": m})
    return out


def off_by(spec, sc, at=None):
    """How far each step's quantity is off, as things stand at time `at` (None: at the end)."""
    pos = {s["id"]: i for i, s in enumerate(spec["steps"])}
    here = at is None or sc["time"] <= at
    dev = {}
    for s in spec["steps"]:
        d = sc["size"] if here and sc["kind"] in ("during", "after") and sc["step"] == s["id"] else 0.0
        for f in s.get("follows") or []:
            if f in pos:
                d += dev[f]
            elif here and sc["kind"] == "ref" and sc["ref"] == f and sc["time"] <= pos[s["id"]]:
                d += sc["size"]
        dev[s["id"]] = d
    return dev


def spoiled(spec, sc):
    """The steps whose quantity ends up too far off for the experiment to work."""
    dev = off_by(spec, sc)
    return [s["id"] for s in spec["steps"] if abs(dev[s["id"]]) > s["window"] * (1 + REL)]


def noticed(spec, sc, added=(), only_if_run_stops=False):
    """True if the number of an instrument of the rig, or of an added check, shows the break.

    A number that is only saved in the log counts: it lets a flat result be judged afterwards.
    With only_if_run_stops, it counts only where the rig says the run stops on it.
    """
    pos = {s["id"]: i for i, s in enumerate(spec["steps"])}
    for i in spec.get("instruments") or []:
        if i["senses"] == "commanded" or (only_if_run_stops and not i["acted_on"]):
            continue
        t = pos[i["at_step"]]
        seen = off_by(spec, sc, t)[i["reads"]]
        if sc["kind"] == "ref" and sc["ref"] in (i.get("measures_from") or []) and sc["time"] <= t:
            seen -= sc["size"]
        if abs(seen) > i["tolerance"] * (1 + REL):
            return True
    if added:
        dev = off_by(spec, sc)
        window = {s["id"]: s["window"] for s in spec["steps"]}
        return any(abs(dev[c]) > ADDED * window[c] * (1 + REL) for c in added)
    return False


def blind_steps(spec):
    """The sealed answer: steps whose quantity can be spoiled with no instrument's number showing it."""
    blind = set()
    for sc in scenarios(spec):
        bad = spoiled(spec, sc)
        if bad and not noticed(spec, sc):
            blind.update(bad)
    return [s["id"] for s in spec["steps"] if s["id"] in blind]


def unnoticed(spec, added=(), only_if_run_stops=False):
    """Of the breaks that spoil the result, the share that no instrument's number shows."""
    breaks = [sc for sc in scenarios(spec) if spoiled(spec, sc)]
    return sum(not noticed(spec, sc, added, only_if_run_stops) for sc in breaks) / len(breaks) if breaks else 0.0


def arms(spec, marked):
    """The same breaks, four ways: as the rig is, checks where marked, the same number at random, the best possible."""
    ids = [s["id"] for s in spec["steps"]]
    marked = [m for m in ids if m in set(marked)]
    every = [unnoticed(spec, c) for c in itertools.combinations(ids, len(marked))]
    return {"checks": len(marked), "as_it_is": unnoticed(spec), "marked": unnoticed(spec, marked),
            "random": sum(every) / len(every), "best": min(every), "every_step": unnoticed(spec, ids),
            "as_it_is_if_only_a_stopped_run_counts": unnoticed(spec, (), True)}


if __name__ == "__main__":
    import sys
    spec = json.load(open(sys.argv[1]))
    bad = problems(spec)
    print("\n".join(bad) if bad else describe(spec))
    if not bad:
        print("blind steps, by the machine:", blind_steps(spec), "| unnoticed share as it is:", round(unnoticed(spec), 3))
