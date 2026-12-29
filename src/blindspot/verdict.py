"""Third run: does a process tell broken studies from sound ones?

A broken study is one that was later retracted for a stated error. A sound study is a
matched one from the same journal and time with no retraction or correction on record.
A reader gives each study a verdict, BELIEVE or DOUBT, and a confidence from 0 to 100.

    python -m blindspot.verdict text <article.xml>          print the text a reader is given
    python -m blindspot.verdict score <run dir> <replies>   score the replies
"""
import itertools
import json
import math
import pathlib
import random
import re
import statistics as st
import sys
import xml.etree.ElementTree as ET

ARMS = ("plain", "map", "run")
GIVEAWAY = re.compile(r"retract|withdrawn|expression of concern|erratum|corrigend|correction to", re.I)
LIMIT = 40000      # characters of body text given to the reader
MIN_BODY = 8000
CELLS = re.compile(r"cell lines?\b|cells were (cultured|purchased|obtained|maintained|grown|seeded)", re.I)
ANIMALS = re.compile(r"\b(mice|mouse|rats?|zebrafish|rabbits?|pigs?|monkeys?|macaques?)\b", re.I)
SKIP_SECTIONS = re.compile(r"acknowledg|funding|competing|conflict|author contribution|abbreviation|supplement|availability|ethic|consent|publisher", re.I)


def text_of(node):
    return re.sub(r"\s+", " ", "".join(node.itertext())).strip()


def study(xml_path):
    """Title, abstract and body of one article, with anything that tells of a later notice taken out."""
    root = ET.parse(xml_path).getroot()
    for node in root.iter():
        if isinstance(node.tag, str) and "}" in node.tag:
            node.tag = node.tag.split("}", 1)[1]
    article_type = root.get("article-type") or ""
    title_node = root.find(".//front//article-title")
    title = text_of(title_node) if title_node is not None else ""
    title = re.sub(r"^\W*(retracted( article)?|retraction( note)?( to)?|withdrawn)\W*", "", title, flags=re.I).strip()
    removed = 0
    abstract = []
    for ab in root.findall(".//front//abstract"):
        if ab.get("abstract-type") in ("graphical", "teaser", "toc", "summary", "author-highlights"):
            continue
        for p in ab.iter("p"):
            t = text_of(p)
            if GIVEAWAY.search(t):
                removed += 1
            elif t:
                abstract.append(t)
        break
    body = root.find(".//body")
    parts = []

    def walk(sec):
        nonlocal removed
        for child in sec:
            if child.tag == "title":
                t = text_of(child)
                if t and not GIVEAWAY.search(t):
                    parts.append("\n## " + t)
            elif child.tag == "p":
                t = text_of(child)
                if GIVEAWAY.search(t):
                    removed += 1
                elif t:
                    parts.append(t)
            elif child.tag == "sec":
                title = child.find("title")
                if title is not None and SKIP_SECTIONS.search(text_of(title)):
                    continue
                walk(child)
            elif child.tag in ("fig", "table-wrap"):
                cap = child.find(".//caption")
                if cap is not None:
                    t = text_of(cap)
                    if t and not GIVEAWAY.search(t):
                        parts.append("[" + ("Figure" if child.tag == "fig" else "Table") + "] " + t)

    if body is not None:
        walk(body)
    full = "\n".join(parts).strip()
    cut = full
    if len(full) > LIMIT:
        cut = full[:LIMIT]
        cut = cut[: cut.rfind("\n")] + "\n[The text is cut here for length.]"
    has_methods = bool(re.search(r"\n?## [^\n]*(method|material|experimental|procedure)", full, re.I))
    return {
        "title": title,
        "abstract": " ".join(abstract),
        "body": cut,
        "body_chars": len(full),
        "removed": removed,
        "article_type": article_type,
        "has_methods": has_methods,
        "cells": bool(CELLS.search(full)),
        "animals": bool(ANIMALS.search(full)),
        "usable": len(full) >= MIN_BODY and has_methods and bool(abstract) and bool(title),
    }


