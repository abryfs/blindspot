"""Fourth run: a lookup with no model in it.

Does a study name a cell line that a public register already lists as misidentified?
The register is two public lists, each with the year a line was reported.
1. Version 8 of the ICLAC list, as published in the data file of Horbach and Halffman,
   PLoS One 2017 (PMC5638414, file pone.0186281.s002.xlsx). The same paper's supporting
   file names the cell lines whose names are too short or too common to search for
   alone. Those rules are taken from it unchanged.
2. Table 3 of Huang and others, PLoS One, January 2017 (PMC5249119): cell lines
   established in China that were found misidentified. Reported year 2017.

    python -m blindspot.lookup register <s002.xlsx> <s001.docx> <huang.xml>   print the names and rules
    python -m blindspot.lookup study <register.json> <article.xml>   print what one study matches
"""
import html
import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

# Two rules of my own, added after trying the lookup on the studies of the third run only.
# McCoy is also the name of a culture medium. HEK is used as short for HEK293, a different line.
OWN_WITH_CELL = {"mccoy"}
OWN_LEFT_OUT = {"hek"}
SHORT = 4  # a name with fewer letters and digits than this counts only with "cell" after it

GIVEAWAY = re.compile(r"retract|withdrawn|expression of concern|erratum|corrigend|correction to|misidentif|cross-contaminat", re.I)


def _cells(xlsx):
    z = zipfile.ZipFile(xlsx)
    shared = z.read("xl/sharedStrings.xml").decode("utf-8", "replace")
    strings = [re.sub(r"<[^>]+>", "", re.sub(r"<rPh.*?</rPh>", "", m, flags=re.S)) for m in re.findall(r"<si>(.*?)</si>", shared, flags=re.S)]
    sheet = z.read("xl/worksheets/sheet1.xml").decode("utf-8", "replace")
    for r in re.findall(r"<row [^>]*>(.*?)</row>", sheet, flags=re.S):
        row = {}
        for ref, attrs, body in re.findall(r'<c r="([A-Z]+)\d+"([^>]*?)(?:/>|>(.*?)</c>)', r, flags=re.S):
            v = re.search(r"<v>(.*?)</v>", body or "", flags=re.S)
            if v:
                val = strings[int(v.group(1))] if 't="s"' in attrs else v.group(1)
                row[ref] = re.sub(r"\s+", " ", html.unescape(val)).strip()
        yield row


def _rules(docx):
    """The two columns of the paper's Table S1: names searched only with 'cell' after them, and names left out."""
    t = zipfile.ZipFile(docx).read("word/document.xml").decode("utf-8", "replace")
    lines = [html.unescape(re.sub(r"<[^>]+>", "", p)).strip() for p in re.findall(r"<w:p[ >].*?</w:p>", t, flags=re.S)]
    lines = lines[: next(i for i, x in enumerate(lines) if "Table S1" in x)]
    lines = [x for x in lines if x and not x.startswith(("Supporting", "Cell lines that", "because of"))]
    with_cell = [x[: -len("cell*")].strip() for x in lines if x.endswith("cell*")]
    left_out = [re.sub(r"\s*[\[(].*$", "", x).strip() for x in lines if not x.endswith("cell*")]
    return with_cell, left_out


def key(name):
    return re.sub(r"[^a-z0-9]", "", name.lower())


def register(xlsx, docx):
    with_cell, left_out = _rules(docx)
    with_cell, left_out = {key(x) for x in with_cell}, {key(x) for x in left_out}
    out = []
    for row in _cells(xlsx):
        name = re.sub(r"\s*[\[(].*$", "", row.get("A", "")).strip()
        year = re.search(r"(19|20)\d{2}", row.get("I", ""))
        if not re.match(r"CVCL_", row.get("D", "")) and not year:
            continue  # header and note rows
        if not name or not year:
            continue
        k = key(name)
        rule = "left out" if k in left_out | OWN_LEFT_OUT else "with cell" if (k in with_cell | OWN_WITH_CELL or len(k) < SHORT) else "alone"
        out.append({"name": name, "claimed": row.get("C", ""), "actually": row.get("E", ""), "reported": int(year.group(0)), "rule": rule, "list": "ICLAC v8"})
    return out


def huang_table3(xml_path):
    """Names in Table 3 of Huang 2017, with the footnote marks taken off the end."""
    x = open(xml_path, encoding="utf-8").read()
    table = next(t for t in re.findall(r"<table-wrap.*?</table-wrap>", x, flags=re.S) if "established by Chinese" in t)
    names = []
    for r in re.findall(r"<tr[^>]*>(.*?)</tr>", table, flags=re.S):
        cells = re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", r, flags=re.S)
        if not cells:
            continue
        first = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", cells[0])).strip()
        name = re.sub(r"[abc]{1,2}\d?$", "", first)
        if name and name != "Cell line" and name not in names:
            names.append(name)
    return [{"name": n, "claimed": "", "actually": "", "reported": 2017, "rule": "with cell" if len(key(n)) < SHORT else "alone", "list": "Huang 2017"} for n in names]


def pattern(entry):
    """A name matches whatever the hyphens and spaces. A name with no digit must keep its capitals."""
    runs = re.findall(r"[A-Za-z]+|\d+", entry["name"])
    body = r"[-\s./]?".join(map(re.escape, runs))
    if entry["rule"] == "with cell":
        body += r"[-\s]?cells?\b"
    flags = re.I if re.search(r"\d", entry["name"]) else 0
    return re.compile(r"(?<![A-Za-z0-9])" + body + r"(?![A-Za-z0-9])", flags)


def text_of(node):
    return re.sub(r"\s+", " ", "".join(node.itertext())).strip()


def full_text(xml_path):
    """Title, abstract and every paragraph, heading, caption and table cell of the body.
    A piece that mentions a retraction, a correction or misidentification is left out,
    so that a notice printed inside the article cannot produce a match."""
    root = ET.parse(xml_path).getroot()
    for node in root.iter():
        if isinstance(node.tag, str) and "}" in node.tag:
            node.tag = node.tag.split("}", 1)[1]
    pieces, removed = [], 0
    title = root.find(".//front//article-title")
    nodes = ([title] if title is not None else []) + [p for ab in root.findall(".//front//abstract") for p in ab.iter("p")]
    body = root.find(".//body")
    if body is not None:
        nodes += [n for n in body.iter() if n.tag in ("p", "title", "td", "th")]
    for n in nodes:
        t = text_of(n)
        if not t:
            continue
        if GIVEAWAY.search(t):
            removed += 1
        else:
            pieces.append(t)
    return "\n".join(pieces), removed


def matches(reg, text, published=None):
    """Register entries named in the text. With a year, only those reported before it."""
    out = []
    for e in reg:
        if e["rule"] == "left out":
            continue
        m = pattern(e).search(text)
        if m and (published is None or e["reported"] < published):
            out.append({"name": e["name"], "as_written": m.group(0), "reported": e["reported"], "actually": e["actually"]})
    return out


if __name__ == "__main__":
    if sys.argv[1] == "register":
        both = register(sys.argv[2], sys.argv[3])
        have = {key(e["name"]) for e in both}
        both += [e for e in huang_table3(sys.argv[4]) if key(e["name"]) not in have]
        print(json.dumps(both, indent=1))
    elif sys.argv[1] == "study":
        reg = json.loads(open(sys.argv[2]).read())
        text, removed = full_text(sys.argv[3])
        print(json.dumps(matches(reg, text), indent=1))
