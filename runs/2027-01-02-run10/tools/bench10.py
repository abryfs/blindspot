"""After the score: the two claims read again with the checks a bench reader says no lab could take dropped.

    python bench10.py <bench read json> [workers]

The bench read is a model's, made with the arm hidden. It maps each rig to a list of [thing, step, "can" |
"cannot" | "unsure", reason]. This re-read decides nothing: the claims stand or fall on results-counted.json.
Two readings: checks sorted "cannot" dropped; and "cannot" or "unsure" dropped.
"""
import json
import pathlib
import sys
from multiprocessing import Pool

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lab10  # noqa: E402
import score10  # noqa: E402
from lab10 import RUN, cr  # noqa: E402

SETS = ("plain", "runs3", "rule with runs3's runs", "rule, a run both ways for every thing")


def one(args):
    x, read = args
    rig = cr.load((RUN / "rigs" / "counted" / f"{x['rig']}.py").read_text())
    cs, steps = lab10.cases(rig), [s["id"].lower() for s in cr.fresh(rig)["STEPS"]]
    sort = {(v, steps.index(s.lower()) + 1): w for v, s, w, *_ in read[x["rig"]]}
    sets = {**{a: x["checks_given"][a] for a in ("plain", "runs3")}, **{n: x["checks_of"][n] for n in SETS[2:]}}
    out = {"rig": x["rig"], "sorted": {w: sum(1 for ss in sets.values() for s in ss for c in s if sort[(c[0], c[1])] == w) for w in ("can", "cannot", "unsure")}}
    for name, drop in (("cannot dropped", ("cannot",)), ("cannot or unsure dropped", ("cannot", "unsure"))):
        for answer in ("flat", "opposite"):
            out[f"{name}, {answer}"] = {n: score10.mean_of([score10.outcome(cs, [tuple(c) for c in s if sort[(c[0], c[1])] not in drop], answer) for s in ss])
                                        for n, ss in sets.items()}
    return out


if __name__ == "__main__":
    read = json.loads(pathlib.Path(sys.argv[1]).read_text())
    res = json.loads((RUN / "results-counted.json").read_text())
    with Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 4) as pool:
        rows = pool.map(one, [(x, read) for x in res["per_rig"]])
    out = {"sorted": {w: sum(r["sorted"][w] for r in rows) for w in ("can", "cannot", "unsure")}, "compare": {}, "per_rig": rows}
    for key in [k for k in rows[0] if k not in ("rig", "sorted")]:
        shaped = [{"markers": r[key]} for r in rows]
        out["compare"][key] = {"balance": {n: round(sum(r[key][n]["balance"] for r in rows) / len(rows), 3) for n in SETS},
                               "process against rule with the same runs": score10.compare(shaped, "runs3", "rule with runs3's runs"),
                               "process against asking plainly": score10.compare(shaped, "runs3", "plain"),
                               "process against rule, a run both ways": score10.compare(shaped, "runs3", "rule, a run both ways for every thing")}
    (RUN / "results-bench-read.json").write_text(json.dumps(out, indent=1) + "\n")
    print(out["sorted"])
    for k, v in out["compare"].items():
        print(k, v["balance"])
        for n in list(v)[1:]:
            print("  ", n, v[n]["says"], v[n]["rigs_higher"], v[n]["rigs_lower"], v[n]["by_luck_better"])
