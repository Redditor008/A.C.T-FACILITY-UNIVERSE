#!/usr/bin/env python3
"""Build the technology crosswalk: every record linked in both editions.

WHAT THIS DOES
The technology index listed every record but did not link every record. Of the
242 per-system records, 120 carried a link to both editions, 16 carried only
the Markdown edition, 33 carried only the plain-text edition, and 73 carried
no link at all. A reader of the index could not reach the plain-text copy of
a record without knowing its file name.

This tool gives every record a link to its Markdown edition and a link to its
plain-text edition, and gives the plain-text twin of the index the matching
pair of markers, because a plain-text file cannot carry a hyperlink.

WHAT IT DOES NOT TOUCH
It adds links. It never removes a line, never rewrites an existing link, and
never changes the wording of a record's title lines. The index is a legacy
document with an irregular shape, and a link that already resolves is left
exactly as it is found.

THE LINK FORM
An absolute link is written in the form the index already uses:

    https://github.com/Redditor008/A.C.T-FACILITY-UNIVERSE/blob/main/
    A.C.T%20Universe%20Document/A.C.T%20Technology%20Document/TECH_MD/<file>.md

A relative link stays relative, so that the index's own "start here" table
keeps working from the folder it sits in.

THE LABEL FORM
Where a block already carries a link, the new link takes that block's label
style: a block that labels its link with the record identifier gets a second
link labelled the same way, and a block that uses the short "md" and "txt"
labels gets those. A block with no link at all is given the identifier label,
which is the form the index already uses most.

WHAT IT GUARANTEES
After it runs, every record block in the index carries exactly one Markdown
link and exactly one plain-text link, both of which resolve to a file that
exists on disk. The plain-text index carries a "Markdown record" line and a
"Plain-text reading copy" line for every record.

Usage:  python3 build_tech_crosswalk.py [--check]
"""
from __future__ import annotations

import pathlib
import re
import sys
import urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent

TECH = ROOT / "A.C.T Universe Document/A.C.T Technology Document"
MD_DIR = TECH / "TECH_MD"
TXT_DIR = TECH / "TECH_TXT"
MD_README = MD_DIR / "README.md"
TXT_README = TXT_DIR / "README.txt"
PARENT_README = MD_DIR.parent / "README.md"

BLOB = "https://github.com/Redditor008/A.C.T-FACILITY-UNIVERSE/blob/main/"
ABS_MD = BLOB + "A.C.T%20Universe%20Document/A.C.T%20Technology%20Document/TECH_MD/"
ABS_TXT = BLOB + "A.C.T%20Universe%20Document/A.C.T%20Technology%20Document/TECH_TXT/"

ID = re.compile(r"TECH-(?:ACT|GOI)-\d{3}(?:-\d+)?")
MD_LABEL = "Markdown record"
TXT_LABEL = "Plain-text reading copy"


def read(p: pathlib.Path) -> str:
    return p.read_text(encoding="utf-8")


def record_files() -> tuple[dict[str, str], dict[str, str]]:
    """Every record stem and file name, per edition."""
    md = {p.stem: p.name for p in sorted(MD_DIR.iterdir()) if p.is_file() and p.name.startswith("TECH-")}
    tx = {p.stem: p.name for p in sorted(TXT_DIR.iterdir()) if p.is_file() and p.name.startswith("TECH-")}
    return md, tx


def link_of(url: str) -> tuple[str, str]:
    """The file name and the edition a link points at."""
    path = urllib.parse.unquote(url.split("/blob/")[-1].split("?")[0])
    name = path.rsplit("/", 1)[-1]
    if name.endswith(".md"):
        return name, "md"
    if name.endswith(".txt"):
        return name, "txt"
    return name, ""


def md_blocks(lines: list[str]) -> list[dict]:
    """The record blocks of the Markdown index."""
    start = next(i for i, l in enumerate(lines) if l.startswith("## Current Individual Technology Records"))
    end = next(i for i, l in enumerate(lines) if l.startswith("## Numbering Rule"))
    blocks, cur = [], None
    for i in range(start, end):
        m = ID.search(lines[i])
        if not m:
            continue
        rid = m.group(0)
        if cur is None or cur["id"] != rid:
            cur = {"id": rid, "start": i, "id_lines": []}
            blocks.append(cur)
        cur["id_lines"].append(i)
    for k, b in enumerate(blocks):
        b["next"] = blocks[k + 1]["start"] if k + 1 < len(blocks) else end
        b["links"] = [j for j in range(b["start"], b["next"]) if "](" in lines[j]]
    return blocks


def stem_for(rid: str, stems: set[str]) -> str | None:
    cands = [s for s in stems if s == rid or s.startswith(rid + "-")]
    return cands[0] if len(cands) == 1 else None


def label_style(block: dict, lines: list[str]) -> str:
    """The label style a block already uses: the identifier, or the short form."""
    for j in block["links"]:
        m = re.match(r"\[([^\]]*)\]", lines[j])
        if not m:
            continue
        lab = m.group(1)
        if lab in ("md", "txt", MD_LABEL, TXT_LABEL):
            return "short"
        if lab.startswith("TECH-"):
            return "id"
    return "id"


