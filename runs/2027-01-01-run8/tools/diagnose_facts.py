"""Written after the score, for the diagnosis. Usage: python diagnose_facts.py <work folder>

For every thing of every counted rig: at which sizes a fault spoils the result, at which it does so unseen,
and the most a fault takes off the result while every reading stays in range. Nothing here is a model's opinion."""
import json, pathlib, signal, sys
from multiprocessing import Pool
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(HERE))
from blindspot import coderig as cr
import lab
OUT = pathlib.Path(sys.argv[1]) / "facts" if len(sys.argv) > 1 else None

def one(path):
    rig = cr.load(pathlib.Path(path).read_text())
    ns = cr.fresh(rig)
    clean, clean_looks, _ = cr.run(rig)
    flat, gap = ns["FLAT"], None
    gap = clean - flat
    zero = cr.run(rig, None, 0.0)[0]
    owner = {v: s for s, vs in ns["OWNS"].items() for v in vs}
    sizes, fine = lab.sizes(rig), set(lab.FINE)
    clean_values = [x["value"] for x in clean_looks]
    things = {}
    for v in ns["start"]()[0]:
        own, later = lab.moments(ns, v)
        rec = {"step": owner[v], "drifts": bool(later), "typical": ns["TYPICAL"][v], "start": ns["start"]()[0][v], "read": False, "dirs": {}}
        for sign in (1, -1):
            spoil, unseen, unseen_own, drop = [], [], [], []
            for m in sizes:
                sp = un = uo = False; worst = 0.0
                for where, ms in (("own", own), ("later", later)):
                    for moment in ms:
                        try:
                            res, looks, _ = cr.run(rig, (v, moment, sign * m * ns["TYPICAL"][v]))
                        except TimeoutError:
                            raise
                        except Exception:
                            continue
                        ok = all(x["ok"] for x in looks)
                        if [x["value"] for x in looks] != clean_values:
                            rec["read"] = True
                        if res < flat:
                            sp = True
                            if ok:
                                un = True
                                uo = uo or where == "own"
                        if ok and gap > 0:
                            worst = max(worst, (clean - res) / gap)
                if sp: spoil.append(m)
                if un: unseen.append(m)
                if uo: unseen_own.append(m)
                drop.append((m, round(worst, 4)))
            rec["dirs"][str(sign)] = {"spoil": spoil, "unseen": unseen, "unseen_own": unseen_own,
                                      "unseen_on_grid": sum(m in fine for m in unseen),
                                      "drop": drop}
        things[v] = rec
    out = {"rig": pathlib.Path(path).stem, "name": ns["NAME"], "steps": [s["id"] for s in ns["STEPS"]], "clean": clean, "flat": flat, "zero": zero,
           "readings": sorted({x["step"] for x in clean_looks}), "grid": len(lab.FINE), "sizes": len(sizes), "things": things}
    (OUT / (out["rig"] + ".json")).write_text(json.dumps(out))
    return out["rig"]

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    paths = sorted(str(p) for p in (ROOT / "runs/2027-01-01-run8/rigs/counted").glob("*.py"))
    paths = [p for p in paths if not (OUT / (pathlib.Path(p).stem + ".json")).exists()]
    with Pool(4) as pool:
        for r in pool.imap_unordered(one, paths):
            print(r, flush=True)
