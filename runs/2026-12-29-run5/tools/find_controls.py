"""Find a matched study for each fresh case. The fourth run's rule with two more tests. See PROTOCOL.md.

    python find_controls.py <broken.json with xml paths> <work dir> <retraction database dois.json> [group]

Writes <work dir>/pairs-<group>.json and the matched studies under <work dir>/controls.
"""
import concurrent.futures as cf
import json
import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "src"))
from blindspot import lookup, verdict  # noqa: E402

BASE = "https://pmc-oa-opendata.s3.amazonaws.com"
REACH = 6000
STEP = 300
CANCER = re.compile(r"cancer|tumou?r|carcinoma|sarcoma|leuka?emi|lymphoma|glioma|melanoma|blastoma|myeloma|metasta|neoplas", re.I)
LINES = re.compile(r"\bcell lines?\b", re.I)
CHINA = re.compile(r"China|P\.? ?R\.? ?C\b|Taiwan|Hong Kong")


def get(url):
    return subprocess.run(["curl", "-sS", "-m", "25", "--retry", "2", url], capture_output=True).stdout


def meta(n):
    try:
        m = json.loads(get(f"{BASE}/PMC{n}.1/PMC{n}.1.json"))
        return m if "citation" in m else None
    except Exception:
        return None


def journal_year(citation):
    m = re.match(r"^(.*?)\.? ((?:19|20)\d{2})\b", citation or "")
    return (m.group(1).strip().lower(), int(m.group(2))) if m else (None, None)


def kind(xml_path):
    """The crude tests two studies must agree on."""
    s = verdict.study(xml_path)
    text, _ = lookup.full_text(xml_path)
    s["cancer"] = bool(CANCER.search(s["title"] + " " + s["abstract"]))
    s["lines"] = bool(LINES.search(text))
    s["lines3"] = len(LINES.findall(text)) >= 3
    raw = pathlib.Path(xml_path).read_text(encoding="utf-8", errors="replace")
    s["china"] = bool(CHINA.search(" ".join(re.sub(r"<[^>]+>", " ", a) for a in re.findall(r"<aff[ >].*?</aff>", raw, flags=re.S))))
    return s


def main():
    group = sys.argv[4] if len(sys.argv) > 4 else None
    broken = [b for b in json.loads(pathlib.Path(sys.argv[1]).read_text()) if group in (None, b["group"])]
    work = pathlib.Path(sys.argv[2])
    listed = set(json.loads(pathlib.Path(sys.argv[3]).read_text()))
    taken = {b["pmcid"] for b in json.loads(pathlib.Path(sys.argv[1]).read_text())}
    pairs = []
    pool = cf.ThreadPoolExecutor(96)
    for b in broken:
        n0 = int(b["pmcid"].replace("PMC", ""))
        row = {"case": b["case"], "group": b["group"], "pmcid": b["pmcid"], "status": "no match", "looked_at": 0, "same_journal_seen": 0, "turned_down": []}
        try:
            own = kind(b["xml"])
        except Exception as e:
            row["status"] = "retracted study could not be read: " + type(e).__name__
            pairs.append(row)
            continue
        journal, year = (b["journal"] or "").lower(), b["year"]
        tests = ("cells", "animals", "cancer", "lines", "lines3", "china")
        row.update({"journal": journal, "year": year, "usable": own["usable"], "body_chars": own["body_chars"], **{t: own[t] for t in tests}})
        if not own["usable"] or not journal:
            row["status"] = "retracted study not usable"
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
                        s = kind(dest / "original.xml")
                    except Exception:
                        s = None
                    if s is None:
                        why = "could not be read"
                    elif s["article_type"] != "research-article":
                        why = "not a research article"
                    elif not s["usable"]:
                        why = "no methods section or too short"
                    elif any(s[t] != own[t] for t in tests):
                        why = "different kind of study: " + ", ".join(t for t in tests if s[t] != own[t])
                    elif re.search(r"related-article[^>]*related-article-type=\"(retract|correct|expression)", xml.decode("utf-8", "replace")):
                        why = "has a linked notice"
                if why:
                    row["turned_down"].append([pmcid, why])
                    continue
                found = {"control_pmcid": pmcid, "control_offset": o, "control_year": y, "control_title": m.get("title"), "control_doi": m.get("doi"), "control_licence": m.get("license_code")}
                taken.add(pmcid)
                break
            if found:
                break
        if found:
            row.update(found)
            row["status"] = "paired"
        pairs.append(row)
        print(row["case"], row["status"], row.get("control_pmcid"), row.get("control_offset"), row["looked_at"], flush=True)
        (work / f"pairs-{group or 'all'}.json").write_text(json.dumps(pairs, indent=1) + "\n")


if __name__ == "__main__":
    main()
