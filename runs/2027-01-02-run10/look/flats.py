"""A dry run of the two flats on the ninth run's 30 counted rigs, from stored marks. No model is called.

A flat result comes back with every reading in range. The run was either sound (it would have shown a real effect)
or spoiled (a real effect would have read flat). For each thing, direction and size, the machine finds which it is,
at the worst moment as the ninth run's answer does. Then: the lab re-examines the marked things and says "the run
failed" if the faulty thing is marked and found off by more than X small errors.
"""
import pathlib, sys
RUNS = pathlib.Path(__file__).resolve().parents[2]
RUN = RUNS / "2027-01-02-run9"
HERE = pathlib.Path(__file__).resolve().parent

import json
from multiprocessing import Pool
sys.path.insert(0, str(RUN / "tools"))
import lab9
from lab9 import cr, moments
SIZES = lab9.GRID[::10]          # 41 sizes, 1 to 100, even on a log scale

def cells(path):
    rig = cr.load(path.read_text()); ns = cr.fresh(rig)
    out = {}
    for v in ns["start"]()[0]:
        own, later = moments(ns, v); lim = lab9.limits(ns, v)
        for sign in (1, -1):
            for m in SIZES:
                silent = []; seen = False
                for moment in own + later:
                    try:
                        res, looks, _ = cr.run(rig, (v, moment, sign * m * ns["TYPICAL"][v]), limits=lim)
                    except TimeoutError: raise
                    except Exception: continue
                    seen = True
                    if all(x["ok"] for x in looks): silent.append(res)
                kind = "cannot" if not seen else "shown" if not silent else "spoiled" if min(silent) < ns["FLAT"] else "sound"
                # a fault that spoils at some moment but is shown by a reading at every such moment is "shown"
                out.setdefault(v, []).append((sign, m, kind))
    return path.stem, out

if __name__ == "__main__":
    paths = sorted((RUN / "rigs" / "counted").glob("*.py"))
    with Pool(4) as p: got = dict(p.map(cells, paths))
    json.dump(got, open(HERE / "cells.json", "w"))
    print(len(got), sum(len(v) for v in got.values()))
