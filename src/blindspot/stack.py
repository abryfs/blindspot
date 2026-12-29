"""Fifth run: two processes, one on top of the other.

The first is the lookup of the fourth run: code and two public lists.
The second covers what the first is weak at. A model reads the study and names any
material with a dated public report against it. Code then keeps a named item only if
its name is really in the study's text and the report is older than the study.
A study is flagged if either process flags it.
"""
import re
import xml.etree.ElementTree as ET

from . import lookup


def pub_year(xml_path):
    """The earliest year among the publication dates the article file gives."""
    root = ET.parse(xml_path).getroot()
    years = []
    for node in root.iter():
        tag = node.tag.split("}", 1)[-1] if isinstance(node.tag, str) else ""
        if tag == "pub-date":
            for child in node:
                if child.tag.split("}", 1)[-1] == "year" and (child.text or "").strip().isdigit():
                    years.append(int(child.text.strip()))
        if tag == "body":
            break
    return min(years) if years else None


def parse(reply):
    """The FLAG lines of a reply: name, year, report. A line with no readable year is dropped."""
    items = []
    for line in reply.splitlines():
        parts = [p.strip() for p in line.strip().lstrip("-* ").split("|")]
        if len(parts) >= 3 and parts[0].upper().startswith("FLAG"):
            year = re.search(r"(18|19|20)\d{2}", parts[2])
            if year:
                items.append({"name": parts[1], "year": int(year.group(0)), "report": parts[3] if len(parts) > 3 else ""})
    return items


def in_text(name, squeezed):
    """True if the name, or one part of it between brackets, slashes or commas, is written in the text."""
    for part in re.split(r"[()/,;]| and | or ", name):
        k = lookup.key(part)
        if len(k) >= 3 and k in squeezed:
            return True
    return False


def second(reply, text, year):
    """Items the model named that are in the text and whose report is older than the study."""
    squeezed = lookup.key(text)
    return [i for i in parse(reply) if in_text(i["name"], squeezed) and i["year"] < year]


def first(reg, text, year):
    return lookup.matches(reg, text, year)
