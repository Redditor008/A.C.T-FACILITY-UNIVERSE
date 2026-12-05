#!/usr/bin/env python3
"""Give the Master Index 50 a link to both editions of every record.

WHAT THIS DOES
The master technology index named fifty systems and linked each one to its
Markdown record. It carried no link to the plain-text reading copy of any of
them, so a reader working in plain text had no way to reach the twin from
the index.

This tool adds a plain-text link next to every Markdown link, and adds the
matching plain-text line to the index's plain-text twin.

THE LINK FORM
The new link is written in the form the master index already uses, including
its branch, so that every link in the document points the same way:

    https://github.com/Redditor008/A.C.T-FACILITY-UNIVERSE/blob/<branch>/
    A.C.T%20Universe%20Document/A.C.T%20Technology%20Document/TECH_TXT/<file>.txt

THE LABEL FORM
The new link names the record and the edition, the way the technology index
names its own links: "TECH-ACT-001 — Plain-text reading copy". The plain-text
twin renders the label as plain text and drops the address, exactly as the
archive's converter does, so the two editions read as one crosswalk. The
label is kept short because the master index draws its boxes at seventy
characters and a longer line would not sit inside them.

WHAT IT GUARANTEES
After it runs, all fifty entries carry a link to both editions, every link
resolves to a file that exists on disk, and the plain-text twin carries the
fifty plain-text lines that go with them. No wording is changed and no line
is removed.

Usage:  python3 build_master_index_crosswalk.py [--check]
"""
from __future__ import annotations

import pathlib
import re
import sys
import urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent

DOCS = ROOT / "A.C.T Universe Document"
MD_INDEX = DOCS / "A.C.T .md Document" / "ACT_Technological_Master_Index_50.md"
TXT_INDEX = DOCS / "A.C.T .txt Document" / "ACT_Technological_Master_Index_50.txt"
TECH = DOCS / "A.C.T Technology Document"

TXT_LABEL = " — Plain-text reading copy"
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")


def read(p: pathlib.Path) -> str:
    return p.read_text(encoding="utf-8")


def record_files() -> dict[str, str]:
    """Every technology record stem and its plain-text file name."""
    return {p.stem: p.name for p in sorted((TECH / "TECH_TXT").iterdir())
            if p.is_file() and p.name.startswith("TECH-")}


def stem_of(label: str) -> str | None:
    m = re.match(r"(TECH-(?:ACT|GOI)-\d{3}(?:-\d+)?)", label)
    return m.group(1) if m else None


def build_md(txt_files: dict[str, str]) -> tuple[list[str], list[str]]:
    """The master index with a plain-text link beside every Markdown link."""
    lines = read(MD_INDEX).split("\n")
    notes = []
    out = []
    # A record that already carries a plain-text link is left alone, so the
    # tool can be run over its own output without doubling the links.
    already = set()
    for l in lines:
        for label, url in LINK_RE.findall(l):
            if "/TECH_TXT/" in url:
                stem = stem_of(label)
                if stem:
                    already.add(stem)
    for l in lines:
        out.append(l)
        m = LINK_RE.search(l)
        if not m or not m.group(2).startswith("http"):
            continue
        url = m.group(2)
        if "/TECH_MD/" not in url or not url.endswith(".md"):
            continue
        label = m.group(1)
        stem = stem_of(label)
        if stem is None:
            notes.append("no record id in label: %s" % label)
            continue
        if stem in already:
            continue
        target = None
        for s, name in txt_files.items():
            if s == stem or s.startswith(stem + "-"):
                target = name
                break
        if target is None:
            notes.append("no plain-text twin for %s" % stem)
            continue
        base = url.rsplit("/", 1)[0].replace("/TECH_MD", "/TECH_TXT")
        out.append("[%s%s](%s/%s)" % (stem, TXT_LABEL, base, target))
    return out, notes


def build_txt(txt_files: dict[str, str]) -> tuple[list[str], list[str]]:
    """The plain-text master index with the plain-text line for every record."""
    md_lines = read(MD_INDEX).split("\n")
    labels = []
    for l in md_lines:
        m = LINK_RE.search(l)
        if not m or "/TECH_MD/" not in m.group(2):
            continue
        labels.append(m.group(1))
    lines = read(TXT_INDEX).split("\n")
    notes = []
    out = []
    for i, l in enumerate(lines):
        out.append(l)
        for label in labels:
            if l != label:
                continue
            stem = stem_of(label)
            twin = stem + TXT_LABEL
            # do not add the twin twice if it is already there
            if i + 1 < len(lines) and lines[i + 1].strip() == twin:
                break
            out.append(twin)
            break
    return out, notes


def check(md_lines: list[str], tx_lines: list[str]) -> int:
    problems = []
    txt_files = record_files()
    md_links = 0
    txt_links = 0
    for l in md_lines:
        for label, url in LINK_RE.findall(l):
            if not url.startswith("http"):
                continue
            fn = urllib.parse.unquote(url.split("/blob/")[-1].split("?")[0]).rsplit("/", 1)[-1]
            if "/TECH_MD/" in url:
                md_links += 1
                if fn not in {p.name for p in (TECH / "TECH_MD").iterdir() if p.is_file()}:
                    problems.append("md link does not resolve: %s" % fn)
            elif "/TECH_TXT/" in url:
                txt_links += 1
                if fn not in set(txt_files.values()):
                    problems.append("txt link does not resolve: %s" % fn)
    if md_links != 50:
        problems.append("expected 50 Markdown links, found %d" % md_links)
    if txt_links != 50:
        problems.append("expected 50 plain-text links, found %d" % txt_links)
    want = [l for l in tx_lines if l.endswith(TXT_LABEL)]
    if len(want) != 50:
        problems.append("expected 50 plain-text lines in the twin, found %d" % len(want))
    for p in problems:
        print("  " + p)
    return len(problems)


def main(argv: list[str]) -> int:
    check_only = "--check" in argv
    txt_files = record_files()
    md_lines, md_notes = build_md(txt_files)
    tx_lines, tx_notes = build_txt(txt_files)
    for n in md_notes + tx_notes:
        print("  note: " + n)
    problems = check(md_lines, tx_lines)
    if check_only:
        print("master index crosswalk problems: %d" % problems)
        return 1 if problems else 0
    if problems:
        print("refusing to write: %d problems remain" % problems)
        return 1
    MD_INDEX.write_text("\n".join(md_lines).rstrip("\n") + "\n", encoding="utf-8")
    TXT_INDEX.write_text("\n".join(tx_lines).rstrip("\n") + "\n", encoding="utf-8")
    print("master index crosswalk written: %d md lines, %d txt lines" % (len(md_lines), len(tx_lines)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
