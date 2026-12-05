#!/usr/bin/env python3
"""Stamp the GOI Threat Level scale (0-5) into all thirty GOI dossiers.

OWNER DECISION
--------------
Every GOI dossier states a THREAT LEVEL. A dossier that states a threat level
must also NAME the scale it uses, because the anomaly file scale runs from 0
to 10 and the two are read by different offices. This tool therefore adds one
registry row to each dossier:

    | THREAT SCALE IN USE | GOI Threat Level 0-5 |

It NEVER overwrites an existing THREAT LEVEL value. The canonical sample,
GOI-GV-P-001, already carries THREAT LEVEL 2, and every other dossier keeps
the value it was filed with. The scale row is ADDED beside the value, not
written over it.

The same row is added to the plain-text twin, inside the ASCII box, so the
two editions stay in step.

THE STRUCTURAL REPAIR
----------------------
One dossier, GOI-ML-X-050-Liberty-Freedoms-LF, is missing the header row of
its registry table. Its table opens straight into the data:

    | GOI DESIGNATION | GOI-ML-X-050 |
    |---|---|

so the first data row is read as the header and the GOI DESIGNATION field
disappears from the body of the file. The twin carries the same defect: its
box closes the header block with an ``=`` rule directly after the GOI
DESIGNATION row. This tool restores the standard opening that every other
dossier uses:

    | REGISTRY FIELD | CURRENT VALUE |
    |---|---|
    | GOI DESIGNATION | GOI-ML-X-050 |

Nothing else about that dossier is touched. Its field values are read from
the file and written back unchanged.

WHY THE TWIN IS PATCHED AND NOT RE-RENDERED
--------------------------------------------
The thirty twins were not all produced by one renderer. Seven of them wrap
their cell values at a narrower width than the rest, so re-rendering the box
from the Markdown would rewrite lines that are already correct. The twin is
therefore patched in place: one row and one rule are inserted, and every
other byte of the file is left alone.

Usage:  python3 stamp_goi_threat_scale.py [--check] [--verbose]
"""
from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
GOI_MD = ROOT / "A.C.T Universe Document/A.C.T GOI Document/GOI_MD"
GOI_TXT = ROOT / "A.C.T Universe Document/A.C.T GOI Document/GOI_TXT"
TEMPLATE = GOI_MD / "00_GOI_Record_Template.md"

FIELD = "THREAT SCALE IN USE"
VALUE = "GOI Threat Level 0-5"

MD_ROW = "| %s | %s |" % (FIELD, VALUE)
SCALE_ROW_RE = re.compile(r"^\|\s*%s\s*\|" % re.escape(FIELD))
THREAT_ROW_RE = re.compile(r"^\|\s*THREAT LEVEL\s*\|", re.I)
BOX_RULE_RE = re.compile(r"^\+[-=+]+\+$")

# The registry box of a GOI twin is 118 characters wide: a 28-character
# first column and an 87-character second column, separated by the pipes.
W1, W2 = 28, 87


def dossiers() -> list[pathlib.Path]:
    return [
        p for p in sorted(GOI_MD.glob("*.md"))
        if p.is_file() and not p.name.startswith("00_") and p.name != "README.md"
    ]


def md_registry_rows(lines: list[str]) -> tuple[int, int]:
    """The line range of the registry table in a dossier: (start, end)."""
    start = None
    for i, line in enumerate(lines):
        if line.startswith("|"):
            start = i
            break
    if start is None:
        raise ValueError("no table found")
    end = start
    while end < len(lines) and lines[end].startswith("|"):
        end += 1
    return start, end


def repair_md_header(lines: list[str]) -> tuple[list[str], bool]:
    """Restore a missing registry-table header row. Returns (lines, changed)."""
    for i, line in enumerate(lines):
        if not line.startswith("|"):
            continue
        if re.match(r"^\|\s*REGISTRY FIELD\s*\|", line, re.I):
            return lines, False
        # A separator directly under the first row means the first row is being
        # read as the header. Rebuild the standard opening.
        if i + 1 < len(lines) and re.match(r"^\|(:?-{2,}:?\|)+$", lines[i + 1].strip()):
            header = "| REGISTRY FIELD | CURRENT VALUE |"
            return [header, lines[i + 1], line] + lines[i + 2:], True
        return lines, False
    return lines, False


def stamp_md(text: str) -> tuple[str, list[str]]:
    """Add the scale row to a dossier. Returns (text, actions)."""
    actions: list[str] = []
    lines = text.split("\n")
    lines, repaired = repair_md_header(lines)
    if repaired:
        actions.append("repaired missing registry header row")
    idx = None
    for i, line in enumerate(lines):
        if THREAT_ROW_RE.match(line):
            idx = i
            break
    if idx is None:
        return "\n".join(lines), actions + ["NO THREAT LEVEL ROW FOUND"]
    start, end = md_registry_rows(lines)
    for j in range(start, end):
        if SCALE_ROW_RE.match(lines[j]):
            return "\n".join(lines), actions + ["scale row already present"]
    lines.insert(idx + 1, MD_ROW)
    actions.append("added %s" % FIELD)
    return "\n".join(lines), actions


