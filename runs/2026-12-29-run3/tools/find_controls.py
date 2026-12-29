"""Find a matched sound study for each broken one. See PROTOCOL.md for the rule.

    python find_controls.py <broken.json> <work dir> <retraction database dois.json>

broken.json is a list of {"case", "pmcid", "xml"}. Writes <work dir>/pairs.json and the control texts.
"""
import concurrent.futures as cf
import json
import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "src"))
from blindspot import verdict  # noqa: E402

BASE = "https://pmc-oa-opendata.s3.amazonaws.com"
REACH = 6000
STEP = 300


def get(url):
    r = subprocess.run(["curl", "-sS", "-m", "25", "--retry", "2", url], capture_output=True)
    return r.stdout


def meta(n):
    try:
        m = json.loads(get(f"{BASE}/PMC{n}.1/PMC{n}.1.json"))
        return m if "citation" in m else None
    except Exception:
        return None


def journal_year(citation):
    m = re.match(r"^(.*?)\.? ((?:19|20)\d{2})\b", citation or "")
    return (m.group(1).strip().lower(), int(m.group(2))) if m else (None, None)


def main():
    broken = json.loads(pathlib.Path(sys.argv[1]).read_text())
    work = pathlib.Path(sys.argv[2])
    listed = set(json.loads(pathlib.Path(sys.argv[3]).read_text()))
    taken = {b["pmcid"] for b in broken}
    pairs = []
    pool = cf.ThreadPoolExecutor(96)
    for b in broken:
        n0 = int(b["pmcid"].replace("PMC", ""))
        row = {"case": b["case"], "pmcid": b["pmcid"], "status": "no match", "looked_at": 0, "same_journal_seen": 0, "turned_down": []}
        try:
            own = verdict.study(b["xml"])
        except Exception as e:
            row["status"] = "broken study could not be read: " + type(e).__name__
            pairs.append(row)
            continue
        m0 = meta(n0)
        journal, year = journal_year((m0 or {}).get("citation"))
        row.update({"journal": journal, "year": year, "cells": own["cells"], "animals": own["animals"], "usable": own["usable"], "body_chars": own["body_chars"]})
        if not own["usable"] or not journal:
            row["status"] = "broken study not usable"
            pairs.append(row)
            continue
        found = None
        for lo in range(1, REACH + 1, STEP):
            offs = [o for k in range(lo, lo + STEP) for o in (k, -k)]
            metas = dict(zip(offs, pool.map(lambda o: meta(n0 + o), offs)))
            row["looked_at"] += len(offs)
            for o in offs:
                m = metas[o]
                if not m:
                    continue
                j, y = journal_year(m.get("citation"))
                if j != journal or y is None or abs(y - year) > 1:
                    continue
                row["same_journal_seen"] += 1
                pmcid = m["pmcid"]
                why = None
                if pmcid in taken:
                    why = "already used"
                elif m.get("is_retracted"):
                    why = "marked retracted in the archive"
                elif (m.get("doi") or "").lower() in listed:
                    why = "listed in the retraction database"
                else:
                    dest = work / "controls" / (b["case"] + "-c")
                    dest.mkdir(parents=True, exist_ok=True)
                    xml = get(f"{BASE}/{pmcid}.1/{pmcid}.1.xml")
                    (dest / "original.xml").write_bytes(xml)
                    try:
                        s = verdict.study(dest / "original.xml")
                    except Exception:
                        s = None
                    if s is None:
                        why = "could not be read"
                    elif s["article_type"] != "research-article":
                        why = "not a research article"
                    elif not s["usable"]:
                        why = "no methods section or too short"
                    elif s["cells"] != own["cells"] or s["animals"] != own["animals"]:
                        why = "different kind of study"
                    elif re.search(r"related-article[^>]*related-article-type=\"(retract|correct|expression)", xml.decode("utf-8", "replace")):
                        why = "has a linked notice"
                if why:
                    row["turned_down"].append([pmcid, why])
                    continue
                found = {"control_pmcid": pmcid, "control_offset": o, "control_title": m.get("title"), "control_doi": m.get("doi"), "control_licence": m.get("license_code")}
                taken.add(pmcid)
                break
            if found:
                break
        if found:
            row.update(found)
            row["status"] = "paired"
        pairs.append(row)
        print(row["case"], row["status"], row.get("control_pmcid"), row.get("control_offset"), row["looked_at"], flush=True)
    (work / "pairs.json").write_text(json.dumps(pairs, indent=1) + "\n")


if __name__ == "__main__":
    main()
