"""The same lookup on the pairs of the third run. Not fresh: the matcher's own rules were chosen on them.

    python old_pairs.py <register.json> <third run broken.json with xml paths> <third run work dir>

Writes old_pairs.json beside PROTOCOL.md.
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "src"))
from blindspot import lookup, verdict  # noqa: E402

RUN3 = HERE.parents[1] / "2026-12-29-run3"
reg = json.loads(pathlib.Path(sys.argv[1]).read_text())
xml = {b["case"]: b["xml"] for b in json.loads(pathlib.Path(sys.argv[2]).read_text())}
work = pathlib.Path(sys.argv[3])
recognised = set(json.loads((RUN3 / "recognised.json").read_text()))
rows = []
for p in json.loads((RUN3 / "pairs.json").read_text()):
    if p["status"] != "paired":
        continue
    row = {"case": p["case"], "recognised": p["case"] in recognised}
    for kind, path in (("retracted", xml[p["case"]]), ("matched", work / "controls" / (p["case"] + "-c") / "original.xml")):
        text, _ = lookup.full_text(path)
        row[kind] = [m["as_written"] for m in lookup.matches(reg, text, p["year"])]
    rows.append(row)
out = {"studies": rows}
for label, part in (("the 44 pairs the third run used", [r for r in rows if not r["recognised"]]), ("all 54 pairs", rows)):
    wins = sum(bool(r["retracted"]) and not r["matched"] for r in part)
    losses = sum(bool(r["matched"]) and not r["retracted"] for r in part)
    catch, alarm = sum(bool(r["retracted"]) for r in part), sum(bool(r["matched"]) for r in part)
    out[label] = {"catch": catch, "miss": len(part) - catch, "false_alarm": alarm, "right": len(part) - alarm,
                  "only_the_retracted_one_flagged": wins, "only_the_matched_one_flagged": losses, "sign_test_p": verdict.sign_test(wins, losses)}
    print(label, out[label])
(HERE.parent / "old_pairs.json").write_text(json.dumps(out, indent=1) + "\n")
