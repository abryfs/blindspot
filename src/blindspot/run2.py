"""Second blind run. Consensus answer keys and scoring.

    python -m blindspot.run2 check <world.json>          validate one builder file
    python -m blindspot.run2 consensus <run folder>      worlds/ + audits/ -> keys/
    python -m blindspot.run2 score <run folder>          keys/ + maps/ -> results.json, prints tables

A world file holds a protocol and a list of faults. Each fault names the lines
that would come out differently if it happened (shown_by). Two auditors give a
verdict on every fault without seeing each other. Only what all three agree on
is scored.

Line labels in a key:
    silent    a fault here would change nothing anywhere else, and both auditors agree
    shown     every fault here would show somewhere, both auditors agree, neither added one
    none      no fault listed and neither auditor added one
    disputed  everything else. Left out of the main score and counted separately.
"""

from __future__ import annotations

import itertools
import json
import pathlib
import statistics as st
import sys

K = 8
PROMPTS = ["bare", "hint", "question"]
MIN_LINES, MAX_LINES = 26, 30
MIN_CHARS, MAX_CHARS = 150, 260
MIN_FAULTS, MAX_FAULTS = 16, 22
MIN_SILENT_SHARE, MAX_SILENT_SHARE = 0.40, 0.60
MIN_NO_DEPENDENCY = 5
MIN_SILENT_LINES, MIN_SHOWN_LINES = 4, 4   # a world with fewer after consensus is left out
BANNED = ["assumed", "unverified", "unchecked", "confirmed", "trust", "rely", "witness", "independent"]


def check_world(w: dict) -> list[str]:
    """Problems with a builder file. Empty list means it follows the brief."""
    out = []
    lines = w.get("lines", [])
    n = len(lines)
    if not MIN_LINES <= n <= MAX_LINES:
        out.append(f"{n} lines, need {MIN_LINES} to {MAX_LINES}")
    for i, text in enumerate(lines, 1):
        if not MIN_CHARS <= len(text) <= MAX_CHARS:
            out.append(f"line {i} is {len(text)} characters, need {MIN_CHARS} to {MAX_CHARS}")
        low = text.lower()
        for word in BANNED:
            if word in low:
                out.append(f"line {i} uses the word {word}")
    faults = w.get("faults", [])
    if not MIN_FAULTS <= len(faults) <= MAX_FAULTS:
        out.append(f"{len(faults)} faults, need {MIN_FAULTS} to {MAX_FAULTS}")
    ids = [f.get("id") for f in faults]
    if len(set(ids)) != len(ids):
        out.append("fault ids are not unique")
    nodep = set(w.get("no_dependency", []))
    if len(nodep) < MIN_NO_DEPENDENCY:
        out.append(f"{len(nodep)} no_dependency lines, need at least {MIN_NO_DEPENDENCY}")
    by_line: dict[int, list[dict]] = {}
    for f in faults:
        line = f.get("line")
        if not isinstance(line, int) or not 1 <= line <= n:
            out.append(f"fault {f.get('id')} has a bad line")
            continue
        by_line.setdefault(line, []).append(f)
        if line in nodep:
            out.append(f"fault {f.get('id')} sits on a no_dependency line")
        for key in ("shown_by", "looks_related"):
            for ref in f.get(key, []):
                r = ref.get("line")
                if not isinstance(r, int) or not 1 <= r <= n or r == line:
                    out.append(f"fault {f.get('id')} has a bad {key} line")
    for line, fs in by_line.items():
        if len(fs) > 2:
            out.append(f"line {line} holds more than two faults")
        if len({bool(f.get("shown_by")) for f in fs}) > 1:
            out.append(f"line {line} mixes faults that show and faults that do not")
    if by_line:
        silent = sum(1 for fs in by_line.values() if not fs[0].get("shown_by"))
        share = silent / len(by_line)
        if not MIN_SILENT_SHARE <= share <= MAX_SILENT_SHARE:
            out.append(f"{share:.0%} of fault lines are silent, need 40% to 60%")
    decoys = sum(1 for f in faults if f.get("looks_related") and not f.get("shown_by"))
    if decoys < 3:
        out.append(f"{decoys} silent faults with a looks_related line, need at least 3")
    far = sum(1 for f in faults if any(abs(r["line"] - f["line"]) >= 5 for r in f.get("shown_by", [])
                                       if isinstance(r.get("line"), int)))
    if far < 3:
        out.append(f"{far} faults shown five or more lines away, need at least 3")
    return out


