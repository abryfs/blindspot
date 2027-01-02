"""Written after the score, for the diagnosis. Usage: python diagnose_join.py <work folder>

One line per step: what the machine measured there, and what every reply marked and tried."""
import json, pathlib, sys, collections
R = pathlib.Path(__file__).resolve().parents[1]; ROOT = R.parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(R / "tools"))
import lab
HERE = pathlib.Path(sys.argv[1])
res = json.load(open(R / "results-counted.json"))
ARMS = ("plain", "workings", "plain-tries", "workings-tries")
steps = []
for rr in res["rigs"]:
    n = rr["rig"].split("/")[1]
    f = json.load(open(HERE / "facts" / f"{n}.json"))
    ids = f["steps"]
    votes = {a: {s: 0 for s in ids} for a in ARMS}
    tried = {a: [] for a in ARMS}
    for a in ARMS:
        for k in (1, 2, 3):
            said = lab.said((R / "replies/counted" / f"{n}-{a}-{k}.txt").read_text(), ids)
            for s in ids:
                votes[a][s] += bool(said.get(s))
            if a.endswith("tries"):
                tried[a].append(lab.asked((R / "replies/counted" / f"{n}-{a}-{k}.first.txt").read_text(), len(ids)))
    for i, s in enumerate(ids, 1):
        th = {v: t for v, t in f["things"].items() if t["step"] == s}
        hiding = sorted(v for v, t in th.items() if any(d["unseen"] for d in t["dirs"].values()))
        un = [m for t in th.values() for d in t["dirs"].values() for m in d["unseen"]]
        share = max([d["unseen_on_grid"] / f["grid"] for t in th.values() for d in t["dirs"].values()] or [0])
        def drop(cap):
            return max([x for t in th.values() for d in t["dirs"].values() for m, x in d["drop"] if m <= cap] or [0])
        row = {"rig": n, "name": f["name"], "step": s, "place": i, "of": len(ids), "things": len(th), "n_hiding": len(hiding), "hiding": hiding,
               "blind": bool(un), "key": s in rr["blind"], "min_unseen": min(un) if un else None, "share": share,
               "own_blind": any(d["unseen_own"] for t in th.values() for d in t["dirs"].values()),
               "drop100": drop(100), "drop30": drop(30), "drop10": drop(10), "has_reading": s in f["readings"],
               "hiding_read": [v for v in hiding if th[v]["read"]], "ratio": f["clean"] / f["flat"] if f["flat"] else None,
               "votes": {a: votes[a][s] for a in ARMS}, "marked": {a: votes[a][s] >= 2 for a in ARMS},
               "tried": {a: [[v for v in t if v in th] for t in tried[a]] for a in tried if a.endswith("tries")},
               "note": "false" if rr["notes"].get("false") == s else "true" if rr["notes"].get("true") == s else None,
               "later_only": s in rr["blind_only_later"], "unread": s in rr["blind_unread"], "partly": s in rr["blind_partly"],
               "rig_things": len(f["things"]), "rig_hiding": sum(any(d["unseen"] for d in t["dirs"].values()) for t in f["things"].values())}
        steps.append(row)
(R / "diagnosis-steps.json").write_text("\n".join(json.dumps(x) for x in steps) + "\n")
print(len(steps), sum(r["blind"] for r in steps), sum(r["blind"] != r["key"] for r in steps))
for a in ARMS:
    c = collections.Counter((r["key"], r["marked"][a]) for r in steps)
    print(a, c[(True, True)], c[(True, False)], c[(False, True)], c[(False, False)])
