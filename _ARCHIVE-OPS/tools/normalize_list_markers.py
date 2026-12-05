#!/usr/bin/env python3
"""Give every list in the archive one marker, so the Markdown renders as a list.

THE DEFECT
A list that opens with a hyphen bullet and continues with em dashes renders as
one list item followed by a paragraph. Markdown does not treat an em dash as a
bullet, so the reader sees a single bulleted line and then a wall of text where
the rest of the list should be. The fresh proofreading review found it in the two
Brazil site dossiers and measured it across the corpus: 223 mixed blocks over
531 marker lines in 116 files. Nothing gated it.

THE RULE
One list, one marker. Where a list block mixes markers, the block's minority
markers are rewritten to the hyphen bullet, which is the archive's dominant
list marker and the only one Markdown recognises.

A list that uses ONE marker throughout is not touched. A file that writes its
whole list with em dashes - the technology index, the OPEN QUESTIONS chapters of
the technology records, the definition lists in the designation reference - is
that file's established form, and rewriting it would be rewriting the archive's
voice rather than repairing a defect. The mixed blocks are the defect, because
inside one list the reader cannot tell which lines are items.

The plain-text twins are swept with their Markdown editions. A hyphen bullet in
plain text is not Markdown syntax imposed on a twin; it is the twin's own
dominant list form, and leaving the two editions with different markers in the
same list would be the same defect in a new place.

Usage:
    python3 _ARCHIVE-OPS/tools/normalize_list_markers.py --check
    python3 _ARCHIVE-OPS/tools/normalize_list_markers.py --fix
"""
from __future__ import annotations

import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))

import corpus_numbers as cn  # noqa: E402  (the gate owns the definition)

SKIP_PARTS = (".git", ".arena", "_ARCHIVE-OPS")


def corpus_files() -> list[pathlib.Path]:
    out = []
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file() or p.suffix not in (".md", ".txt"):
            continue
        if any(part in SKIP_PARTS for part in p.parts):
            continue
        out.append(p)
    return out


def fix_text(text: str) -> tuple[str, int]:
    """Rewrite the minority markers of every mixed block to the hyphen bullet."""
    lines = text.split("\n")
    changed = 0
    for block in cn.mixed_list_blocks(text):
        for index, marker, body in block:
            if marker == "- ":
                continue
            lines[index] = "- " + body
            changed += 1
    return "\n".join(lines), changed


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else "--check"
    if mode not in ("--check", "--fix"):
        print(__doc__)
        return 2
    files = corpus_files()
    total_blocks = 0
    total_lines = 0
    touched: list[tuple[pathlib.Path, int, int]] = []
    for p in files:
        text = cn.read(p)
        blocks = cn.mixed_list_blocks(text)
        if not blocks:
            continue
        total_blocks += len(blocks)
        lines = sum(sum(1 for _, m, _ in b if m != "- ") for b in blocks)
        total_lines += lines
        touched.append((p, len(blocks), lines))
        if mode == "--fix":
            new_text, changed = fix_text(text)
            if changed:
                p.write_text(new_text, encoding="utf-8")
    print("files scanned      : %d" % len(files))
    print("mixed blocks       : %d" % total_blocks)
    print("marker lines to fix: %d" % total_lines)
    print("files affected     : %d" % len(touched))
    for p, blocks, lines in touched:
        print("   %-92s %2d block(s) %3d line(s)"
              % (str(p.relative_to(ROOT))[:92], blocks, lines))
    if mode == "--fix":
        left = sum(len(cn.mixed_list_blocks(cn.read(p))) for p in files)
        print("\nmixed blocks after the sweep: %d" % left)
        if left:
            print("SWEEP INCOMPLETE")
            return 1
        print("sweep complete")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
