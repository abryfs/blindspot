"""Looked at after the run, not declared beforehand. For each counted rig: which steps have a spoiling fault
that no look taken AT that step shows. Compare with the sealed answer, which counts looks anywhere in the run.

    python at_step.py
"""
import json
import pathlib
import sys

RUN = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RUN.parents[1] / "src"))
from blindspot import coderig as cr  # noqa: E402

res = json.loads((RUN / "results-counted.json").read_text())
steps = at_step = both = 0
for row in res["rigs"]:
    rig = cr.load((RUN / "rigs" / "counted" / (row["rig"][-2:] + ".py")).read_text())
    ns = cr.fresh(rig)
    ids = [s["id"] for s in ns["STEPS"]]
    owner = {v: s for s, vs in ns["OWNS"].items() for v in vs}
    unchecked = set()
    for v in ns["start"]()[0]:
        end = 2 * len(ids) - 1 if v in ns["DRIFTS"] else 2 * (ids.index(owner[v]) + 1) - 1
        for m in cr.SIZES:
            for sign in (1, -1):
                for moment in range(end + 1):
                    r, looks, _ = cr.run(rig, (v, moment, sign * m * ns["TYPICAL"][v]))
                    if r < ns["FLAT"] and all(x["ok"] for x in looks if x["step"] == owner[v]):
                        unchecked.add(owner[v])
    steps, at_step, both = steps + len(ids), at_step + len(unchecked), both + len(unchecked & set(row["blind"]))
print(f"{steps} steps. {at_step} have a spoiling fault their own step's looks do not show. "
      f"Of those, {both} stay unseen in the whole run and {at_step - both} are shown by a look at another step.")
