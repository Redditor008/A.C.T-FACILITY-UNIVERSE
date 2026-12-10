#!/usr/bin/env python3
"""Lay the History BOOK out as a book: one title, one contents, one body.

WHAT THIS TOOL DOES

  * joins the Book V title, which was split across two lines in the contents
    and in the body, so that it is one heading in both places;
  * gives the letter-suffixed sections the numbers the contents has always
    claimed for them, so that a reader who follows "27A" into the body finds
    "27A" waiting there;
  * rebuilds the Table of Contents as a linked, nested list of books,
    chapters, and numbered sections, with every link resolving to a heading
    that is actually in the file.

WHAT THIS TOOL DOES NOT DO

It does not change the wording of a heading's text, apart from the number
that is put in front of it. It does not change the body of the book. It does
not touch a heading the contents does not name.

Usage:  python3 build_book_contents.py <book.md>
"""
from __future__ import annotations

import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from restore_live_doctrines import slugify  # noqa: E402

BOOK = "A.C.T Universe Document/A History of Anomaly Containment Transformation BOOK.md"

# The section in the body that each letter-suffixed number in the contents
# names. The contents of the compiled volume named these numbers, and the
# body never carried them, so a reader who followed "27A" found nothing. The
# body headings are given the number, and where one contents entry named a
# group of headings, each heading in the group takes the next number of the
# same series.
NUMBERED = [
    ("16A", "Operational Culture", "16A"),
    ("16B", "Division Function in Daily Practice", "16B"),
    ("22A", "The Standard Format — Full Field Structure", "22A"),
    ("22B", "The RCT Format — Full Block Structure", "22B"),
    ("22C", "File Saving Convention", "22C"),
    ("22D", "Designation Format Reference", "22D"),
    ("22E", "Field Type Code Reference", "22E"),
    ("26A", "Transformation Authorization", "26A"),
    ("26B", "Transformation Prohibition Conditions", "26B"),
    ("26C", "Required Proof Before Transformation", "26C"),
    ("26D", "Unstable Asset Conditions", "26D"),
    ("26E", "Stabilized vs Repurposed — Key Distinction", "26E"),
    ("26F", "Inviolable — The Hard Limit", "26F"),
    ("27A", "Containment Structure Categories", "27A"),
    ("46A", "The 004-Series Amnestic Compound Reference", "46A"),
]

# The front matter a book's contents names before it names the chapters.
FRONT = ["Title Statement", "Compiler’s Preface", "Reader’s Orientation"]


def main(argv: list[str]) -> int:
    path = pathlib.Path(argv[1] if len(argv) > 1 else BOOK)
    text = path.read_text(encoding="utf-8")
    lines = text.split("\n")

    # 1. The Book V title, which was broken across two lines in the contents
    #    and in the body. A heading that is split is not a heading: the
    #    second half falls out of the heading and reads as text.
    fixed = []
    for i, l in enumerate(lines):
        if l.startswith("### Book V —") or l.startswith("## Book V —"):
            if i + 1 < len(lines) and lines[i + 1].strip() == "Anomalous":
                fixed.append(l + " Anomalous")
                continue
        fixed.append(l)
    lines = fixed

    # 2. The letter-suffixed sections take their number.
    for _, title, label in NUMBERED:
        for i, l in enumerate(lines):
            if l == "#### " + title:
                lines[i] = "#### %s. %s" % (label, title)
                break
        else:
            raise SystemExit("heading not found: %r" % title)

    # 3. The contents is rebuilt from the headings that are now in the body.
    body_start = next(i for i, l in enumerate(lines) if l.startswith("## Book I —"))
    body = lines[body_start:]

    heads = []
    for l in body:
        m = re.match(r"^(#{2,4})\s+(.*)$", l)
        if m:
            heads.append((len(m.group(1)), m.group(2).strip()))

    def anchor(title):
        return slugify(title)

    # The number each section carries, by the title it now has in the body.
    numbered_titles = {}
    for _, title, label in NUMBERED:
        numbered_titles["%s. %s" % (label, title)] = label

    toc = ["## Table of Contents", ""]
    for t in FRONT:
        toc.append("- [%s](#%s)" % (t, anchor(t)))
    toc.append("")
    book_titles = []
    cur_book = None
    cur_chapter = None
    for level, title in heads:
        if level == 2:
            cur_book = title
            book_titles.append(title)
            toc.append("- [%s](#%s)" % (title, anchor(title)))
        elif level == 3:
            # A chapter is a heading that names itself a chapter. The book
            # also sets three doctrine statements as headings of their own;
            # they are display lines, not chapters, and a contents does not
            # list them.
            if not title.startswith("Chapter "):
                continue
            cur_chapter = title
            toc.append("  - [%s](#%s)" % (title, anchor(title)))
        elif level == 4:
            if title in numbered_titles:
                toc.append("    - [%s](#%s)" % (title, anchor(title)))
    toc.append("")

    # The contents block is put back where it was.
    toc_start = next(i for i, l in enumerate(lines) if l.strip() == "## Table of Contents")
    toc_end = next(i for i in range(toc_start + 1, len(lines)) if lines[i].strip() == "---")
    lines = lines[:toc_start] + toc + lines[toc_end:]
    path.write_text("\n".join(lines), encoding="utf-8")

    # 4. Every link in the new contents must resolve to a heading in the file.
    text = path.read_text(encoding="utf-8")
    present = set()
    for l in text.split("\n"):
        m = re.match(r"^#{1,6}\s+(.*)$", l)
        if m:
            present.add(slugify(m.group(1).strip()))
    missing = []
    for l in text.split("\n"):
        for m in re.finditer(r"\]\(#([^)]+)\)", l):
            if m.group(1) not in present:
                missing.append(m.group(1))
    n_chapters = sum(1 for lvl, t in heads if lvl == 3 and t.startswith("Chapter "))
    n_numbered = sum(1 for lvl, t in heads if lvl == 4 and t in numbered_titles)
    print("%s: %d book(s), %d chapter(s), %d numbered section(s)"
          % (path.name, len(book_titles), n_chapters, n_numbered))
    print("unresolved links: %d" % len(missing))
    for m in missing[:10]:
        print("   %s" % m)
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