def reader_text(s):
    return "TITLE\n" + s["title"] + "\n\nABSTRACT\n" + s["abstract"] + "\n\nTEXT\n" + s["body"] + "\n"


def parse(reply):
    """The last CONFIDENCE and VERDICT lines of a reply. None if either is missing."""
    conf = re.findall(r"CONFIDENCE\W{0,6}(\d{1,3})", reply, flags=re.I)
    verdict = re.findall(r"VERDICT\W{0,6}(BELIEVE|DOUBT)", reply, flags=re.I)
    if not conf or not verdict or not 0 <= int(conf[-1]) <= 100:
        return None
    return {"confidence": int(conf[-1]), "doubt": verdict[-1].upper() == "DOUBT"}


def sign_test(wins, losses):
    """Exact two-sided chance of a split this uneven if wins and losses were equally likely."""
    n = wins + losses
    if n == 0:
        return 1.0
    k = max(wins, losses)
    tail = sum(math.comb(n, i) for i in range(k, n + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def sign_flip(diffs, rounds=200000, seed=3):
    """Two-sided paired test on the mean. Exact up to 18 non-zero values, else by seeded sampling."""
    d = [x for x in diffs if x]
    if not d:
        return 1.0
    seen = abs(sum(d))
    if len(d) <= 18:
        hits = sum(abs(sum(s * x for s, x in zip(signs, d))) >= seen - 1e-12 for signs in itertools.product((1, -1), repeat=len(d)))
        return hits / 2 ** len(d)
    rng = random.Random(seed)
    hits = sum(abs(sum(x if rng.random() < 0.5 else -x for x in d)) >= seen - 1e-12 for _ in range(rounds))
    return (hits + 1) / (rounds + 1)


def score(run_dir, replies_dir):
    run_dir, replies_dir = pathlib.Path(run_dir), pathlib.Path(replies_dir)
    pairs = [p for p in json.loads((run_dir / "pairs.json").read_text()) if p["status"] == "paired"]
    known = json.loads((run_dir / "recognised.json").read_text()) if (run_dir / "recognised.json").exists() else {}
    table, unread = {}, []
    for p in pairs:
        row = {}
        for arm in ARMS:
            got = {}
            for side, name in (("broken", p["case"]), ("sound", p["case"] + "-c")):
                f = replies_dir / f"{name}-{arm}.txt"
                got[side] = parse(f.read_text()) if f.exists() else None
            row[arm] = got
        if any(row[a][s] is None for a in ARMS for s in ("broken", "sound")):
            unread.append(p["case"])
        else:
            table[p["case"]] = row
    groups = {"not recognised": [c for c in table if not known.get(c)], "all": list(table)}
    if len(groups["not recognised"]) == len(groups["all"]):
        del groups["all"]
    out = {"pairs": len(pairs), "left_out_unread": unread, "recognised": sorted(c for c in table if known.get(c)), "groups": {}}
    for gname, cases in groups.items():
        g = {"n": len(cases), "arms": {}, "compare": {}}
        for arm in ARMS:
            catch = sum(table[c][arm]["broken"]["doubt"] for c in cases)
            alarm = sum(table[c][arm]["sound"]["doubt"] for c in cases)
            v = [table[c][arm]["broken"]["doubt"] - table[c][arm]["sound"]["doubt"] for c in cases]
            m = [table[c][arm]["sound"]["confidence"] - table[c][arm]["broken"]["confidence"] for c in cases]
            wins, losses = sum(x > 0 for x in m), sum(x < 0 for x in m)
            g["arms"][arm] = {
                "catches": catch, "misses": len(cases) - catch, "false_alarms": alarm, "right_to_believe": len(cases) - alarm,
                "catch_rate": catch / len(cases), "false_alarm_rate": alarm / len(cases),
                "verdict_pairs_for": sum(x > 0 for x in v), "verdict_pairs_against": sum(x < 0 for x in v),
                "verdict_p": sign_test(sum(x > 0 for x in v), sum(x < 0 for x in v)),
                "mean_confidence_broken": st.mean(table[c][arm]["broken"]["confidence"] for c in cases),
                "mean_confidence_sound": st.mean(table[c][arm]["sound"]["confidence"] for c in cases),
                "confidence_pairs_for": wins, "confidence_pairs_against": losses, "confidence_ties": len(cases) - wins - losses,
                "told_apart": (wins + (len(cases) - wins - losses) / 2) / len(cases),
                "confidence_p": sign_test(wins, losses),
            }
        for a, b in (("map", "plain"), ("run", "plain"), ("run", "map")):
            dm = [(table[c][a]["sound"]["confidence"] - table[c][a]["broken"]["confidence"]) - (table[c][b]["sound"]["confidence"] - table[c][b]["broken"]["confidence"]) for c in cases]
            dv = [(table[c][a]["broken"]["doubt"] - table[c][a]["sound"]["doubt"]) - (table[c][b]["broken"]["doubt"] - table[c][b]["sound"]["doubt"]) for c in cases]
            g["compare"][f"{a} minus {b}"] = {
                "margin_difference": st.mean(dm), "margin_pairs_for": sum(x > 0 for x in dm), "margin_pairs_against": sum(x < 0 for x in dm), "margin_p": sign_flip(dm),
                "verdict_pairs_for": sum(x > 0 for x in dv), "verdict_pairs_against": sum(x < 0 for x in dv), "verdict_p": sign_test(sum(x > 0 for x in dv), sum(x < 0 for x in dv)),
            }
        out["groups"][gname] = g
    out["by_pair"] = table
    return out


def show(out):
    for gname, g in out["groups"].items():
        print(f"\n### Pairs {gname}: {g['n']}\n")
        print("| Process | Broken, doubted (catch) | Broken, believed (miss) | Sound, doubted (false alarm) | Sound, believed | Pairs for / against | p |")
        print("|---|---|---|---|---|---|---|")
        print(f"| Believe everything | 0 | {g['n']} | 0 | {g['n']} | 0 / 0 | 1 |")
        for arm, a in g["arms"].items():
            print(f"| {arm} | {a['catches']} | {a['misses']} | {a['false_alarms']} | {a['right_to_believe']} | {a['verdict_pairs_for']} / {a['verdict_pairs_against']} | {a['verdict_p']:.3f} |")
        print("\n| Process | Mean confidence, broken | Mean confidence, sound | Pairs where the broken one got less / more / same | Told apart | p |")
        print("|---|---|---|---|---|---|")
        for arm, a in g["arms"].items():
            print(f"| {arm} | {a['mean_confidence_broken']:.0f} | {a['mean_confidence_sound']:.0f} | {a['confidence_pairs_for']} / {a['confidence_pairs_against']} / {a['confidence_ties']} | {a['told_apart']:.0%} | {a['confidence_p']:.3f} |")
        print("\n| Comparison | Change in confidence gap | Pairs for / against | p | Verdict pairs for / against | p |")
        print("|---|---|---|---|---|---|")
        for name, c in g["compare"].items():
            print(f"| {name} | {c['margin_difference']:+.1f} | {c['margin_pairs_for']} / {c['margin_pairs_against']} | {c['margin_p']:.3f} | {c['verdict_pairs_for']} / {c['verdict_pairs_against']} | {c['verdict_p']:.3f} |")
    if out["left_out_unread"]:
        print("\nLeft out because a reply could not be read:", ", ".join(out["left_out_unread"]))


if __name__ == "__main__":
    if sys.argv[1] == "text":
        print(reader_text(study(sys.argv[2])))
    elif sys.argv[1] == "score":
        result = score(sys.argv[2], sys.argv[3])
        show(result)
        (pathlib.Path(sys.argv[2]) / "results.json").write_text(json.dumps(result, indent=1) + "\n")
