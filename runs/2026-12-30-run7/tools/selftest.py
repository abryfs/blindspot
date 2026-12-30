"""Hand-made rigs whose answers are known by reasoning. Run before anything else:  python selftest.py

story and bath were written with the engine. offset, later and downstream were written by the
reviewer who rebuilt the engine independently, with answers proved by hand.
"""
import pathlib
import sys

RUN = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RUN.parents[1] / "src"))
from blindspot import coderig as cr  # noqa: E402


def answer(name):
    rig = cr.load((RUN / "known" / name).read_text())
    assert cr.problems(rig) == [], cr.problems(rig)
    b = cr.breaks(rig)
    assert b["crashed"] == 0
    return rig, b, cr.blind_steps(rig, b["rows"])


# The rig shaped like the published run. Every step is blind: the dose is weighed, but nothing looks at where it went.
rig, b, (blind, later, smallest) = answer("story.py")
rows = b["rows"]
assert blind == ["s1", "s2", "s3", "s4", "s5", "s6"], blind
assert later == [], later
hand = {r["times"]: r["unseen_from"] for r in rows if r["var"] == "hand_shift_mm" and r["times"] in (10, 30, 100)}
# A shift of 0.5 or 1.5 mm goes unseen whenever it happens. A shift of 5 mm before the move runs off the
# travel and is refused; it goes unseen only if it happens after the move's looks and before the injection.
assert hand == {10: 0, 30: 0, 100: 8}, hand
assert not any(r["var"] == "hand_shift_mm" and abs(r["times"]) <= 3 for r in rows)   # 0.05 and 0.15 mm do not spoil
assert all(r["seen"] for r in rows if r["var"] == "dose_nl")
assert cr.names_rule(rig) == ["s3", "s6"]   # fooled by the travel look, which reads the true position but only coarsely

# A bath read once and used later.
rig, b, (blind, later, smallest) = answer("bath.py")
assert blind == ["s1", "s3", "s4"], blind   # s2: the test weight shows the balance's offset. s6: a standard is read with the result.
assert later == ["s1"], later               # the thermometer was right when read; the bath can drift before it is used
a = cr.arms(rig, b["rows"], ["s1", "s3", "s4"])
assert a["marked"] == 0.0 and a["as_it_is"] > 0 and a["best"] == 0.0 and a["random"] > 0, a
assert cr.unseen_share(b["rows"], ["s1", "s2", "s3", "s4", "s5", "s6"]) == 0.0
assert cr.names_rule(rig) == ["s4"]

# The reviewer's three.
for name, want, want_later in (("offset.py", ["s1", "s3"], None), ("later.py", ["s1", "s3", "s4"], ["s1", "s3"]), ("downstream.py", ["s4", "s6"], None)):
    rig, b, (blind, later, smallest) = answer(name)
    assert blind == want, (name, blind)
    assert want_later is None or later == want_later, (name, later)

# The engine refuses code that could reach outside or remember between runs.
for bad in ("import os\n", "x = (1).__class__\n", "def f():\n    yield 1\n", "class A:\n    pass\n", "x = [].sort\n"):
    try:
        cr.load(bad)
        raise AssertionError("accepted: " + bad)
    except ValueError:
        pass
print("selftest passed")
