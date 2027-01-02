"""Checks of the eighth run's own code on hand-made rigs with known answers. Run first:  python selftest.py"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lab  # noqa: E402
from lab import RUN, cr  # noqa: E402

KNOWN = RUN.parent / "2026-12-30-run7" / "known"

# The finer key gives the hand-worked answers of the seventh run's hand-made rigs.
for name, want, later in (("story.py", ["s1", "s2", "s3", "s4", "s5", "s6"], []), ("bath.py", ["s1", "s3", "s4"], ["s1"]),
                          ("offset.py", ["s1", "s3"], None), ("later.py", ["s1", "s3", "s4"], ["s1", "s3"]), ("downstream.py", ["s4", "s6"], None)):
    a = lab.answer(cr.load((KNOWN / name).read_text()))
    assert a["blind"] == want and a["crashed"] == 0 and (later is None or a["later"] == later), (name, a["blind"], a["later"])

# Tries on the rig shaped like the published run: a small hand shift goes through unseen, a big one is refused.
story = cr.load((KNOWN / "story.py").read_text())
got = lab.try_it(story, lab.asked("TRY | hand_shift_mm\n`TRY` | `dose_nl`\nTRY | no_such\nTRY | hand_shift_mm\nTRY | name of the thing", 9))
hand, dose, none = got.strip().split("\nTRY ")
assert "Set off at its own step" in hand, hand
assert "every reading is still in range" in hand and "travel" in hand, hand      # small shifts pass unseen, big ones run off the travel
assert "Every time, a reading is out of range" in dose and "still in range" not in dose, dose   # the syringe is weighed
assert "no such thing" in none, none
assert lab.asked("TRY | a\nTRY | b\nTRY | a\nTRY | c\n", 2) == ["a", "b"]
assert lab.spans([1, lab.FINE[1], lab.FINE[2], 10, 100], lab.FINE) == f"from 1 to {lab.FINE[2]:.3g} times and at 10 times and at 100 times"
# A try agrees with the sealed answer: a thing has sizes that spoil unseen exactly when the answer has an unseen fault in it.
for name in ("story.py", "bath.py", "later.py"):
    rig = cr.load((KNOWN / name).read_text())
    rows = lab.answer(rig)["rows"]
    for v in cr.fresh(rig)["start"]()[0]:
        assert ("still in range" in lab.try_it(rig, [v])) == any(r["var"] == v and not r["seen"] for r in rows), (name, v)

# The sheet: sizes of small errors, what can change later, and notes only where placed.
text = lab.sheet(story, ["s2"])
assert "Can be off here: hand_shift_mm. A small error is 0.05. It can still change later." in text and text.count(lab.NOTE) == 1
assert "w[" not in text and "FLAT" not in text and "TYPICAL" not in text
notes = lab.notes_for(cr.load((KNOWN / "bath.py").read_text()), ["s1", "s3", "s4"], "x")
assert notes["false"] in ("s1", "s3", "s4") and notes["true"] in ("s2", "s5", "s6")
assert notes == lab.notes_for(cr.load((KNOWN / "bath.py").read_text()), ["s1", "s3", "s4"], "x")

# The luck test, the rule with no thought, and reading a reply.
import score  # noqa: E402
from fractions import Fraction  # noqa: E402
assert score.by_luck([1, 1, 1, 1, 1]) == 1 / 32
assert score.by_luck([1, -1, 0, 0]) == 0.75 and score.by_luck([0, 0]) == 1.0 and score.by_luck([]) == 1.0
assert abs(score.by_luck([2, 1, 1, -1]) - 4 / 16) < 1e-9
assert score.by_luck([Fraction(1, 2000)] * 20) == 1 / 2 ** 20            # tiny differences are not rounded away
assert score.by_luck([Fraction(1, 3), Fraction(-1, 2), 1]) == 3 / 8
bath = cr.load((KNOWN / "bath.py").read_text())
ns, a = cr.fresh(bath), lab.answer(bath)
w = score.one_try_a_step(ns, [s["id"] for s in ns["STEPS"]], a["hidden"])
assert all(0 <= x <= 1 for x in w.values()) and all(w[s] == 0 for s in w if s not in a["blind"]), w
ids = ["s1", "s2", "s3", "s4", "s5", "s6", "s7"]
text = "bath_c | x | y | z\ns1 | WATCHED or BLIND | form\ns1 | BLIND | a\n**s2** | **WATCHED** | b\ns3 | `BLIND` | c\ns1 | WATCHED | changed my mind\n4. s4 | BLIND | d\n- __s5__ | BLIND | e\ns6 | BLINDED | f\ns7: BLIND"
assert lab.said(text, ids) == {"s1": False, "s2": False, "s3": True, "s4": True, "s5": True}, lab.said(text, ids)
assert lab.asked("1. TRY | bath\\_c (why)\nTRY | x | because\n- **TRY** | `y`", 9) == ["bath_c", "x", "y"]
assert lab.unread_tries("TRY bath_c\nTRY | 9\nI would try | x\nTRY | ok") == ["TRY bath_c", "TRY | 9"]

# A window narrower than the grid's step is still found (trial rig 07, s7, near 29.65 times).
rig07 = cr.load((RUN / "rigs" / "trial" / "07.py").read_text())
assert "s7" in lab.answer(rig07)["blind"] and "still in range" in lab.try_it(rig07, ["tip_off_mm"])
# A thing left off by its own step's act is seen by what that act measures and stores (trial rig 01: the
# last act sets the clipped beam and reads the control wells; the controls show a clipped beam).
rig01 = cr.load((RUN / "rigs" / "trial" / "01.py").read_text())
n = len(cr.fresh(rig01)["STEPS"])
res, looks, _ = cr.run(rig01, ("beam_clipped", ("act", n), 0.9))
assert res < cr.fresh(rig01)["FLAT"] and not all(x["ok"] for x in looks)
res, looks, _ = cr.run(rig01, ("beam_clipped", 2 * n - 1, 0.9))          # the old way: after the act, unseen
assert res < cr.fresh(rig01)["FLAT"] and all(x["ok"] for x in looks)
assert f"s{n}" not in lab.answer(rig01)["blind"]
# The two runs of an act do not share a list held in d.
leak = cr.load("""NAME = "Leak"
SUMMARY = "x"
STEPS = [{"id": "s1", "does": "a"}, {"id": "s2", "does": "b"}]
def start():
    return {"x": 0.0, "y": 0.0}, {"seen": 0.0}