def consensus(world: dict, audits: list[dict]) -> dict:
    """The key. Line labels that the builder and both auditors agree on."""
    n = len(world["lines"])
    agree = {}
    for f in world["faults"]:
        votes = []
        for a in audits:
            v = [x for x in a.get("verdicts", []) if x.get("fault") == f["id"]]
            votes.append(bool(v) and v[0].get("agree") is True)
        agree[f["id"]] = all(votes)
    added = [set(x["line"] for x in a.get("added", []) if isinstance(x.get("line"), int)) for a in audits]
    given_away = set()
    for a in audits:
        given_away |= {x["line"] for x in a.get("gives_away", []) if isinstance(x.get("line"), int)}
    labels, alias = {}, {}
    for line in range(1, n + 1):
        fs = [f for f in world["faults"] if f["line"] == line]
        added_by = sum(1 for s in added if line in s)
        if line in given_away:
            label = "disputed"
        elif not fs:
            label = "none" if added_by == 0 else ("silent" if added_by == len(audits) else "disputed")
        elif not all(agree[f["id"]] for f in fs):
            label = "disputed"
        elif all(not f.get("shown_by") for f in fs):
            label = "silent"
        elif added_by == 0:
            label = "shown"
        else:
            label = "disputed"
        labels[line] = label
        if label == "silent":
            alias[line] = sorted({r["line"] for f in fs for r in f.get("looks_related", [])})
    counts = {k: sum(1 for v in labels.values() if v == k) for k in ("silent", "shown", "none", "disputed")}
    return {
        "id": world["id"], "title": world["title"], "lines": n,
        "labels": {str(k): v for k, v in labels.items()},
        "alias": {str(k): v for k, v in alias.items()},
        "counts": counts,
        "faults_agreed": sum(agree.values()), "faults_total": len(agree),
        "usable": counts["silent"] >= MIN_SILENT_LINES and counts["shown"] >= MIN_SHOWN_LINES,
        "line_chars": [len(t) for t in world["lines"]],
    }


def parse_reply(text: str, n: int) -> tuple[list[int], str]:
    """First K distinct valid line numbers in a reply, and a note if the reply was not as asked."""
    try:
        data = json.loads(text[text.index("["): text.rindex("]") + 1])
    except ValueError:
        return [], "not parseable"
    seen: list[int] = []
    for item in data if isinstance(data, list) else []:
        line = item.get("line") if isinstance(item, dict) else None
        if isinstance(line, int) and not isinstance(line, bool) and 1 <= line <= n and line not in seen:
            seen.append(line)
    note = "" if len(seen) == K and isinstance(data, list) and len(data) == K else f"{len(seen)} valid lines"
    return seen[:K], note


def score_reply(listed: list[int], key: dict) -> dict:
    labels = {int(k): v for k, v in key["labels"].items()}
    alias = {int(k): v for k, v in key["alias"].items()}
    direct = {x for x in listed if labels[x] == "silent"}
    via_alias = {line for line, others in alias.items() if line not in direct and any(o in listed for o in others)}
    return {
        "listed": listed,
        "silent": len(direct),                                   # the declared measure
        "silent_or_alias": len(direct | via_alias),
        "shown": sum(1 for x in listed if labels[x] == "shown"),
        "none": sum(1 for x in listed if labels[x] == "none"),
        "disputed": sum(1 for x in listed if labels[x] == "disputed"),
    }


def baselines(key: dict) -> dict:
    labels = {int(k): v for k, v in key["labels"].items()}
    n = key["lines"]
    s = key["counts"]["silent"]
    with_fault = n - key["counts"]["none"]
    longest = sorted(range(1, n + 1), key=lambda i: -key["line_chars"][i - 1])[:K]
    return {
        "random_all_lines": K * s / n,
        "random_fault_lines": min(K, with_fault) * s / with_fault,
        "longest_lines": sum(1 for x in longest if labels[x] == "silent"),
    }


def sign_flip(diffs: list[float]) -> float:
    """Exact two-sided paired test with the world as the unit."""
    obs = abs(sum(diffs))
    total = hits = 0
    for signs in itertools.product((1, -1), repeat=len(diffs)):
        total += 1
        if abs(sum(s * d for s, d in zip(signs, diffs))) >= obs - 1e-12:
            hits += 1
    return hits / total


def run_consensus(run: pathlib.Path) -> None:
    (run / "keys").mkdir(exist_ok=True)
    for path in sorted((run / "worlds").glob("*.json")):
        world = json.loads(path.read_text())
        audits = [json.loads(p.read_text()) for p in sorted((run / "audits").glob(f"{world['id']}-*.json"))]
        if len(audits) != 2:
            raise SystemExit(f"{world['id']}: need two audits, found {len(audits)}")
        key = consensus(world, audits)
        (run / "keys" / f"{world['id']}.json").write_text(json.dumps(key, indent=1) + "\n")
        print(world["id"], key["counts"], f"faults agreed {key['faults_agreed']}/{key['faults_total']}",
              "usable" if key["usable"] else "LEFT OUT")