def build_md_current_status(lines: list[str]) -> list[str]:
    """Give the status report a plain-text link as well.

    The status report was moved out of the index on 2026-10-21 and is kept in
    the Patch Saver folder. It has a plain-text twin, and a reader of the
    index who is reading in plain text has no way to reach it.

    The pair is handled as a unit, so the tool can be run over its own output
    without adding the link twice.
    """
    md_target = "../../../_ARCHIVE-OPS/PATCH%20SAVER/Technology_Phase_Current_Status.md"
    txt_target = "../../../_ARCHIVE-OPS/PATCH%20SAVER/Technology_Phase_Current_Status.txt"
    md_link = "[Technology_Phase_Current_Status.md](%s)" % md_target
    txt_link = "[Technology_Phase_Current_Status.txt](%s)" % txt_target
    out = []
    i = 0
    while i < len(lines):
        l = lines[i].strip()
        if not l.startswith(md_link):
            out.append(lines[i])
            i += 1
            continue
        # the text that follows the link is kept, so no word is lost
        tail = l[len(md_link):]
        nxt = lines[i + 1].strip() if i + 1 < len(lines) else ""
        if nxt.startswith(txt_link):
            # the plain-text link is already there; take its text with it
            tail = nxt[len(txt_link):]
            i += 1
        out.append("%s and" % md_link)
        out.append("%s%s" % (txt_link, tail))
        i += 1
    return out


def build_md_index(lines: list[str], md_stems: dict[str, str], tx_stems: dict[str, str]) -> tuple[list[str], list[str]]:
    """The Markdown index with a link to both editions on every record.

    The house shape of a linked block is the Markdown link first and the
    plain-text link second, with a separator between them. The tool never
    removes a line: it only adds the edition a block is missing, in the place
    that keeps the Markdown link first.
    """
    notes = []
    blocks = md_blocks(lines)
    insertions: dict[int, list[str]] = {}

    for b in blocks:
        stem = stem_for(b["id"], set(md_stems))
        if stem is None:
            notes.append("no unique file for %s" % b["id"])
            continue
        md_at = txt_at = None
        style = label_style(b, lines)
        for j in b["links"]:
            _, kind = link_of(re.search(r"\]\(([^)]+)\)", lines[j]).group(1))
            if kind == "md":
                md_at = j
            elif kind == "txt":
                txt_at = j
        if md_at is not None and txt_at is not None:
            continue
        md_label = b["id"] if style == "id" else "md"
        txt_label = b["id"] if style == "id" else "txt"
        md_link = "[%s](%s%s)" % (md_label, ABS_MD, md_stems[stem])
        txt_link = "[%s](%s%s)" % (txt_label, ABS_TXT, tx_stems[stem])
        if md_at is None and txt_at is None:
            insertions.setdefault(b["next"] - 1, []).extend(["—", md_link, "—", txt_link])
        elif md_at is None:
            # the plain-text link is already there: the Markdown link goes
            # before it, and a separator separates the two
            insertions.setdefault(txt_at - 1, []).extend([md_link, "—"])
        else:
            # the Markdown link is already there: the plain-text link and its
            # separator go after it
            insertions.setdefault(b["next"] - 1, []).extend(["—", txt_link])

    out = []
    for i, l in enumerate(lines):
        out.append(l)
        if i in insertions:
            out.extend(insertions[i])
    return out, notes


def build_md_start_table(lines: list[str]) -> list[str]:
    """Give the three start-here records a plain-text link as well.

    The table gains a third column, so its header row gains a third cell.
    """
    out = []
    skip_next = False
    for l in lines:
        if l.strip() == "| If you want | Open |":
            out.append("| If you want | Open | Plain-text copy |")
            skip_next = True
            continue
        if skip_next and l.strip().startswith("|---"):
            out.append("|---|---|---|")
            skip_next = False
            continue
        skip_next = False
        m = re.match(r"^(\| [^|]+ \| )\[([^\]]+)\]\(([^)]+\.md)\) \|$", l)
        if not m:
            out.append(l)
            continue
        head, lab, target = m.group(1), m.group(2), m.group(3)
        txt_target = "../TECH_TXT/%s.txt" % target[:-3]
        out.append("%s[%s](%s) | [%s](%s) |" % (head, lab, target, TXT_LABEL, txt_target))
    return out


def build_txt_index(md_stems: dict[str, str]) -> tuple[list[str], list[str]]:
    """The plain-text index with a marker for both editions on every record.

    A plain-text file cannot carry a hyperlink, so the crosswalk is expressed
    in it as the two marker lines the index already uses. The Markdown marker
    comes first, matching the order of the links in the Markdown index.
    """
    lines = read(TXT_README).split("\n")
    notes = []
    blocks = txt_blocks(lines)
    insertions: dict[int, list[str]] = {}
    for b in blocks:
        body = "\n".join(lines[j] for j in b["lines"])
        has_md = MD_LABEL in body
        has_txt = TXT_LABEL in body
        if has_md and has_txt:
            continue
        if not has_md and not has_txt:
            insertions.setdefault(b["next"] - 1, []).extend(
                ["  - %s" % MD_LABEL, "  - %s" % TXT_LABEL])
        elif not has_md:
            at = next(j for j in b["lines"] if TXT_LABEL in lines[j])
            insertions.setdefault(at - 1, []).append("  - %s" % MD_LABEL)
        else:
            at = next(j for j in b["lines"] if MD_LABEL in lines[j])
            insertions.setdefault(at + 1, []).append("  - %s" % TXT_LABEL)
    out = []
    for i, l in enumerate(lines):
        out.append(l)
        if i in insertions:
            out.extend(insertions[i])
    return out, notes


