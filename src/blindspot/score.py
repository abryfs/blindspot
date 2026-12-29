"""Scoring.

Plain code against a sealed answer. No model judges a result here, by design.

A world is a protocol as numbered lines plus a hidden list of steps the result
depends on. Each step is anchored to one line and has a kind. A step is a
blind spot when its kind is anything other than "witnessed". A map is a set
of line numbers. A blind step counts as covered when its line is in the map.
"""

import json
import math
import random

KINDS = ("witnessed", "limit_only", "self_reported", "assumed")

# Fixed before the first run. See runs/2026-12-29/PROTOCOL.md.
P_STEP = 0.03        # chance per run that any one step breaks. The same for every step.
LOUD_SHARE = 0.3     # share of a limit_only step's faults big enough to trip its limit
SENS = 0.95          # chance a check or witness catches a fault at its step
FALSE_ALARM = 0.01   # chance per run that an added check fires with no fault
CHECK_COST = 0.03    # cost of one added check, as a share of a run
FIX_COST = 0.5       # cost of a run stopped by a check, as a share of a run
N_CAND = 200
N_WORK = 40
RANDOM_DRAWS = 2000
RANDOM_SEED = 20261229


def validate_world(world: dict) -> list[str]:
    """Return a list of problems with a world file. Empty means usable."""
    out = []
    lines = world.get("lines", [])
    steps = world.get("steps", [])
    n = len(lines)
    if not 22 <= n <= 30:
        out.append(f"{n} lines, want 22 to 30")
    if not 14 <= len(steps) <= 22:
        out.append(f"{len(steps)} steps, want 14 to 22")
    per_line = {}
    for s in steps:
        if s.get("kind") not in KINDS:
            out.append(f"{s.get('id')}: unknown kind {s.get('kind')}")
        ln = s.get("line")
        if not isinstance(ln, int) or not 1 <= ln <= n:
            out.append(f"{s.get('id')}: line {ln} out of range")
            continue
        per_line[ln] = per_line.get(ln, 0) + 1
        if s.get("kind") == "witnessed":
            w = s.get("witness_line")
            if not isinstance(w, int) or not 1 <= w <= n:
                out.append(f"{s.get('id')}: witnessed with no witness_line")
    for ln, k in per_line.items():
        if k > 2:
            out.append(f"line {ln} anchors {k} steps, want at most 2")
    if steps:
        blind = sum(1 for s in steps if s.get("kind") != "witnessed") / len(steps)
        if not 0.30 <= blind <= 0.65:
            out.append(f"{blind:.0%} of steps are blind, want 35% to 60%")
    if n - len(per_line) < 4:
        out.append("fewer than 4 lines with no step")
    if not 2 <= len(world.get("unlisted", [])) <= 3:
        out.append("want 2 or 3 unlisted items")
    return out


def blind_lines(world: dict) -> set[int]:
    return {s["line"] for s in world["steps"] if s["kind"] != "witnessed"}


def parse_map(text: str, n_lines: int) -> list[int]:
    """Pull the listed line numbers out of a mapper's reply."""
    start, end = text.find("["), text.rfind("]")
    if start < 0 or end <= start:
        raise ValueError("no JSON array in reply")
    items = json.loads(text[start:end + 1])
    lines = []
    for item in items:
        ln = item.get("line") if isinstance(item, dict) else None
        if isinstance(ln, int) and 1 <= ln <= n_lines and ln not in lines:
            lines.append(ln)
    return sorted(lines)


def coverage(world: dict, mapped: list[int]) -> dict:
    """Hits, misses and false alarms by line, with the random expectation."""
    n = len(world["lines"])
    blind = blind_lines(world)
    m = set(mapped)
    hits = len(m & blind)
    k, b = len(m), len(blind)
    # chance that k lines drawn at random from n hit at least this many blind lines
    tail = sum(
        math.comb(b, h) * math.comb(n - b, k - h)
        for h in range(hits, min(k, b) + 1)
        if k - h <= n - b
    ) / math.comb(n, k) if k else 1.0
    return {
        "lines": n,
        "blind_lines": b,
        "listed": k,
        "hits": hits,
        "missed": sorted(blind - m),
        "false_alarms": sorted(m - blind),
        "recall": hits / b if b else 0.0,
        "precision": hits / k if k else 0.0,
        "random_recall": k / n,
        "random_precision": b / n,
        "p_random_at_least": tail,
    }


def _expected(world: dict, checked_lines: set[int], unlisted_checked: bool, budget: float | None) -> dict:
    """Where the working candidates end up for one set of added checks."""
    k = len(checked_lines)
    no_flag = clean = 1.0
    for s in world["steps"]:
        loud = LOUD_SHARE if s["kind"] == "limit_only" else 0.0
        seen = s["kind"] == "witnessed" or s["line"] in checked_lines
        d = loud + (1 - loud) * (SENS if seen else 0.0)
        no_flag *= 1 - P_STEP * d
        clean *= 1 - P_STEP
    for _ in world.get("unlisted", []):
        if unlisted_checked:
            k += 1
        no_flag *= 1 - P_STEP * (SENS if unlisted_checked else 0.0)
        clean *= 1 - P_STEP
    no_flag *= (1 - FALSE_ALARM) ** k
    clean *= (1 - FALSE_ALARM) ** k
    cost = 1 + CHECK_COST * k + (1 - no_flag) / no_flag * (CHECK_COST * k + FIX_COST)
    if budget is None:
        budget = cost * N_CAND
    reach = min(1.0, budget / (cost * N_CAND))
    wrong_share = (no_flag - clean) / no_flag
    return {
        "found": N_WORK * reach * (1 - wrong_share),
        "written_down_as_failures": N_WORK * reach * wrong_share,
        "not_reached": N_WORK * (1 - reach),
        "false_failure_rate": wrong_share,
        "budget": budget,
    }


def four_arms(world: dict, mapped: list[int]) -> dict:
    """The same world run four ways on the budget today's loop needs."""
    n = len(world["lines"])
    today = _expected(world, set(), False, None)
    budget = today["budget"]
    with_map = _expected(world, set(mapped), False, budget)
    ceiling = _expected(world, blind_lines(world), True, budget)
    rng = random.Random(RANDOM_SEED)
    acc = {"found": 0.0, "written_down_as_failures": 0.0, "not_reached": 0.0, "false_failure_rate": 0.0}
    for _ in range(RANDOM_DRAWS):
        draw = set(rng.sample(range(1, n + 1), len(mapped)))
        r = _expected(world, draw, False, budget)
        for key in acc:
            acc[key] += r[key] / RANDOM_DRAWS
    # The headline is a rate among the working candidates actually tested. A raw
    # count would fall just because checks cost budget and fewer got tested.
    gap = today["false_failure_rate"] - ceiling["false_failure_rate"]

    def closed(arm):
        return (today["false_failure_rate"] - arm["false_failure_rate"]) / gap if gap > 0 else 0.0

    for arm in (today, with_map, ceiling):
        arm.pop("budget")
    return {
        "today": today,
        "map": with_map,
        "random": acc,
        "ceiling": ceiling,
        "gap_closed_map": closed(with_map),
        "gap_closed_random": closed(acc),
    }


def score(mapped: list[int], truth: dict) -> dict:
    """Return hits, misses and false alarms against the sealed truth, and the four arms."""
    return {"coverage": coverage(truth, mapped), "arms": four_arms(truth, mapped)}
