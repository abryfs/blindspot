"""Count the four outcomes for the rival, the plain review, and set them beside the check.

    python score_rival.py <replies dir> <calls.jsonl>

Reads pairs-A.json and results.json. Writes rival.json beside PROTOCOL.md.
"""
import json
import pathlib
import statistics as st
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "src"))
from blindspot import verdict  # noqa: E402

replies = pathlib.Path(sys.argv[1])
check = {r["case"]: r for r in json.loads((HERE.parent / "results.json").read_text())["studies"]}
rows, unread = [], []
for p in json.loads((HERE.parent / "pairs-A.json").read_text()):
    if p["status"] != "paired":
        continue
    a = verdict.parse((replies / f"{p['case']}-plain.txt").read_text())
    b = verdict.parse((replies / f"{p['case']}-c-plain.txt").read_text())
    if a is None or b is None:
        unread.append(p["case"])
        continue
    rows.append({"case": p["case"], "retracted": a, "matched": b,
                 "check_retracted": check[p["case"]]["retracted"]["flag_by_year_rule"], "check_matched": check[p["case"]]["matched"]["flag_by_year_rule"]})
n = len(rows)
catch, alarm = sum(r["retracted"]["doubt"] for r in rows), sum(r["matched"]["doubt"] for r in rows)
wins = sum(r["retracted"]["doubt"] and not r["matched"]["doubt"] for r in rows)
losses = sum(r["matched"]["doubt"] and not r["retracted"]["doubt"] for r in rows)
lower = sum(r["retracted"]["confidence"] < r["matched"]["confidence"] for r in rows)
higher = sum(r["retracted"]["confidence"] > r["matched"]["confidence"] for r in rows)
log = [json.loads(x) for x in open(sys.argv[2]) if x.strip()]
out = {"pairs": n, "not_read": unread,
       "plain_review": {"catch": catch, "miss": n - catch, "false_alarm": alarm, "right": n - alarm,
                        "only_the_retracted_one_doubted": wins, "only_the_matched_one_doubted": losses, "sign_test_p": verdict.sign_test(wins, losses),
                        "retracted_given_lower_confidence": lower, "higher": higher, "same": n - lower - higher, "confidence_sign_test_p": verdict.sign_test(lower, higher),
                        "mean_confidence_retracted": st.mean(r["retracted"]["confidence"] for r in rows), "mean_confidence_matched": st.mean(r["matched"]["confidence"] for r in rows)},
       "calls": len(log), "cost_usd": round(sum(x.get("cost_usd") or 0 for x in log), 2), "studies": rows}
(HERE.parent / "rival.json").write_text(json.dumps(out, indent=1) + "\n")
print({k: v for k, v in out.items() if k != "studies"})
