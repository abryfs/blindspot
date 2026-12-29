"""Run the lookup on every pair and count the four outcomes. No model is called.

    python score.py <register.json> <broken.json with xml paths> <work dir> <pairs.json> [<pairs.json> ...]

Prints the counts and writes them, with every match, to results.json beside PROTOCOL.md.
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "src"))
from blindspot import lookup, verdict  # noqa: E402

reg = json.loads(pathlib.Path(sys.argv[1]).read_text())
broken = {b["case"]: b for b in json.loads(pathlib.Path(sys.argv[2]).read_text())}
work = pathlib.Path(sys.argv[3])
pairs = [p for f in sys.argv[4:] for p in json.loads(pathlib.Path(f).read_text()) if p["status"] == "paired"]


def look(xml, year):
    text, removed = lookup.full_text(xml)
    every = lookup.matches(reg, text)
    return {"flag_by_year_rule": any(m["reported"] < year for m in every), "flag_any_year": bool(every),
            "matches": [{k: m[k] for k in ("name", "as_written", "reported")} for m in every], "pieces_removed": removed, "characters": len(text)}


def count(rows, field):
    catch = sum(r["retracted"][field] for r in rows)
    alarm = sum(r["matched"][field] for r in rows)
    wins = sum(r["retracted"][field] and not r["matched"][field] for r in rows)
    losses = sum(r["matched"][field] and not r["retracted"][field] for r in rows)
    return {"pairs": len(rows), "catch": catch, "miss": len(rows) - catch, "false_alarm": alarm, "right": len(rows) - alarm,
            "only_the_retracted_one_flagged": wins, "only_the_matched_one_flagged": losses, "sign_test_p": verdict.sign_test(wins, losses)}


rows = []
for p in pairs:
    rows.append({"case": p["case"], "group": p["group"], "pool": broken[p["case"]]["pool"], "year": p["year"], "control_year": p["control_year"],
                 "retracted": look(broken[p["case"]]["xml"], p["year"]),
                 "matched": look(work / "controls" / (p["case"] + "-c") / "original.xml", p["control_year"])})
out = {"studies": rows, "counts": {}}
for group in ("A", "B"):
    for field in ("flag_by_year_rule", "flag_any_year"):
        out["counts"][f"{group} {field}"] = count([r for r in rows if r["group"] == group], field)
for pool in ("strict", "wider"):
    out["counts"][f"A {pool} flag_by_year_rule"] = count([r for r in rows if r["pool"] == pool], "flag_by_year_rule")
(HERE.parent / "results.json").write_text(json.dumps(out, indent=1) + "\n")
for k, v in out["counts"].items():
    print(k, v)