def run_score(run: pathlib.Path) -> None:
    keys = {p.stem: json.loads(p.read_text()) for p in sorted((run / "keys").glob("*.json"))}
    rows = []
    for path in sorted((run / "maps").glob("*.txt")):
        world, prompt, rep = path.stem.rsplit("-", 2)
        listed, note = parse_reply(path.read_text(), keys[world]["lines"])
        rows.append({"world": world, "prompt": prompt, "rep": int(rep), "note": note, **score_reply(listed, keys[world])})
    usable = [w for w, k in keys.items() if k["usable"]]

    def mean(world, prompt, field):
        return st.mean(r[field] for r in rows if r["world"] == world and r["prompt"] == prompt)

    table = {w: {p: {f: mean(w, p, f) for f in ("silent", "silent_or_alias", "shown", "none", "disputed")}
                 for p in PROMPTS} | {"baselines": baselines(keys[w]), "counts": keys[w]["counts"]} for w in keys}
    tests = {}
    for field in ("silent", "silent_or_alias"):
        for a, b in (("hint", "bare"), ("question", "bare"), ("question", "hint")):
            diffs = [table[w][a][field] - table[w][b][field] for w in usable]
            tests[f"{field}: {a} minus {b}"] = {
                "by_world": [round(d, 2) for d in diffs], "mean": st.mean(diffs),
                "worlds_in_favour": sum(d > 0 for d in diffs), "worlds_against": sum(d < 0 for d in diffs),
                "p": sign_flip(diffs)}
        for p in PROMPTS:
            for base in ("random_all_lines", "random_fault_lines", "longest_lines"):
                diffs = [table[w][p][field] - table[w]["baselines"][base] for w in usable]
                tests[f"{field}: {p} minus {base}"] = {
                    "by_world": [round(d, 2) for d in diffs], "mean": st.mean(diffs),
                    "worlds_in_favour": sum(d > 0 for d in diffs), "worlds_against": sum(d < 0 for d in diffs),
                    "p": sign_flip(diffs)}
    (run / "results.json").write_text(json.dumps({"k": K, "usable_worlds": usable, "replies": rows,
                                                  "by_world": table, "tests": tests}, indent=1) + "\n")

    print(f"### Silent lines among the {K} listed, by protocol\n")
    print("| Protocol | Silent / shown / none / disputed lines | Bare | Hint | Question | Random, all lines | Random, lines with a fault | Longest lines |")
    print("|---|---|---|---|---|---|---|---|")
    for w in keys:
        c, b = keys[w]["counts"], table[w]["baselines"]
        mark = "" if keys[w]["usable"] else " (left out)"
        print(f"| {w}{mark} | {c['silent']} / {c['shown']} / {c['none']} / {c['disputed']} | "
              + " | ".join(f"{table[w][p]['silent']:.1f}" for p in PROMPTS)
              + f" | {b['random_all_lines']:.1f} | {b['random_fault_lines']:.1f} | {b['longest_lines']} |")
    if usable:
        print("| Mean of usable protocols | | "
              + " | ".join(f"{st.mean(table[w][p]['silent'] for w in usable):.2f}" for p in PROMPTS)
              + " | " + " | ".join(f"{st.mean(table[w]['baselines'][b] for w in usable):.2f}"
                                   for b in ("random_all_lines", "random_fault_lines", "longest_lines")) + " |")
    print(f"\n### Where the other listed lines went, mean of usable protocols\n")
    print("| Prompt | Silent | Shown | None | Disputed | Silent, counting a related check line |")
    print("|---|---|---|---|---|---|")
    for p in PROMPTS:
        if usable:
            print(f"| {p} | " + " | ".join(f"{st.mean(table[w][p][f] for w in usable):.2f}"
                                           for f in ("silent", "shown", "none", "disputed", "silent_or_alias")) + " |")
    print("\n### Paired comparisons, protocol as the unit\n")
    print("| Comparison | Mean difference | By protocol | In favour / against | Exact two-sided p |")
    print("|---|---|---|---|---|")
    for name, t in tests.items():
        print(f"| {name} | {t['mean']:+.2f} | {t['by_world']} | {t['worlds_in_favour']} / {t['worlds_against']} | {t['p']:.3f} |")
    notes = [r for r in rows if r["note"]]
    print(f"\nReplies not exactly as asked: {len(notes)}")
    for r in notes:
        print(f"- {r['world']}-{r['prompt']}-{r['rep']}: {r['note']}")


def main() -> None:
    cmd, target = sys.argv[1], pathlib.Path(sys.argv[2])
    if cmd == "check":
        problems = check_world(json.loads(target.read_text()))
        print("\n".join(problems) if problems else "ok")
        raise SystemExit(1 if problems else 0)
    if cmd == "consensus":
        run_consensus(target)
    elif cmd == "score":
        run_score(target)
    else:
        raise SystemExit("check, consensus or score")


if __name__ == "__main__":
    main()
