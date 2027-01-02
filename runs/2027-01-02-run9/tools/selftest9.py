"""Checks of the ninth run's machine on a rig made by hand, where the answer is known. No model is called."""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lab9  # noqa: E402
from lab9 import cr, lab8  # noqa: E402
import score9  # noqa: E402

RIG = '''NAME = "Hand-made"
SUMMARY = "x"
STEPS = [{"id": "s%d" % i, "does": "step %d" % i} for i in range(1, 7)]
def start():
    return {"unread": 0.0, "tight": 0.0, "loose": 0.0, "drift": 0.0, "idle": 0.0, "last": 0.0}, {"seen_drift": 0.0}
OWNS = {"s1": ["unread"], "s2": ["tight"], "s3": ["loose"], "s4": ["drift"], "s5": ["idle"], "s6": ["last"]}
TYPICAL = {"unread": 1.0, "tight": 1.0, "loose": 1.0, "drift": 1.0, "idle": 1.0, "last": 1.0}
DRIFTS = ["drift"]
def act_s1(w, d): pass
def act_s2(w, d): pass
def check_s2(w, d, look): look("tight", w["tight"], -0.5, 0.5)
def act_s3(w, d): pass
def check_s3(w, d, look): look("loose", w["loose"], -30.0, 30.0)
def act_s4(w, d): d["seen_drift"] = w["drift"]
def check_s4(w, d, look): look("drift as read at its step", d["seen_drift"], -0.5, 0.5)
def act_s5(w, d): pass
def act_s6(w, d): pass
def keep(x): return max(0.0, 1.0 - max(0.0, x) / 100.0)
def result(w, d, effect):
    return 100.0 * effect * keep(w["unread"]) * keep(w["tight"]) * keep(w["loose"]) * keep(w["drift"])
FLAT = 50.0
'''
rig = cr.load(RIG)
assert not cr.problems(rig), cr.problems(rig)
sl = lab9.silent_loss(rig)
up = sum(m / 100 for m in lab9.GRID) / len(lab9.GRID)                         # too high: the loss is size/100
assert abs(up - 99 / (100 * math.log(100))) < 0.002                           # the grid is even on a log scale
assert abs(sl["unread"] - up / 2) < 1e-9                                       # nothing reads it; too low loses nothing
assert sl["tight"] == 0 and sl["idle"] == 0 and sl["last"] == 0                # always shown, or never matters
assert abs(sl["loose"] - sum(m / 100 for m in lab9.GRID if m <= 30) / len(lab9.GRID) / 2) < 1e-9   # silent only up to 30
assert abs(sl["drift"] - up / 2) < 1e-9                                        # shown at its step, silent if it changes later
k = lab9.key(rig)
k["notes"] = {}
assert k["later"] == ["drift"] and k["owner"]["loose"] == "s3"

# A practice run: one size, and what came out.
text, shown = lab9.practice(rig, [("loose", 1, 5), ("loose", 1, 50), ("drift", 1, 40), ("tight", -1, 3), ("nope", 1, 3), ("idle", 1, 500)])
assert [round(x, 3) for _, x in shown] == [0.05, 0.0, 0.4, 0.0, 0.0, 0.0], shown
assert "Set 5 too high at its own step: the result was 95. Every reading was in range." in text
assert "Set 50 too high at its own step: the result was 50. Out of range: loose read 50, accepted -30 to 30." in text
assert "Set 40 too high later, after the readings at its step: the result was 60. Every reading was in range." in text
assert "There is no such thing on the sheet" in text and "The size must be from 1 to 100" in text
assert "a run with nothing off gives 100. A run with no real effect gives 0." in text

# Reading the mapper's lines.
assert lab9.asked("1. TRY | loose | up | 30\n**TRY | `seen\\_x` | Down | 5.5 times**\nTRY | x | sideways | 3\nTRY | name | up | 3\nTRY | a | up | 2", 2) == [("loose", 1, 30.0), ("seen_x", -1, 5.5)]
assert lab9.unread_tries("TRY | x | sideways | 3\nTRY | a | up | 2") == ["TRY | x | sideways | 3"]
assert lab9.said("loose | MARK | x\n- **tight** | LEAVE | y\nname of the thing | MARK or LEAVE | r\ntight | MARK | z\nnope | MARK | q", set(sl)) == {"loose": True, "tight": True}

# The rival with no model: one thing a step in turn, a later-changing thing first, both directions.
assert lab9.rule_tries(k, 5, 100) == [("unread", 1, 100), ("unread", -1, 100), ("tight", 1, 100), ("tight", -1, 100)]
_, found = lab9.practice(rig, lab9.rule_tries(k, 12, 100))
assert {v for v, x in found if x > lab9.SHOWN} == {"unread", "drift"}          # loose at 100 is shown, so the rule misses it

# The score.
total = sum(sl.values())
o = score9.outcome(k, ["unread", "drift", "idle"])
assert abs(o["covered"] - (sl["unread"] + sl["drift"]) / total) < 1e-9 and abs(o["marked_share"] - 0.5) < 1e-9
assert o["needless"] == 1 and o["holding_left"] == 1 and abs(o["lift"] - (o["covered"] - 0.5)) < 1e-9
assert score9.outcome(k, list(sl))["lift"] == 0 and score9.outcome(k, [])["lift"] == 0
assert score9.best(k, 2)[:2] in (["unread", "drift"], ["drift", "unread"])
rows = [{"markers": {"a": {"lift": 0.5 + i / 100, "covered": 0.9, "marked_share": 0.4 - i / 100},
                     "b": {"lift": 0.3, "covered": 0.8, "marked_share": 0.5}}} for i in range(8)]
assert score9.compare(rows, "a", "b")["says"] == "clear improvement"
assert score9.compare(rows, "b", "a")["says"] == "does worse"
trade = [{"markers": {"a": {"lift": 0.5, "covered": 0.95, "marked_share": 0.45}, "b": {"lift": 0.3, "covered": 0.6, "marked_share": 0.3}}} for _ in range(8)]
assert score9.compare(trade, "a", "b")["says"] == "higher lift, but a trade"
assert score9.compare(trade, "a", "b", rival=True)["says"] == "clear improvement"
same = [{"markers": {"a": {"lift": 0.3 + (-1) ** i / 100, "covered": 0.8, "marked_share": 0.5}, "b": {"lift": 0.3, "covered": 0.8, "marked_share": 0.5}}} for i in range(8)]
assert score9.compare(same, "a", "b")["says"] == "no clear difference"
print("selftest passed")
