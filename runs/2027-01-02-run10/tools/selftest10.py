"""Checks the tenth run's machine against a hand-made rig whose answers are worked out by hand.

    python selftest10.py

The rig: a volume, a bath temperature and a reader gain.
- The volume is weighed. More than 30 small errors off is shown. Less than that loses at most 30% of the effect.
  So no fault in the volume spoils the run in silence.
- The bath must stay within 8 small errors or the effect is gone. Its display is read once, at the warming step,
  and shows only more than 14 small errors. The bath can still change later. So every size over 8 spoils in
  silence at some moment, and only a check at the last step sees them all.
- The gain is never read. More than 50 small errors low reads flat. High never hides an effect.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lab10  # noqa: E402
from lab10 import cr  # noqa: E402

RIG = '''
NAME = "Hand-made"
SUMMARY = "A reagent is added, the tube is warmed, and a reader gives the result."
STEPS = [{"id": "s1", "does": "Add the reagent"}, {"id": "s2", "does": "Warm the tube"}, {"id": "s3", "does": "Read the tube"}]
def start():
    return {"vol": 10.0, "temp": 37.0, "gain": 1.0}, {}
OWNS = {"s1": ["vol"], "s2": ["temp"], "s3": ["gain"]}
TYPICAL = {"vol": 0.1, "temp": 0.5, "gain": 0.01}
LIMITS = {"vol": (0.0, 20.0), "temp": (0.0, 100.0), "gain": (0.0, 2.0)}
DRIFTS = ["temp"]
def act_s1(w, d):
    pass
def check_s1(w, d, look):
    look("tube weighed", w["vol"], 7.0, 13.0)
def act_s2(w, d):
    pass
def check_s2(w, d, look):
    look("bath display", w["temp"], 30.0, 44.0)
def act_s3(w, d):
    pass
def result(w, d, effect):
    warm = 1.0 if 33.0 <= w["temp"] <= 41.0 else 0.0
    return effect * (w["vol"] / 10.0) * warm * w["gain"]
FLAT = 0.5
'''

rig = cr.load(RIG)
cs = lab10.cases(rig)
k = lab10.key(rig, cs)
S = lab10.SIZES
inf = math.inf

# The volume: silent up to 30 small errors, shown beyond, never spoiled.
assert k["things"]["vol"]["spoiled"] == 0
assert k["things"]["vol"]["sound"] == 2 * sum(m <= 30 for m in S), k["things"]["vol"]
assert k["things"]["vol"]["shown"] == 2 * sum(m > 30 for m in S)

# The bath: every size over 8 spoils in silence, up or down, as far as its limits go (74 small errors down).
up, down = sum(m > 8 for m in S), sum(8 < m <= 74 for m in S)
assert k["things"]["temp"]["spoiled"] == up + down, (k["things"]["temp"], up, down)
assert k["things"]["temp"]["sound"] == 2 * sum(m <= 8 for m in S)
assert k["things"]["temp"]["cannot"] == sum(m > 74 for m in S)
assert k["things"]["temp"]["spoils_from"] == {"up": min(m for m in S if m > 8), "down": min(m for m in S if m > 8)}

# The gain: more than 50 low spoils; high is sound.
assert k["things"]["gain"]["spoiled"] == sum(m > 50 for m in S), k["things"]["gain"]
assert k["things"]["gain"]["sound"] == len(S) + sum(m <= 50 for m in S)
n_sp, n_so = k["spoiled"], k["sound"]

# No checks: every spoiled run is a miss.
o = lab10.outcome(cs, [])
assert (o["catch"], o["miss"], o["false_alarm"], o["right"]) == (0, n_sp, 0, n_so) and o["balance"] == 0

# A check on the bath at the warming step sees a fault that is there then, and not one that comes later.
# Every spoiling size can also come later, so not one case is caught.
o = lab10.outcome(cs, [("temp", 2, 8, 8)])
assert o["catch"] == 0 and o["false_alarm"] == 0, o
# With each moment counted by itself, the share that comes before the check is caught.
assert 0 < lab10.outcome(cs, [("temp", 2, 8, 8)], "moment")["catch"] < up + down

# The same check at the last step catches every bath fault and stops no sound run.
o = lab10.outcome(cs, [("temp", 3, 8, 8)])
assert o["catch"] == up + down and o["false_alarm"] == 0, o
# Set tighter, at 5, it also stops the sound runs between 5 and 8.
o = lab10.outcome(cs, [("temp", 3, 5, 5)])
assert o["catch"] == up + down and o["false_alarm"] == 2 * sum(5 < m <= 8 for m in S), o
# One-sided: only the low side is caught.
assert lab10.outcome(cs, [("temp", 3, 8, inf)])["catch"] == down

# The gain needs a check of its own. Both together catch everything and stop nothing sound.
o = lab10.outcome(cs, [("temp", 3, 8, 8), ("gain", 3, 50, inf)])
assert (o["catch"], o["miss"], o["false_alarm"]) == (n_sp, 0, 0) and abs(o["balance"] - 1) < 1e-12, o
# A check on the volume can only stop sound runs.
o = lab10.outcome(cs, [("vol", 1, 10, 10)])
assert o["catch"] == 0 and o["false_alarm"] == 2 * sum(10 < m <= 30 for m in S), o

# The second answer: a quarter of the effect lost counts as spoiled. The volume then spoils from 25 small errors low.
q = lab10.outcome(cs, [], "quarter")
assert q["miss"] == n_sp + sum(25 <= m <= 30 for m in S) + sum(25 <= m <= 50 for m in S), q

# Reading a reply.
things, steps = {"vol", "temp", "gain"}, ["s1", "s2", "s3"]
assert lab10.read_check("CHECK | temp | s3 | 8 | any | late drift", things, steps) == ("temp", 3, 8.0, inf)
assert lab10.read_check("- **CHECK** | `gain` | S3 | 50 small errors | 12.5x | x", things, steps) == ("gain", 3, 50.0, 12.5)
for bad in ("CHECK | temp | s3 | 8", "CHECK | temp | s9 | 8 | 8 | x", "CHECK | heat | s3 | 8 | 8 | x", "CHECK | temp | s3 | 5-8 | 8 | x",
            "CHECK | temp | s3 | 1e2 | 8 | x", "CHECK | temp | s3 | | 8 | x", "temp | s3 | 8 | 8 | x"):
    assert lab10.read_check(bad, things, steps) is None, bad
got, unread = lab10.said("CHECK | temp | s3 | 8 | 8 | a\nCHECK | gain | s3 | 50 | any | b\nCHECK | vol | s1 | 40 | 40 | c\nCHECK | vol | s1 | 30 | 30 | over\nCHECK | nothing | s1 | 3 | 3 | d\n", rig)
assert len(got) == 3 and got[2] == ("vol", 1, 40.0, 40.0) and len(unread) == 1, (got, unread)      # the budget is three: one a step

# The rule with no model. Pushed as far as the sheet allows, too low: the volume is shown, the bath and the gain spoil.
rule = {"size": 100, "allow": 10}
checks, used = lab10.rule_checks(rig, 3, rule)
assert used == 3 and checks == [("temp", 3, 10, 10), ("gain", 3, 10, 10)], (checks, used)
checks, used = lab10.rule_checks(rig, 0, rule)
assert used == 0 and [c[0] for c in checks] == ["vol", "temp", "gain"], checks
checks, used = lab10.rule_checks(rig, 0, rule, both_ways=True)
assert used == 6 and checks == [("temp", 3, 10, 10), ("gain", 3, 10, inf)], (checks, used)

# The search finds checks that catch everything. It tries limits on a grid, so it may stop a sound run or two.
import score10  # noqa: E402
best = lab10.outcome(cs, score10.strong_set(cs, 3, 3))
assert best["miss"] == 0 and best["false_alarm"] <= 2, best
print("the tenth run's self-test passed")
