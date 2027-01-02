"""Checks the tenth run's machine against a hand-made rig whose answers are worked out by hand.

    python selftest10.py

The rig: a volume, a bath temperature, a dose and a reader gain.
- The volume is weighed. More than 30 small errors off is shown. Low by 25 to 30 loses a quarter or more of the
  effect and still reads as an effect: in between. Anything else is sound. No fault in the volume spoils the run.
- The bath must stay within 8 small errors or the effect is gone. Its display is read once, at the warming step,
  and shows only more than 14 small errors. The bath can still change later. So every size over 8 spoils in
  silence at some moment, and only a check at the last step sees them all.
- The dose is set afresh by the warming step's own work. A fault set before that is wiped out and is not a run.
  Low by more than 50 small errors reads flat. Low by 25 to 50 is in between.
- The gain is never read. More than 50 small errors low reads flat. High never hides an effect.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lab10  # noqa: E402
import unnamed10  # noqa: E402
from lab10 import cr, lab9, moments  # noqa: E402

RIG = '''
NAME = "Hand-made"
SUMMARY = "A reagent is added, the tube is warmed, and a reader gives the result."
STEPS = [{"id": "s1", "does": "Add the reagent"}, {"id": "s2", "does": "Warm the tube"}, {"id": "s3", "does": "Read the tube"}]
def start():
    return {"vol": 10.0, "temp": 37.0, "dose": 5.0, "gain": 1.0}, {}
OWNS = {"s1": ["vol"], "s2": ["temp", "dose"], "s3": ["gain"]}
TYPICAL = {"vol": 0.1, "temp": 0.5, "dose": 0.05, "gain": 0.01}
LIMITS = {"vol": (0.0, 20.0), "temp": (0.0, 100.0), "dose": (0.0, 10.0), "gain": (0.0, 2.0)}
DRIFTS = ["temp"]
def act_s1(w, d):
    pass
def check_s1(w, d, look):
    look("tube weighed", w["vol"], 7.0, 13.0)
def act_s2(w, d):
    w["dose"] = 5.0
def check_s2(w, d, look):
    look("bath display", w["temp"], 30.0, 44.0)
def act_s3(w, d):
    pass
def check_s3(w, d, look):
    check_s1(w, d, look)
def result(w, d, effect):
    warm = 1.0 if 33.0 <= w["temp"] <= 41.0 else 0.0
    return effect * (w["vol"] / 10.0) * warm * min(1.0, w["dose"] / 5.0) * w["gain"]
FLAT = 0.5
'''

rig = cr.load(RIG)
ns = cr.fresh(rig)
cs = lab10.cases(rig)
k = lab10.key(rig, cs)
S = lab10.SIZES
inf = math.inf
near = lambda a, b, tol=1e-9: abs(a - b) <= tol


def count(test):
    return sum(1 for m in S if test(m))


# The trace: the last step's check calls the first step's check. That is still one snapshot a step.
assert len(lab10.traced(rig)[2]) == 3

# The volume.
v = k["things"]["vol"]
assert v["spoiled"] == 0 and v["between"] == count(lambda m: 25 <= m <= 30), v
assert v["sound"] == count(lambda m: m < 25) + count(lambda m: m <= 30) and v["shown"] == 2 * count(lambda m: m > 30), v

# The bath: every size over 8 spoils in silence, up or down, as far as its limits go (74 small errors down).
up, down = count(lambda m: m > 8), count(lambda m: 8 < m <= 74)
t = k["things"]["temp"]
assert t["spoiled"] == up + down and t["sound"] == 2 * count(lambda m: m <= 8) and t["cannot"] == count(lambda m: m > 74), t
assert t["spoils_from"] == {"up": min(m for m in S if m > 8), "down": min(m for m in S if m > 8)}

# The dose: only the fault left by the step's own work is a run. One moment, not four.
d = k["things"]["dose"]
assert all(c["possible"] == 1 and sum(r["n"] for r in c["runs"]) == 1 for c in cs if c["thing"] == "dose")
assert d["spoiled"] == count(lambda m: m > 50) and d["between"] == count(lambda m: 25 <= m <= 50), d
assert d["sound"] == count(lambda m: m < 25) + len(S), d

# The gain.
g = k["things"]["gain"]
assert g["spoiled"] == count(lambda m: m > 50) and g["between"] == count(lambda m: 25 <= m <= 50) and g["sound"] == count(lambda m: m < 25) + len(S), g
n_sp, n_so = k["spoiled"], k["sound"]

# No checks: every spoiled run is a miss.
o = lab10.outcome(cs, [])
assert (o["catch"], o["miss"], o["false_alarm"], o["right"]) == (0, n_sp, 0, n_so) and o["balance"] == 0

# A check on the bath at the warming step sees a fault that is there then, and not one that comes later.
o = lab10.outcome(cs, [("temp", 2, 8, 8)])
assert o["catch"] == 0 and near(o["false_alarm"], 0), o
# With each moment counted by itself: a size from 8 to 14 has three moments the check sees (before the warming
# step's work; that work does not set the bath, so it cannot leave it off) and the later ones it does not.
own, later = moments(ns, "temp")
assert len(own) == 4 and len(later) >= 1
o = lab10.outcome(cs, [("temp", 2, 8, 8)], "moment")
assert near(o["catch"], 2 * count(lambda m: 8 < m <= 14) * 3 / (3 + len(later)), 1e-6), o

# The same check at the last step catches every bath fault and stops no sound run.
o = lab10.outcome(cs, [("temp", 3, 8, 8)])
assert o["catch"] == up + down and near(o["false_alarm"], 0), o
# A limit is met exactly: a thing off by exactly the allowed amount is in range.
edge = min(m for m in S if m > 8)
assert lab10.outcome(cs, [("temp", 3, edge, edge)])["catch"] == up + down - 2
# Set tighter, at 5, it also stops the sound runs between 5 and 8.
o = lab10.outcome(cs, [("temp", 3, 5, 5)])
assert o["catch"] == up + down and near(o["false_alarm"], 2 * count(lambda m: 5 < m <= 8), 1e-3), o
# Set at 1 small error, it would stop about a third of ordinary runs, and is charged for them.
w = lab10.wobble([("temp", 3, 1, 1)])
assert near(w, 0.3173, 1e-4) and near(lab10.wobble([("temp", 3, 2, inf)]), 0.02275, 1e-5) and lab10.wobble([("temp", 3, 10, 10)]) < 1e-20
o = lab10.outcome(cs, [("temp", 3, 1, 1)])
fa = 2 * count(lambda m: 1 < m <= 8)
assert near(o["false_alarm"], fa + w * (n_so - fa), 1e-9) and near(o["false_alarm"] + o["right"], n_so), o
# One-sided: only the low side is caught.
assert lab10.outcome(cs, [("temp", 3, 8, inf)])["catch"] == down

# Three checks catch everything and stop nothing sound. Stopping a run in between is neither.
o = lab10.outcome(cs, [("temp", 3, 8, 8), ("gain", 3, 24, inf), ("dose", 2, 24, inf)])
assert (o["catch"], o["miss"]) == (n_sp, 0) and near(o["false_alarm"], 0) and near(o["balance"], 1), o
# A check on the volume can only stop sound runs.
o = lab10.outcome(cs, [("vol", 1, 10, 10)])
assert o["catch"] == 0 and near(o["false_alarm"], count(lambda m: 10 < m < 25) + count(lambda m: 10 < m <= 30)), o

# The second answer: a quarter of the effect lost counts as spoiled, and nothing is in between.
q = lab10.outcome(cs, [], "quarter")
assert q["miss"] == n_sp + k["between"] and q["right"] == n_so, q
q = lab10.outcome(cs, [("temp", 3, 8, 8), ("gain", 3, 24, inf), ("dose", 2, 24, inf), ("vol", 1, 24, inf)], "quarter")
assert q["miss"] == 0 and near(q["false_alarm"], 0), q
# Only sizes up to 30.
o = lab10.outcome(cs, [], "flat", 30)
assert o["miss"] == 2 * count(lambda m: 8 < m <= 30), o

# Reading a reply.
things, steps = {"vol", "temp", "dose", "gain"}, ["s1", "s2", "s3"]
assert lab10.read_check("CHECK | temp | s3 | 8 | any | late drift", things, steps) == ("temp", 3, 8.0, inf)
assert lab10.read_check("- **CHECK** | `gain` | S3 | 50 small errors | 12.5x | x", things, steps) == ("gain", 3, 50.0, 12.5)
for bad in ("CHECK | temp | s3 | 8", "CHECK | temp | s9 | 8 | 8 | x", "CHECK | heat | s3 | 8 | 8 | x", "CHECK | temp | s3 | 5-8 | 8 | x",
            "CHECK | temp | s3 | 1e2 | 8 | x", "CHECK | temp | s3 | | 8 | x", "temp | s3 | 8 | 8 | x", "CHECK | temp | s3 | -8 | 8 | x"):
    assert lab10.read_check(bad, things, steps) is None, bad
got, unread, late = lab10.said("CHECK | temp | s3 | 8 | 8 | a\nCHECK | gain | s3 | 50 | any | b\nCHECK | vol | s1 | 40 | 40 | c\nCHECK | vol | s1 | 30 | 30 | over\n"
                               "CHECK | nothing | s1 | 3 | 3 | d\na) Check | temp | step 3 | 8 | 8 | e\n", rig)
assert len(got) == 3 and got[2] == ("vol", 1, 40.0, 40.0) and len(unread) == 2 and not late, (got, unread)      # the budget is three: one a step

# A rig that says up to which step a thing can be looked at.
rig2 = cr.load(RIG + 'READ = {"temp": "s2", "vol": None}\n')
got, unread, late = lab10.said("CHECK | temp | s3 | 8 | 8 | a\nCHECK | temp | s2 | 8 | 8 | b\nCHECK | vol | s1 | 40 | 40 | c\n", rig2)
assert got == [("temp", 2, 8.0, 8.0)] and not unread and late == [("temp", 3, 8.0, 8.0), ("vol", 1, 40.0, 40.0)], (got, late)
sheet = lab10.sheet(rig2)
assert "temp. Normally 37. A small error is 0.5. It cannot go below 0 or above 100. It can still change later. A check on it can be taken up to s2, not after." in sheet
assert "No check can be taken on it." in sheet and lab10.sheet(rig) == lab9.sheet(rig)

# The rule with no model. Its order: the thing that can still change later, then later steps first.
assert lab10.order(rig) == ["temp", "gain", "dose", "vol"]
rule = {"size": 100, "allow": 10}
checks, used = lab10.rule_checks(rig, 3, rule)
assert used == 3 and checks == [("temp", 3, 10, 10), ("gain", 3, 10, 10), ("dose", 3, 10, 10)], (checks, used)
checks, used = lab10.rule_checks(rig, 1, rule)
assert used == 1 and checks == [("temp", 3, 10, 10), ("gain", 3, 10, 10), ("dose", 3, 10, 10)], (checks, used)      # one flagged, two untried
checks, used = lab10.rule_checks(rig, 0, rule)
assert used == 0 and [c[0] for c in checks] == ["temp", "gain", "dose"], checks
checks, used = lab10.rule_checks(rig, 0, rule, both_ways=True)
assert used == 8 and checks == [("temp", 3, 10, 10), ("gain", 3, 10, inf), ("dose", 3, 10, inf)], (checks, used)
checks, used = lab10.rule_checks(rig2, 0, rule)
assert checks == [("temp", 2, 10, 10), ("gain", 3, 10, 10), ("dose", 3, 10, 10)], checks

# A practice run in words.
clean, zero = lab9.ends(rig)
words = [lab10.read_as(ns, (0, [], clean * x), clean, zero) for x in (1.0, 1.2, 0.85, 0.7, 0.4, -0.3)]
assert words == ["about as normal", "higher than normal", "a little lower than normal", "clearly lower than normal, still read as an effect",
                 "flat: read as no effect", "below a result with no treatment: read as the opposite of the effect"], words

# The search finds checks that catch everything. It tries limits on a grid from 4 small errors up.
import score10  # noqa: E402
found = score10.strong_set(cs, 3, 3)
best = lab10.outcome(cs, found)
assert best["miss"] == 0 and best["false_alarm"] < 0.01 and len(found) == 3 and len({(c[0], c[1]) for c in found}) == 3, (best, found)
# The comparison: a gain in every one of 30 rigs is a clear improvement; no gain is not.
rows = [{"markers": {"a": {"balance": 0.5 + 0.01 * i, "caught": 0.6, "stopped_sound": 0.1}, "b": {"balance": 0.4, "caught": 0.5, "stopped_sound": 0.1}}} for i in range(30)]
assert score10.compare(rows, "a", "b")["says"] == "clear improvement" and score10.compare(rows, "b", "a")["says"] == "does worse"
assert score10.compare(rows, "a", "a")["says"] == "no clear difference"

# A result that reads as the opposite. Here the gain may go below zero: low by more than 62.5 small errors reads
# below a no-treatment result by more than a quarter of the effect.
rig5 = cr.load(RIG.replace('"gain": 0.01}', '"gain": 0.02}').replace('"gain": (0.0, 2.0)', '"gain": (-2.0, 2.0)'))
cs5 = lab10.cases(rig5)
g = lab10.key(rig5, cs5)["things"]["gain"]
assert g["opposite"] == count(lambda m: m > 62.5) and g["spoiled"] == count(lambda m: 25 < m <= 62.5), g
plain_key, other_key = lab10.outcome(cs5, []), lab10.outcome(cs5, [], "opposite")
assert other_key["miss"] == plain_key["miss"] + g["opposite"] and other_key["right"] == plain_key["right"]
assert lab10.outcome(cs5, [("gain", 3, 12, inf)], "opposite")["catch"] == g["spoiled"] + g["opposite"]
assert ("gain", 3, 10, 10) in lab10.rule_checks(rig5, 9, rule)[0]      # the rule flags a run that read as the opposite

# The guard: an act that calls a check would give one snapshot too many.
bad = cr.load(RIG.replace("def act_s3(w, d):\n    pass", "def _no(a, b, c, e, stops=True):\n    pass\ndef act_s3(w, d):\n    check_s1(w, d, _no)"))
try:
    lab10.traced(bad)
    raise AssertionError("the guard did not raise")
except RuntimeError:
    pass

# A thing no look can be taken on: the rule passes over it, a check on it uses up budget, the search sets none.
rig3 = cr.load(RIG + 'READ = {"temp": None}\n')
checks, used = lab10.rule_checks(rig3, 3, rule)
assert [c[0] for c in checks] == ["gain", "dose", "vol"] and used == 3, (checks, used)
assert "temp" not in [c[0] for c in lab10.rule_checks(rig3, 0, rule, both_ways=True)[0]]
got, unread, late = lab10.said("CHECK | temp | s3 | 8 | 8 | a\nCHECK | gain | s3 | 50 | any | b\nCHECK | dose | s2 | 40 | 40 | c\nCHECK | vol | s1 | 30 | 30 | d\n", rig3)
assert len(got) == 2 and len(late) == 1 and lab10.past_budget("CHECK | temp | s3 | 8 | 8 | a\n" * 5, rig3) == 2
ns3, ns2 = cr.fresh(rig3), cr.fresh(rig2)
assert all(c[0] != "temp" for c in score10.strong_set(lab10.cases(rig3), 3, 3, lambda v, k: k <= lab10.window(ns3, v)))
assert all(k <= lab10.window(ns2, v) for v, k, _, _ in score10.strong_set(lab10.cases(rig2), 3, 3, lambda v, k: k <= lab10.window(ns2, v)))

# The charge for tight checks: under every answer, once a thing, and not at all when switched off.
assert near(lab10.wobble([("gain", 3, 2, 2)]), lab10.wobble([("gain", 2, 2, 2), ("gain", 3, 2, 2)]), 1e-12)
assert near(lab10.wobble([("gain", 2, 2, inf), ("gain", 3, inf, 2)]), lab10.wobble([("gain", 3, 2, 2)]), 1e-12)
for a in ("flat", "quarter", "moment", "opposite"):
    tight, off = lab10.outcome(cs, [("gain", 3, inf, 1)], a), lab10.outcome(cs, [("gain", 3, inf, 1)], a, charge=False)
    assert tight["false_alarm"] > off["false_alarm"] + 0.1 * (off["false_alarm"] + off["right"]), a

# A case made by hand with a spoiled moment and a moment in between.
run = lambda flat, loss, dev: {"flat": flat, "opposite": False, "loss": loss, "dev": dev, "n": 1}
case = [{"thing": "x", "sign": 1, "size": 10.0, "possible": 2, "runs": [run(True, 1.0, {(2, "x"): 10.0}), run(False, 0.3, {(3, "x"): 10.0})]}]
o = lab10.outcome(case, [("x", 2, 5, 5)])
assert o["catch"] == 1 and near(o["false_alarm"], 0)      # caught by stopping the spoiled moment only
assert lab10.outcome(case, [("x", 2, 5, 5)], "quarter")["miss"] == 1      # under 'quarter' both moments must be stopped
o = lab10.outcome(case, [("x", 2, 5, 5)], "moment")
assert o["catch"] == 0.5 and o["miss"] == 0 and near(o["right"], 0)      # half a catch; the other half is left out
case2 = [dict(case[0], runs=[run(False, 0.0, {(2, "x"): 10.0}), run(False, 0.3, {})])]
o = lab10.outcome(case2, [("x", 2, 5, 5)])
assert near(o["false_alarm"], 0) and near(o["right"], 0)      # sound at one moment, in between at another: left out

# The comparison: three rigs that carry the whole gain, and a note that does not change the wording.
rows = [{"markers": {"a": {"balance": 0.4 + (0.5 if i < 3 else 0.0), "caught": 0.5, "stopped_sound": 0.1}, "b": {"balance": 0.4, "caught": 0.5, "stopped_sound": 0.1}}} for i in range(30)]
c = score10.compare(rows, "a", "b")
assert c["by_luck_better"] <= 0.125 + 1e-9 and c["by_luck_better_without_best_three_rigs"] == 1.0, c
rows = [{"markers": {"a": {"balance": 0.5, "caught": 0.5 - 0.01 * (i + 1), "stopped_sound": 0.0}, "b": {"balance": 0.4, "caught": 0.5, "stopped_sound": 0.1}}} for i in range(30)]
c = score10.compare(rows, "a", "b")
assert c["says"] == "clear improvement" and c["note"] == "catches less", c

# The wording of a claim read under two answer keys.
w = lambda s, n="": {"says": s, "note": n}
ci, nd, dw = "clear improvement", "no clear difference", "does worse"
assert score10.claim_words(w(ci), w(ci), True) == ci and score10.claim_words(w(nd), w(nd), True) == nd
for x, y in ((ci, nd), (nd, ci), (ci, dw)):
    got = score10.claim_words(w(x), w(y), True)
    assert got.startswith(x + " if a result below no treatment is left out; " + y) and got.endswith("under both."), got
got = score10.claim_words(w(nd), w(dw), True)
assert nd in got and dw in got and "does not hold" not in got, got
assert score10.claim_words(w(ci, "catches less"), w(ci), True).count("catches less") == 1
assert score10.claim_words(w(ci, "catches less"), w(ci, "catches less"), True) == ci + " (note: catches less)"
assert score10.claim_words(w(ci), w(nd), False) == ci      # claim 2 is read under the first key alone

# The rule of words for the founder's case with nothing named.
yes = "Stage | s2 | repositioned by hand in the pause | CHECK: touch bregma again before the move, accept 0.05 mm"
no = "Body temperature | s2 | heating pad not adjusted | CHECK: rectal probe, accept 36 to 38"
assert unnamed10.names_it(yes) and unnamed10.gives_check(yes) and not unnamed10.names_it(no) and not unnamed10.gives_check(no)
print("the tenth run's self-test passed")