def box_row(field: str, value: str) -> str:
    """One row of a registry box, in the twin's exact column widths."""
    return "|" + (" " + field).ljust(W1) + "|" + (" " + value).ljust(W2) + "|"


def twin_box_region(lines: list[str]) -> tuple[int, int]:
    """The line range of the registry box in a twin: (start, end)."""
    start = None
    for i, line in enumerate(lines):
        if line.startswith("| REGISTRY FIELD") or line.startswith("| GOI DESIGNATION"):
            start = i
            break
    if start is None:
        raise ValueError("no registry box found")
    while start > 0 and not lines[start - 1].startswith("+"):
        start -= 1
    if start > 0:
        start -= 1
    end = start
    while end + 1 < len(lines) and (
        lines[end + 1].startswith("|") or lines[end + 1].startswith("+")
    ):
        end += 1
    return start, end


def stamp_txt(text: str) -> tuple[str, list[str]]:
    """Add the scale row to a plain-text twin, inside the ASCII box."""
    actions: list[str] = []
    lines = text.split("\n")
    start, end = twin_box_region(lines)
    # Repair the box header: the twin's first box row is the header, and the
    # GOI DESIGNATION row must be restored as the first body row.
    first_row = start + 1
    if lines[first_row].startswith("| GOI DESIGNATION"):
        header = box_row("REGISTRY FIELD", "CURRENT VALUE")
        # The rule that closes the header block follows the first data row.
        if first_row + 1 < len(lines) and BOX_RULE_RE.match(lines[first_row + 1]):
            rule = lines[first_row + 1]
            body_rule = lines[first_row - 1] if lines[first_row - 1].startswith("+") else rule
            lines = (lines[:first_row] + [header, rule, lines[first_row], body_rule]
                     + lines[first_row + 2:])
            actions.append("repaired missing box header row")
            start, end = twin_box_region(lines)
    # Find the THREAT LEVEL box row.
    idx = None
    for i in range(start, end + 1):
        if re.match(r"^\|\s*THREAT LEVEL\s*\|", lines[i]):
            idx = i
            break
    if idx is None:
        return "\n".join(lines), actions + ["NO THREAT LEVEL ROW FOUND"]
    for j in range(start, end + 1):
        if SCALE_ROW_RE.match(lines[j]):
            return "\n".join(lines), actions + ["scale row already present"]
    # The rule that follows the THREAT LEVEL row closes its band. The new row
    # is inserted after that rule and is closed by a copy of it.
    if idx + 1 >= len(lines) or not BOX_RULE_RE.match(lines[idx + 1]):
        return "\n".join(lines), actions + ["THREAT LEVEL ROW NOT FOLLOWED BY A BOX RULE"]
    rule = lines[idx + 1]
    row = box_row(FIELD, VALUE)
    lines[idx + 2:idx + 2] = [row, rule]
    actions.append("added %s" % FIELD)
    return "\n".join(lines), actions


def stamp_template(text: str) -> tuple[str, list[str]]:
    """Keep the controlled record form in step with the dossiers."""
    actions: list[str] = []
    lines = text.split("\n")
    for i, line in enumerate(lines):
        if THREAT_ROW_RE.match(line):
            for j in range(max(0, i - 30), min(len(lines), i + 30)):
                if SCALE_ROW_RE.match(lines[j]):
                    return text, actions + ["template already carries the scale row"]
            lines.insert(i + 1, MD_ROW)
            actions.append("added %s" % FIELD)
            return "\n".join(lines), actions
    return text, actions + ["template has no THREAT LEVEL row"]


def main(argv) -> int:
    check = "--check" in argv
    verbose = "--verbose" in argv
    problems: list[str] = []
    n_md = n_txt = 0
    for p in dossiers():
        txt_path = GOI_TXT / (p.stem + ".txt")
        if not txt_path.exists():
            problems.append("%s: no TXT twin" % p.name)
            continue
        md_text = p.read_text(encoding="utf-8")
        txt_text = txt_path.read_text(encoding="utf-8")
        new_md, md_actions = stamp_md(md_text)
        new_txt, txt_actions = stamp_txt(txt_text)
        for act in md_actions + txt_actions:
            if act.startswith("NO ") or act.startswith("THREAT"):
                problems.append("%s: %s" % (p.name, act))
        # The twin must keep its house width.
        for l in new_txt.split("\n"):
            if len(l) > 118:
                problems.append("%s: twin line over 118 characters" % p.name)
                break
        if not check:
            if new_md != md_text:
                p.write_text(new_md, encoding="utf-8")
                n_md += 1
            if new_txt != txt_text:
                txt_path.write_text(new_txt, encoding="utf-8")
                n_txt += 1
        if verbose:
            print("%-52s %s" % (p.name[:52], ", ".join(md_actions + txt_actions)))
    if not check:
        t_text = TEMPLATE.read_text(encoding="utf-8")
        new_t, t_actions = stamp_template(t_text)
        if new_t != t_text:
            TEMPLATE.write_text(new_t, encoding="utf-8")
        if verbose:
            print("template: %s" % ", ".join(t_actions))
    print("dossiers: %d | markdown updated: %d | txt updated: %d | problems: %d"
          % (len(dossiers()), n_md, n_txt, len(problems)))
    for pr in problems:
        print("  FAIL: %s" % pr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
