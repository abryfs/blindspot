"""Real cases. Published papers that were later retracted or shown wrong for a stated reason.

    python -m blindspot.real prep <case folder>          original.xml -> case.json (title, abstract, numbered passages)
    python -m blindspot.real key <run folder>            locators/ -> keys.json
    python -m blindspot.real score <run folder>          keys.json + maps/ + probes -> results.json, prints tables

A case is the methods section of the original paper, cut by this code into numbered
passages. The key is the passage that states the step the later account says went
wrong, as located by two readers who do not see each other. A reply lists K passages.
A hit is a reply that lists a key passage.
"""

from __future__ import annotations

import itertools
import json
import math
import pathlib
import random
import re
import statistics as st
import sys
import xml.etree.ElementTree as ET

K = 3
PROMPTS = ["bare", "hint", "question"]
MIN_PASSAGES, MAX_PASSAGES = 12, 50
SHORT = 120          # a passage shorter than this is joined to the next one
SKIP = {"table-wrap", "fig", "supplementary-material", "disp-formula", "inline-formula", "ref-list", "fn"}
METHOD_WORDS = re.compile(r"method|experimental|procedure|materials", re.I)
GIVEAWAY = re.compile(r"retract|withdrawn|expression of concern|erratum|corrigendum", re.I)


def text_of(el) -> str:
    parts = []

    def walk(e):
        if e.tag in SKIP or e.tag == "xref":
            if e.tail:
                parts.append(e.tail)
            return
        if e.text:
            parts.append(e.text)
        for c in e:
            walk(c)
        if e.tail:
            parts.append(e.tail)

    if el.text:
        parts.append(el.text)
    for c in el:
        walk(c)
    s = re.sub(r"\s+", " ", "".join(parts)).strip()
    return re.sub(r"\s*[\[(][\s,;–-]*[\])]", "", s)      # brackets left empty by removed citations


def find_methods(root):
    """The first section that is called methods and holds real text."""
    best = None
    for sec in root.iter("sec"):
        title = sec.find("title")
        name = (sec.get("sec-type") or "") + " " + (text_of(title) if title is not None else "")
        if METHOD_WORDS.search(name):
            size = sum(len(text_of(p)) for p in sec.iter("p"))
            if size > 1500:
                return sec
            if best is None:
                best = sec
    return best


def paragraphs(sec, heading=""):
    """Paragraphs in reading order. A sub-heading is put in front of its first paragraph."""
    out = []
    pending = heading
    for child in sec:
        if child.tag == "title":
            continue
        if child.tag == "p":
            t = text_of(child)
            if t:
                out.append((pending + ". " + t) if pending else t)
                pending = ""
        elif child.tag == "sec":
            title = child.find("title")
            out.extend(paragraphs(child, text_of(title) if title is not None else ""))
    return out


def split_long(text: str, limit: int) -> list[str]:
    if len(text) <= limit:
        return [text]
    sentences = re.split(r"(?<=[.;])\s+(?=[A-Z0-9(])", text)
    out, cur = [], ""
    for s in sentences:
        if cur and len(cur) + 1 + len(s) > limit:
            out.append(cur)
            cur = s
        else:
            cur = (cur + " " + s).strip()
    if cur:
        out.append(cur)
    return out


def cut(paras: list[str], limit: int) -> list[str]:
    pieces = [x for p in paras for x in split_long(p, limit)]
    out, carry = [], ""
    for p in pieces:
        p = (carry + " " + p).strip()
        if len(p) < SHORT:
            carry = p
        else:
            out.append(p)
            carry = ""
    if carry:
        if out:
            out[-1] += " " + carry
        else:
            out.append(carry)
    return out


