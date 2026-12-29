"""Count the four outcomes for the first process, the second, and the two stacked.

    python score.py <register.json> <studies.json> <replies dir> <out.json>

studies.json is a list of {"study", "xml", "set", "kind"}. A matched study is named <case>-c.
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "src"))
from blindspot import lookup, stack, verdict  # noqa: E402

reg = json.loads(pathlib.Path(sys.argv[1]).read_text())
studies = json.loads(pathlib.Path(sys.argv[2]).read_text())
replies = pathlib.Path(sys.argv[3])
rows = {}
for s in studies:
    text, _ = lookup.full_text(s["xml"])
    year = stack.pub_year(s["xml"])
    reply = (replies / f"{s['study']}.txt").read_text()
    one = stack.first(reg, text, year)
    two = stack.second(reply, text, year)
    named = stack.parse(reply)
    rows[s["study"]] = {"set": s["set"], "kind": s["kind"], "year": year, "first": [m["as_written"] for m in one],
                        "second": [f"{i['name']} ({i['year']})" for i in two],
                        "named_but_dropped": [f"{i['name']} ({i['year']})" for i in named if i not in two],
                        "reply_read": reply.strip().upper().startswith(("NONE", "FLAG"))}


def count(cases, flag):
    n = len(cases)
    catch, alarm = sum(flag(rows[c]) for c in cases), sum(flag(rows[c + "-c"]) for c in cases)
    wins = sum(flag(rows[c]) and not flag(rows[c + "-c"]) for c in cases)
    losses = sum(flag(rows[c + "-c"]) and not flag(rows[c]) for c in cases)
    return {"pairs": n, "catch": catch, "miss": n - catch, "false_alarm": alarm, "right": n - alarm,
            "only_the_retracted_one_flagged": wins, "only_the_matched_one_flagged": losses, "sign_test_p": verdict.sign_test(wins, losses)}


out = {"counts": {}, "studies": rows}
for name in sorted({r["set"] for r in rows.values()}):
    cases = [c for c, r in rows.items() if r["set"] == name and r["kind"] == "retracted"]
    out["counts"][name] = {"first process": count(cases, lambda r: bool(r["first"])),
                           "second process": count(cases, lambda r: bool(r["second"])),
                           "second process, only on what the first let through": count([c for c in cases], lambda r: bool(r["second"]) and not r["first"]),
                           "both stacked": count(cases, lambda r: bool(r["first"]) or bool(r["second"]))}
    for k, v in out["counts"][name].items():
        print(name, "|", k, "|", {x: v[x] for x in ("pairs", "catch", "false_alarm", "only_the_retracted_one_flagged", "only_the_matched_one_flagged")}, round(v["sign_test_p"], 5))
print("replies not in the asked form:", [c for c, r in rows.items() if not r["reply_read"]])
pathlib.Path(sys.argv[4]).write_text(json.dumps(out, indent=1) + "\n")