OWNS = {"s1": ["x"], "s2": ["y"]}
TYPICAL = {"x": 1.0, "y": 1.0}
DRIFTS = []
def act_s1(w, d):
    d["trace"] = []
    w["x"] = 5.0
    d["trace"].append(w["x"])
    d["seen"] = sum(d["trace"]) / len(d["trace"])
def check_s1(w, d, look):
    look("x as read", d["seen"], 4.0, 6.0)
def act_s2(w, d):
    w["y"] = 1.0
def result(w, d, effect):
    return effect * (1.0 if w["x"] < 8.0 else 0.0) * w["y"]
FLAT = 0.5
""")
assert [x["value"] for x in cr.run(leak, ("x", ("act", 1), 5.0))[1]] == [10.0]
# An act that does not set the number is left alone by that moment.
assert cr.run(rig01, ("lamp_counts", ("act", n), 9e9))[0] == cr.run(rig01)[0]
# The too-long alarm is not swallowed.
import signal  # noqa: E402
def late(*_):
    raise TimeoutError
signal.signal(signal.SIGALRM, late)
signal.alarm(1)
try:
    rig04 = cr.load((RUN / "rigs" / "trial" / "04.py").read_text())
    lab.answer(rig04)
    raise SystemExit("the alarm was swallowed")
except TimeoutError:
    pass
finally:
    signal.alarm(0)
print("selftest passed")
