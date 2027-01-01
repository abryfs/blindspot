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
assert "Set off at its own step" in hand and "Going off later" in hand, hand
assert "every reading is still in range" in hand and "travel" in hand, hand      # small shifts pass unseen, big ones run off the travel
assert "Every time, a reading is out of range" in dose and "still in range" not in dose, dose   # the syringe is weighed
assert "no such thing" in none, none
assert lab.asked("TRY | a\nTRY | b\nTRY | a\nTRY | c\n", 2) == ["a", "b"]
assert lab.spans([1, lab.FINE[1], lab.FINE[2], 10, 100]) == f"from 1 to {lab.FINE[2]:.3g} times and at 10 times and at 100 times"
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

# The luck test, and reading a reply.
sys.argv = ["score.py", "none"]
src = pathlib.Path(__file__).with_name("score.py").read_text().split("\ngroup = sys.argv[1]")[0]
parts = {"__file__": str(pathlib.Path(__file__).with_name("score.py"))}
exec(compile(src, "score.py", "exec"), parts)
assert parts["by_luck"]([1, 1, 1, 1, 1]) == 1 / 32
assert parts["by_luck"]([1, -1, 0, 0]) == 0.75 and parts["by_luck"]([0, 0]) == 1.0
assert abs(parts["by_luck"]([2, 1, 1, -1]) - 4 / 16) < 1e-9
tmp = pathlib.Path("/tmp/claude-0/s/834805760183/scratchpad/selftest8.txt")
tmp.write_text("bath_c | x | y | z\ns1 | WATCHED or BLIND | form\ns1 | BLIND | a\n**s2** | **WATCHED** | b\ns3 | `BLIND` | c\ns1 | WATCHED | changed my mind\n")
assert parts["said"](tmp, ["s1", "s2", "s3"]) == {"s1": False, "s2": False, "s3": True}
print("selftest passed")
