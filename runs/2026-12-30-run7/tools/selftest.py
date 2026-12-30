"""Hand-made rigs whose answers are known by reasoning. Run before anything else:  python selftest.py"""
import pathlib
import sys

RUN = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RUN.parents[1] / "src"))
from blindspot import coderig as cr  # noqa: E402


def answer(name):
    src = (RUN / "known" / name).read_text()
    ns = cr.load(src)
    assert cr.problems(ns) == [], cr.problems(ns)
    b = cr.breaks(ns)
    return ns, src, b["rows"], cr.blind_steps(ns, b["rows"])


# The rig shaped like the published run.
ns, src, rows, (blind, later) = answer("story.py")
assert blind == ["s1", "s2", "s3", "s4", "s5", "s6"], blind   # s5 too: the dose is weighed, but nothing looks at where it went
assert later == [], later
hand = {r["times"]: r["seen"] for r in rows if r["var"] == "hand_shift_mm" and r["moment"] == 4 and r["times"] > 0}
assert hand == {10: False, 30: False, 100: True}, hand   # 0.5 and 1.5 mm go unseen; 5 mm runs off the travel and is refused
assert not any(r["var"] == "hand_shift_mm" and abs(r["times"]) <= 3 for r in rows)   # 0.05 and 0.15 mm do not spoil
assert all(r["seen"] for r in rows if r["var"] == "dose_nl")
assert max(r["moment"] for r in rows if r["var"] == "hand_shift_mm") == 8   # a shift after the injection changes nothing
assert cr.mechanical(src, ns) == ["s3", "s6"], cr.mechanical(src, ns)   # it is fooled by the travel look, which reads the true position but only coarsely

# A bath read once and used later.
ns, src, rows, (blind, later) = answer("bath.py")
assert blind == ["s1", "s3", "s4"], blind
assert later == ["s1"], later       # the thermometer was right when read; the bath can drift before it is used
# s2: the balance display shares the balance's offset, but the test weight shows that offset: watched by a second look
# s3: dissolving is looked at by eye, only loosely: a loss of 60 percent is in range and spoils the result
# s6: the reader can drift, but a reference standard is read at the time of the reading: watched
# s4: nothing looks at whether the reaction happened
a = cr.arms(ns, rows, ["s1", "s3", "s4"])
assert a["marked"] == 0.0 and a["as_it_is"] > 0 and a["best"] == 0.0 and a["random"] > 0, a
assert cr.unseen_share(rows, ["s1", "s2", "s3", "s4", "s5", "s6"]) == 0.0
assert cr.mechanical(src, ns) == ["s4"], cr.mechanical(src, ns)
print("selftest passed")