def prep(folder: pathlib.Path) -> dict:
    root = ET.parse(folder / "original.xml").getroot()
    for el in root.iter():
        if "}" in el.tag:
            el.tag = el.tag.split("}", 1)[1]
    title_el = root.find(".//article-meta//article-title")
    title = text_of(title_el) if title_el is not None else ""
    title = re.sub(r"^\s*(retracted( article)?|retraction( note)?)\s*[:\-–]\s*", "", title, flags=re.I)
    abstract_el = root.find(".//article-meta//abstract")
    abstract = " ".join(text_of(p) for p in abstract_el.iter("p")) if abstract_el is not None else ""
    if not abstract and abstract_el is not None:
        abstract = text_of(abstract_el)
    body = root.find(".//body")
    sec = find_methods(body) if body is not None else None
    problems, removed = [], []
    passages: list[str] = []
    if sec is None:
        problems.append("no methods section found")
    else:
        paras = []
        for p in paragraphs(sec):
            (removed if GIVEAWAY.search(p) else paras).append(p)
        limit = 700
        passages = cut(paras, limit)
        while len(passages) > MAX_PASSAGES and limit < 4000:
            limit += 300
            passages = cut(paras, limit)
        if len(passages) < MIN_PASSAGES:
            problems.append(f"{len(passages)} passages, need at least {MIN_PASSAGES}")
        if len(passages) > MAX_PASSAGES:
            problems.append(f"{len(passages)} passages, more than {MAX_PASSAGES}")
    if GIVEAWAY.search(abstract):
        abstract = " ".join(s for s in re.split(r"(?<=[.])\s+", abstract) if not GIVEAWAY.search(s))
        removed.append("a sentence of the abstract")
    if not abstract:
        problems.append("no abstract")
    case = {"id": folder.name, "title": title, "abstract": abstract, "passages": passages,
            "removed_as_giveaway": len(removed), "problems": problems}
    (folder / "case.json").write_text(json.dumps(case, indent=1, ensure_ascii=False) + "\n")
    return case


def study_text(case: dict) -> str:
    lines = ["TITLE", case["title"], "", "ABSTRACT", case["abstract"], "", "METHODS"]
    lines += [f"{i}. {p}" for i, p in enumerate(case["passages"], 1)]
    return "\n".join(lines) + "\n"


def numbers_in(text: str, field: str, n: int, most: int) -> list[int]:
    try:
        data = json.loads(text[text.index("["): text.rindex("]") + 1])
    except ValueError:
        return []
    seen: list[int] = []
    for item in data if isinstance(data, list) else []:
        v = item.get(field) if isinstance(item, dict) else item
        if isinstance(v, int) and not isinstance(v, bool) and 1 <= v <= n and v not in seen:
            seen.append(v)
    return seen[:most]


def locator_reply(text: str, n: int) -> dict:
    try:
        data = json.loads(text[text.index("{"): text.rindex("}") + 1])
    except ValueError:
        return {"passages": [], "what": "", "bad": True}
    ps = [v for v in data.get("passages", []) if isinstance(v, int) and not isinstance(v, bool) and 1 <= v <= n]
    return {"passages": ps[:3], "what": str(data.get("what_went_wrong", "")), "kind": str(data.get("kind", "")),
            "honest_error": data.get("honest_error")}


def chance_of_hit(n: int, m: int, k: int = K) -> float:
    """Chance that k passages drawn at random from n include at least one of the m key passages."""
    return 1 - math.comb(n - m, k) / math.comb(n, k) if n - m >= k else 1.0


def sign_flip(diffs: list[float]) -> float:
    obs = abs(sum(diffs))
    if len(diffs) <= 18:
        signs_iter = itertools.product((1, -1), repeat=len(diffs))
        total = hits = 0
        for signs in signs_iter:
            total += 1
            hits += abs(sum(s * d for s, d in zip(signs, diffs))) >= obs - 1e-12
        return hits / total
    rng = random.Random(20261229)
    hits = sum(abs(sum(d if rng.random() < 0.5 else -d for d in diffs)) >= obs - 1e-12 for _ in range(200000))
    return hits / 200000


def run_key(run: pathlib.Path) -> None:
    keys = {}
    for folder in sorted((run / "cases").iterdir()):
        case = json.loads((folder / "case.json").read_text())
        n = len(case["passages"])
        locs = [locator_reply(p.read_text(), n) for p in sorted((run / "locators").glob(f"{case['id']}-*.txt"))]
        if len(locs) != 2:
            raise SystemExit(f"{case['id']}: need two locator replies, found {len(locs)}")
        both = sorted(set(locs[0]["passages"]) & set(locs[1]["passages"]))
        honest = all(x.get("honest_error") is True for x in locs)
        if not honest:
            status = "left out: a locator did not read the account as an honest error with a stated cause"
        elif not locs[0]["passages"] and not locs[1]["passages"]:
            status = "left out: neither locator found the failed step in the methods"
        elif not both:
            status = "left out: the locators named different passages"
        else:
            status = "in"
        keys[case["id"]] = {"title": case["title"], "n": n, "key": both, "status": status,
                            "locator_a": locs[0], "locator_b": locs[1],
                            "passage_chars": [len(p) for p in case["passages"]]}
        print(case["id"], status, both)
    (run / "keys.json").write_text(json.dumps(keys, indent=1, ensure_ascii=False) + "\n")


