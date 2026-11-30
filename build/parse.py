"""Parse session markdown files (content/sNN.md) into Python dicts.

Format (one key per line):
# S01 | Session title
ICan: ...            (repeatable)
Wrong: ...           (repeatable)
Materials: ...

## Slide
Type: title|concept|activity|check|recap|levelup|puzzle
Title: ...
Minutes: 3
- bullet text        (max 3)
Table: table_id      (followed by markdown table rows starting with |)
Visual: diagram_name (PNG in diagrams/out/)
KeyWord: term | plain definition | Hindi gloss
Takeaway / Say / Wrong / More / Paper / Answer: speaker-note fields
"""
import re
from pathlib import Path

NOTE_KEYS = ["Takeaway", "Say", "Wrong", "More", "Paper", "Answer"]


def parse_table(rows):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    cells = [r for r in cells if not all(re.fullmatch(r":?-{2,}:?", c) for c in r)]
    return cells


def parse_session(path):
    text = Path(path).read_text(encoding="utf-8")
    sess = {"file": Path(path).name, "icans": [], "wrongs": [], "materials": "", "slides": []}
    cur = None
    table_rows = None
    for raw in text.splitlines():
        line = raw.rstrip()
        if table_rows is not None:
            if line.startswith("|"):
                table_rows.append(line)
                continue
            cur["table"] = parse_table(table_rows)
            table_rows = None
        if not line.strip():
            continue
        if line.startswith("# "):
            code, title = [p.strip() for p in line[2:].split("|", 1)]
            sess["code"], sess["title"] = code, title
            continue
        if line.startswith("## Slide"):
            cur = {"type": "concept", "bullets": [], "notes": {}, "minutes": 0}
            sess["slides"].append(cur)
            continue
        if cur is None:
            key, _, val = line.partition(":")
            val = val.strip()
            if key == "ICan":
                sess["icans"].append(val)
            elif key == "Wrong":
                sess["wrongs"].append(val)
            elif key == "Materials":
                sess["materials"] = val
            continue
        if line.startswith("- "):
            cur["bullets"].append(line[2:].strip())
            continue
        key, _, val = line.partition(":")
        key, val = key.strip(), val.strip()
        if key == "Type":
            cur["type"] = val
        elif key == "Title":
            cur["title"] = val
        elif key == "Minutes":
            cur["minutes"] = float(val)
        elif key == "Table":
            cur["table_id"] = val
            table_rows = []
        elif key == "Visual":
            cur["visual"] = val
        elif key == "KeyWord":
            parts = [p.strip() for p in val.split("|")]
            cur["keyword"] = (parts + ["", "", ""])[:3]
        elif key in NOTE_KEYS:
            cur["notes"][key] = val
        else:
            raise ValueError(f"{path}: unknown line: {line}")
    if table_rows is not None:
        cur["table"] = parse_table(table_rows)
    return sess


def load_all(content_dir="content"):
    return [parse_session(p) for p in sorted(Path(content_dir).glob("s*.md"))]
