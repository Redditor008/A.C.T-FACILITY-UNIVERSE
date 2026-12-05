#!/usr/bin/env python3
"""Render the GOI registry box in the exact shape the GOI plain-text twins use.

The GOI plain-text twins are NOT rendered by ``engine.box``. Their registry
box has one rule after EVERY physical line, including between the two lines
of a cell whose value wrapped:

    | KNOWN LEADERSHIP           | No singular leadership identity released; liaison authority is function-bound and     |
    +----------------------------+---------------------------------------------------------------------------------------+
    |                            | segmented                                                                             |
    +----------------------------+---------------------------------------------------------------------------------------+

``engine.box`` puts a single rule after the whole block, so the two do not
agree. This module reproduces the twin shape, and the check at the bottom
proves it against the twenty-nine dossiers that carry the standard header.

The first row of the box is the header block, closed by a rule of ``=``. Every
later rule is a rule of ``-``.

Usage:  python3 goi_twin_box.py [--check]
"""
from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
GOI_MD = ROOT / "A.C.T Universe Document/A.C.T GOI Document/GOI_MD"
GOI_TXT = ROOT / "A.C.T Universe Document/A.C.T GOI Document/GOI_TXT"

W1, W2 = 28, 87          # both columns of the registry box


def cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def md_tables(text: str) -> list[list[list[str]]]:
    """Every pipe table in a document, as a list of rows of cells."""
    out: list[list[list[str]]] = []
    cur: list[list[str]] = []
    for line in text.split("\n"):
        if line.startswith("|"):
            cur.append(cells(line))
        else:
            if cur:
                out.append(cur)
                cur = []
    if cur:
        out.append(cur)
    clean = []
    for t in out:
        rows = [r for r in t if not all(re.fullmatch(r":?-{2,}:?", c) for c in r)]
        if rows:
            clean.append(rows)
    return clean


def wrap(value: str, width: int) -> list[str]:
    """Greedy wrap, never breaking a single word that is too long."""
    out, cur = [], ""
    for word in str(value).split():
        if cur and len(cur) + 1 + len(word) > width:
            out.append(cur)
            cur = word
        else:
            cur = (cur + " " + word) if cur else word
    if cur:
        out.append(cur)
    return out or [""]


def rule(ch: str = "-") -> str:
    return "+" + ("-" * W1 if ch == "-" else "=" * W1) + "+" + \
           ("-" * W2 if ch == "-" else "=" * W2) + "+"


def row(c1: str, c2: str) -> list[str]:
    """One logical row, wrapped, with a rule after each physical line."""
    left = wrap(c1, W1 - 2)
    right = wrap(c2, W2 - 2)
    height = max(len(left), len(right))
    out = []
    for i in range(height):
        a = left[i] if i < len(left) else ""
        b = right[i] if i < len(right) else ""
        out.append("|" + (" " + a).ljust(W1) + "|" + (" " + b).ljust(W2) + "|")
    return out


def render_box(rows: list[list[str]]) -> list[str]:
    """Render a table in the GOI twin shape.

    The twin puts a rule after EVERY physical line, so a cell whose value
    wrapped is separated into its own ruled band.
    """
    out = [rule("-")]
    header, body = rows[0], rows[1:]
    for line in row(header[0], header[1] if len(header) > 1 else ""):
        out.append(line)
    out.append(rule("="))
    for r in body:
        for line in row(r[0], r[1] if len(r) > 1 else ""):
            out.append(line)
            out.append(rule("-"))
    return out


def twin_box_region(twin_lines: list[str]) -> tuple[int, int]:
    """The line range of the registry box in a twin, as (start, end)."""
    start = None
    for i, line in enumerate(twin_lines):
        if line.startswith("| REGISTRY FIELD") or (
            line.startswith("| GOI DESIGNATION") and "|" in line
        ):
            start = i
            break
    if start is None:
        raise ValueError("no registry box found in twin")
    # Walk up to the opening rule.
    while start > 0 and not twin_lines[start - 1].startswith("+"):
        start -= 1
    if start > 0:
        start -= 1
    end = start
    while end + 1 < len(twin_lines) and (
        twin_lines[end + 1].startswith("|") or twin_lines[end + 1].startswith("+")
    ):
        end += 1
    return start, end


def main(argv) -> int:
    check = "--check" in argv
    problems = []
    n_checked = 0
    for p in sorted(GOI_MD.glob("*.md")):
        if p.name.startswith("00_") or p.name == "README.md":
            continue
        twin = GOI_TXT / (p.stem + ".txt")
        if not twin.exists():
            problems.append("%s: no TXT twin" % p.name)
            continue
        tables = md_tables(p.read_text(encoding="utf-8"))
        if not tables:
            problems.append("%s: no table" % p.name)
            continue
        rendered = render_box(tables[0])
        tl = twin.read_text(encoding="utf-8").split("\n")
        s, e = twin_box_region(tl)
        region = tl[s:e + 1]
        n_checked += 1
        if region == rendered:
            continue
        # The defective dossier differs by the missing header only.
        if region[1:] == rendered:
            problems.append(
                "%s: registry box is missing its header row "
                "(dossier and twin both open on the GOI DESIGNATION data row)" % p.name
            )
            continue
        problems.append("%s: registry box shape differs from the twin convention" % p.name)
        for a, b in zip(region, rendered):
            if a != b:
                print("  TWIN: %r" % a[:118])
                print("  REND: %r" % b[:118])
                break
    print("GOI twin box check: %d dossier(s) compared, %d problem(s)"
          % (n_checked, len(problems)))
    for pr in problems:
        print("  FAIL: %s" % pr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
