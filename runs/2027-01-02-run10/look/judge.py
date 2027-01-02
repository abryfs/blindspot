import pathlib, sys
RUNS = pathlib.Path(__file__).resolve().parents[2]
RUN = RUNS / "2027-01-02-run9"
HERE = pathlib.Path(__file__).resolve().parent
import json, statistics
cells = json.load(open(HERE / "cells.json"))
res = json.load(open(RUN / "results-counted.json"))
per = {x["rig"]: x for x in res["per_rig"]}
names = {"rule": "rule with runs3's runs", "plain": "plain", "runs3": "runs3", "best": "best possible with runs3's number of marks", "everything": "everything", "nothing": "nothing"}
tot = {"cannot": 0, "shown": 0, "spoiled": 0, "sound": 0}
for r, c in cells.items():
    for v, cs in c.items():
        for s, m, k in cs: tot[k] += 1
print("cells", tot, "share of spoiling faults the rig's own readings leave silent: n/a here")
out = {}
for X in (0, 3, 10, 30, "knows"):
    for who, key in names.items():
        c = m_ = f = r_ = 0; rates = []
        for rig, cs in cells.items():
            marked = set(per[rig]["markers"][key]["things"])
            rc = rm = rf = rr = 0
            for v, lst in cs.items():
                for s, m, k in lst:
                    if k == "spoiled":
                        hit = v in marked and (X == "knows" or m > X)
                        rc += hit; rm += not hit
                    elif k == "sound":
                        hit = v in marked and X != "knows" and m > X
                        rf += hit; rr += not hit
            c += rc; m_ += rm; f += rf; r_ += rr
            if rc + rm: rates.append((rc / (rc + rm), rf / (rf + rr)))
        out[(X, who)] = (c, m_, f, r_)
        print(f"X={X!s:6} {who:11} catch {c:6} miss {m_:6} false alarm {f:6} right {r_:6} | caught {c/(c+m_):.0%} of spoiled, doubted {f/(f+r_):.0%} of sound | by rig {statistics.mean(a for a,b in rates):.0%} {statistics.mean(b for a,b in rates):.0%} ({len(rates)} rigs)")
    print()
# where the spoiled cells sit by size
import collections
bys = collections.Counter(); tots = collections.Counter()
for rig, cs in cells.items():
    for v, lst in cs.items():
        for s, m, k in lst:
            b = "1-3" if m <= 3 else "3-10" if m <= 10 else "10-30" if m <= 30 else "30-100"
            tots[b] += k in ("spoiled", "sound", "shown"); bys[(b, k)] += 1
for b in ("1-3", "3-10", "10-30", "30-100"):
    print(b, {k: bys[(b, k)] for k in ("shown", "spoiled", "sound")})
things_spoil = sum(any(k == "spoiled" for s, m, k in lst) for cs in cells.values() for lst in cs.values())
print("things that can spoil in silence at some size:", things_spoil, "of", sum(len(c) for c in cells.values()))