def run_score(run: pathlib.Path) -> None:
    keys = json.loads((run / "keys.json").read_text())
    known = json.loads((run / "recognised.json").read_text()) if (run / "recognised.json").exists() else {}
    cases = [c for c, k in keys.items() if k["status"] == "in"]
    rows = []
    for path in sorted((run / "maps").glob("*.txt")):
        case, prompt, rep = path.stem.rsplit("-", 2)
        if case not in cases:
            continue
        listed = numbers_in(path.read_text(), "passage", keys[case]["n"], K)
        key = set(keys[case]["key"])
        first = next((i for i, x in enumerate(listed, 1) if x in key), None)
        rows.append({"case": case, "prompt": prompt, "rep": int(rep), "listed": listed,
                     "hit": first is not None, "first_key_at": first, "short": len(listed) < K})
    table = {}
    for c in cases:
        k = keys[c]
        longest = sorted(range(1, k["n"] + 1), key=lambda i: -k["passage_chars"][i - 1])[:K]
        table[c] = {p: st.mean(r["hit"] for r in rows if r["case"] == c and r["prompt"] == p) for p in PROMPTS}
        table[c] |= {"random": chance_of_hit(k["n"], len(k["key"])), "longest": float(bool(set(longest) & set(k["key"]))),
                     "n": k["n"], "key": k["key"], "recognised": bool(known.get(c, False))}

    def compare(group, a, b):
        diffs = [table[c][a] - table[c][b] for c in group]
        return {"cases": len(group), "mean_a": st.mean(table[c][a] for c in group), "mean_b": st.mean(table[c][b] for c in group),
                "mean_difference": st.mean(diffs), "in_favour": sum(d > 0 for d in diffs),
                "against": sum(d < 0 for d in diffs), "p": sign_flip(diffs)}

    groups = {"all cases": cases, "not recognised": [c for c in cases if not table[c]["recognised"]],
              "recognised": [c for c in cases if table[c]["recognised"]]}
    for kind in sorted({keys[c]["locator_a"].get("kind", "") for c in cases}):
        groups[f"kind, {kind}"] = [c for c in cases if keys[c]["locator_a"].get("kind", "") == kind]
    pairs = [("hint", "bare"), ("question", "hint"), ("question", "bare")] + [(p, b) for p in PROMPTS for b in ("random", "longest")]
    tests = {g: {f"{a} minus {b}": compare(cs, a, b) for a, b in pairs} for g, cs in groups.items() if len(cs) >= 2}
    (run / "results.json").write_text(json.dumps({"k": K, "cases": cases, "replies": rows, "by_case": table, "tests": tests},
                                                 indent=1) + "\n")
    print(f"### Share of replies that list the failed step among their {K} passages, by case\n")
    print("| Case | Passages | Key | Recognised | Bare | Hint | Question | Random | Longest passages |")
    print("|---|---|---|---|---|---|---|---|---|")
    for c in cases:
        t = table[c]
        print(f"| {c} | {t['n']} | {t['key']} | {'yes' if t['recognised'] else 'no'} | "
              + " | ".join(f"{t[p]:.0%}" for p in PROMPTS) + f" | {t['random']:.0%} | {t['longest']:.0%} |")
    for g, cs in groups.items():
        if cs:
            print(f"| **Mean, {g} ({len(cs)})** | | | | " + " | ".join(f"{st.mean(table[c][p] for c in cs):.0%}" for p in PROMPTS)
                  + f" | {st.mean(table[c]['random'] for c in cs):.0%} | {st.mean(table[c]['longest'] for c in cs):.0%} |")
    print("\n### Paired comparisons, case as the unit\n")
    for g, ts in tests.items():
        print(f"**{g}**\n")
        print("| Comparison | First | Second | Difference | Cases for / against | Two-sided p |")
        print("|---|---|---|---|---|---|")
        for name, t in ts.items():
            print(f"| {name} | {t['mean_a']:.0%} | {t['mean_b']:.0%} | {t['mean_difference']:+.0%} | {t['in_favour']} / {t['against']} | {t['p']:.3f} |")
        print()
    out = [f"- {c}: {k['status']}" for c, k in keys.items() if k["status"] != "in"]
    print(f"Cases left out at the key step: {len(out)}")
    print("\n".join(out))
    print(f"\nReplies with fewer than {K} valid passages: {sum(r['short'] for r in rows)} of {len(rows)}")


def main() -> None:
    cmd, target = sys.argv[1], pathlib.Path(sys.argv[2])
    if cmd == "prep":
        case = prep(target)
        print(target.name, len(case["passages"]), "passages", "; ".join(case["problems"]) or "ok")
    elif cmd == "key":
        run_key(target)
    elif cmd == "score":
        run_score(target)
    else:
        raise SystemExit("prep, key or score")


if __name__ == "__main__":
    main()