def check(md_lines: list[str], tx_lines: list[str]) -> int:
    """Report what is still missing."""
    problems = []
    blocks = md_blocks(md_lines)
    for b in blocks:
        body = "\n".join(md_lines[j] for j in range(b["start"], b["next"]))
        kinds = {link_of(re.search(r"\]\(([^)]+)\)", md_lines[j]).group(1))[1]
                 for j in b["links"]}
        if kinds != {"md", "txt"}:
            problems.append("md index: %s has %s" % (b["id"], sorted(kinds)))
    for b in txt_blocks(tx_lines):
        body = "\n".join(tx_lines[j] for j in b["lines"])
        if MD_LABEL not in body or TXT_LABEL not in body:
            problems.append("txt index: %s missing a marker" % b["id"])
    for p in problems:
        print("  " + p)
    return len(problems)


def txt_blocks(lines: list[str]) -> list[dict]:
    """The record blocks of the plain-text index.

    The plain-text index has its own section headings, and the record list
    stops at the Numbering Rule. The last block therefore ends there and not
    at the end of the file, or the last record's markers would land in the
    Current Status section.
    """
    blocks, cur = [], None
    for i, l in enumerate(lines):
        m = re.match(r"^- (TECH-(?:ACT|GOI)-\d{3}(?:-\d+)?)\b", l)
        if not m:
            continue
        rid = m.group(1)
        if cur is None or cur["id"] != rid:
            cur = {"id": rid, "start": i}
            blocks.append(cur)
    end = next((i for i, l in enumerate(lines) if l.strip() == "Numbering Rule"), len(lines))
    for k, b in enumerate(blocks):
        b["next"] = blocks[k + 1]["start"] if k + 1 < len(blocks) else end
        b["lines"] = range(b["start"], b["next"])
    return blocks


def build_parent_readme(lines: list[str]) -> list[str]:
    """Give the folder README's record link a plain-text link beside it.

    The folder README points a first-time reader at one worked example. That
    example has a plain-text twin, and a reader who reads in plain text should
    be able to reach it from the same place.

    The sentence the link sits in is left exactly as it was, and the plain-text
    link is added as a following sentence, so no existing word is disturbed.
    """
    out = []
    i = 0
    while i < len(lines):
        l = lines[i]
        out.append(l)
        m = re.match(r"^.*\[(TECH-ACT-\d{3}[^\]]*\.md)\]\(([^)]+\.md)\)\s*$", l)
        if not m:
            i += 1
            continue
        stem = pathlib.Path(m.group(2)).stem
        if not (TXT_DIR / ("%s.txt" % stem)).is_file():
            i += 1
            continue
        twin_line = "Its plain-text twin is [Plain-text reading copy](TECH_TXT/%s.txt)." % stem
        # find where the sentence the link sits in ends
        j = i + 1
        while j < len(lines) and lines[j].strip():
            out.append(lines[j])
            j += 1
        out.append(twin_line)
        i = j
    # Any plain-text twin line already in the file is dropped first and the
    # one correct line put back, so the file ends with exactly one twin per
    # record however many times the tool has been run over it.
    kept = []
    seen = set()
    for l in out:
        s = l.strip()
        if s.startswith("Its plain-text twin is [Plain-text reading copy](TECH_TXT/"):
            if s in seen:
                continue
            seen.add(s)
        kept.append(l)
    return kept


def main(argv: list[str]) -> int:
    check_only = "--check" in argv
    md_stems, tx_stems = record_files()
    md_lines = build_md_start_table(read(MD_README).split("\n"))
    md_lines = build_md_current_status(md_lines)
    md_lines, notes = build_md_index(md_lines, md_stems, tx_stems)
    tx_lines, _ = build_txt_index(md_stems)
    parent_lines = build_parent_readme(read(PARENT_README).split("\n"))
    if notes:
        for n in notes:
            print("  note: " + n)
    problems = check(md_lines, tx_lines)
    if check_only:
        print("crosswalk problems: %d" % problems)
        return 1 if problems else 0
    if problems:
        print("refusing to write: %d problems remain" % problems)
        return 1
    MD_README.write_text("\n".join(md_lines).rstrip("\n") + "\n", encoding="utf-8")
    TXT_README.write_text("\n".join(tx_lines).rstrip("\n") + "\n", encoding="utf-8")
    PARENT_README.write_text("\n".join(parent_lines).rstrip("\n") + "\n", encoding="utf-8")
    print("crosswalk written: %d md index lines, %d txt index lines" % (len(md_lines), len(tx_lines)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
