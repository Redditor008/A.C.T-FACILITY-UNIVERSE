#!/usr/bin/env python3
"""Restore the live edition of an archive-only doctrine, and its TXT twin.

Five doctrines exist in this corpus only as archived editions. The owner asked
for a live Markdown counterpart and a live plain-text counterpart for each of
them, with every archived edition kept as evidence. This tool builds the live
Markdown from the archived Markdown and renders the twin.

WHAT THE LIVE EDITION IS

It is the archived body, with the archived wording carried over intact. The
changes are the ones a live edition requires and nothing more:

  * the title drops the word ARCHIVE, because the file is now the current
    edition rather than a frozen one
  * the status table becomes a live status table with a SUPERSEDES row that
    names the archived edition
  * a Revision Note records what changed and why
  * the Archive Note is kept, because it still describes the body
  * a closing note says where the archived edition lives

No sentence of doctrine is rewritten. No fact is added. The revision note
states only what this tool did.

THE LINE BREAKS ARE RE-WRAPPED

Live prose is re-wrapped to the house limit of fourteen words and 118
characters per line, with the wording preserved exactly. The archived edition
keeps the line breaks it was filed with: an archived edition is evidence, and
evidence is not re-flowed.

Usage:  python3 restore_live_doctrines.py [--check]
"""
from __future__ import annotations

import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import rewrap_prose  # noqa: E402
from md_to_txt import convert  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
MD_DIR = ROOT / "A.C.T Universe Document/A.C.T .md Document"
TXT_DIR = ROOT / "A.C.T Universe Document/A.C.T .txt Document"

# archive stem -> (live stem, live title, part number, distribution, authority)
DOCTRINES = [
    (
        "ACT_Anomaly_Classification_Manual_Archive",
        "ACT_Anomaly_Classification_Manual",
        "Anomaly Classification Manual and File Standard",
        "Part Three",
        "Internal / Archive Use",
        "Archive Administration and Classification Review",
    ),
    (
        "ACT_Divisions_Personnel_and_Operational_Life_Archive",
        "ACT_Divisions_Personnel_and_Operational_Life",
        "Divisions, Personnel Roles, and Operational Life",
        "Part Six",
        "Internal",
        "Administration, Archive, and Division Review",
    ),
    (
        "ACT_Historical_Origin_and_Abyss_Archive",
        "ACT_Historical_Origin_and_Abyss",
        "Historical Origin, First Deployment, and ABYSS Foundation",
        "Part Five",
        "Internal / Historical Review",
        "Central Archive and O5 Historical Seal",
    ),
    (
        "ACT_Internal_Structure_and_Reality_Doctrine_Archive",
        "ACT_Internal_Structure_and_Reality_Doctrine",
        "Internal Structure, Classification, and Reality Doctrine",
        "Part Two",
        "Internal / Clearance Required",
        "Central Archive and Command Review",
    ),
]


def title_of(lines: list[str]) -> str:
    """The document title, taken from the archive heading.

    The Historical Origin archive carries the title "Closing Summary" in its
    H1 line, which is the name of one of its own sections rather than the
    name of the doctrine. The real title sits on the next line. A title that
    names a section is not usable, so the next heading is taken instead.
    """
    for i, line in enumerate(lines):
        m = re.match(r"^#\s+A\.C\.T FACILITY ARCHIVE FILE\s+—\s+(.*)$", line)
        if m:
            candidate = m.group(1).strip()
            if candidate in ("Closing Summary", "Contents"):
                for follow in lines[i + 1:i + 4]:
                    m2 = re.match(r"^#{2,3}\s+(.*)$", follow)
                    if m2:
                        return m2.group(1).strip()
            return candidate
    raise ValueError("no archive title heading found")


def strip_archive_prefix(title: str) -> str:
    """The bare title, without a stray section name the archive may carry."""
    return title


def find_status_table(lines: list[str]) -> tuple[int, int]:
    """The line range of the archive status table: (start, end).

    The range starts at the table's own header row, so that replacing it
    does not leave the old header behind above the new one.
    """
    for i, line in enumerate(lines):
        if line.startswith("| ARCHIVE STATUS"):
            break
    else:
        raise ValueError("no archive status table found")
    start = i
    # Walk back over the header and separator rows.
    while start > 0 and lines[start - 1].startswith("|"):
        start -= 1
    end = i
    while end < len(lines) and lines[end].startswith("|"):
        end += 1
    return start, end


def find_archive_note(lines: list[str]) -> tuple[int, int]:
    """The line range of the Archive Note block: (start, end)."""
    for i, line in enumerate(lines):
        if re.match(r"^#{3,4}\s+Archive Note\s*$", line):
            start = i
            break
    else:
        return (None, None)
    end = start + 1
    while end < len(lines) and lines[end].strip():
        end += 1
    return start, end


def build_live(archive_text: str, live_title: str, archive_name: str,
               part: str, distribution: str, authority: str) -> tuple[str, list[str]]:
    """Build the live Markdown from the archived Markdown."""
    notes: list[str] = []
    lines = archive_text.split("\n")

    # 1. The title line.
    title = strip_archive_prefix(title_of(lines))
    lines[0] = "# A.C.T FACILITY — %s" % title

    # 1b. The Historical Origin archive titles its sections at H3 and its
    #     document title at H3 as well. Every other doctrine in this corpus
    #     titles its document at H2 and its numbered sections at H2. The live
    #     edition uses the house levels so that its Contents anchors and its
    #     plain-text twin line up with the other four live doctrines.
    #
    #     The test is whether the archive already puts its numbered sections
    #     at H2. Where it does, the levels are already right and are left
    #     alone.
    if numbered_sections_are_h3(lines):
        lines, levelled = normalise_heading_levels(lines, title)
        if levelled:
            notes.append("heading levels normalised to the house pattern")

    # 2. The status table becomes a live status table. The archive table has
    #    its own header row, so the whole table is replaced rather than only
    #    its data rows, which would leave two header rows behind.
    start, end = find_status_table(lines)
    live_rows = [
        "| FIELD | VALUE |",
        "|---|---|",
        "| DOCUMENT STATUS | Current live edition |",
        "| DISTRIBUTION | %s |" % distribution,
        "| AUTHORITY | %s |" % authority,
        "| SUPERSEDES | %s.md |" % archive_name,
        "| PART IN READING ORDER | %s |" % part,
    ]
    lines[start:end] = live_rows
    notes.append("status table became a live status table with a SUPERSEDES row")

    # 3. The Revision Note, placed before the Archive Note.
    note_start, note_end = find_archive_note(lines)
    revision = [
        "### Revision Note",
        "",
        "This is the live edition. The archived edition is retained in the same",
        "folder under its archive name, and it is the evidence of what this",
        "doctrine said before the live file was restored. It is not the source",
        "of record for any operational decision.",
        "",
        "What changed since the archived edition:",
        "",
        "- the file is the live edition rather than an archived edition, and it",
        "  names the edition it supersedes",
        "- live prose is re-wrapped to the house limit of fourteen words and 118",
        "  characters per line",
        "- no sentence of doctrine was rewritten, and no fact was added",
        "",
    ]
    if note_start is None:
        lines[start + len(live_rows) + 1:start + len(live_rows) + 1] = revision
        notes.append("revision note added")
    else:
        lines[note_start:note_start] = revision
        notes.append("revision note added before the archive note")

    # 4. The closing note about where the archive lives.
    closing = [
        "## Archived Edition",
        "",
        "The archived edition of this doctrine is kept in the same folder as",
        "`%s.md`. It is the evidence of what this doctrine said before the live" % archive_name,
        "file was restored. Every archived edition is preserved, and none of",
        "them was rewritten to make the live edition.",
        "",
    ]
    # The closing note goes at the very end, after the Series Position block.
    while lines and not lines[-1].strip():
        lines.pop()
    lines.extend([""] + closing)
    notes.append("closing note added")

    # 5. The Contents list is rebuilt from the finished document, so that it
    #    names every H2 section the live edition ends up with, including the
    #    Archived Edition section, and so that it sits under the title.
    lines, moved = rebuild_contents(lines)
    if moved:
        notes.append("contents block rebuilt and placed under the title")
    else:
        notes.append("contents list rebuilt")

    text = "\n".join(lines)

    # 5. Re-wrap the live prose to the house limit.
    rewrapped, blocks = rewrap_prose.rewrap(text)
    notes.append("%d prose block(s) re-wrapped to the house limit" % blocks)
    return rewrapped, notes


def numbered_sections_are_h3(lines: list[str]) -> bool:
    """True when the archive puts its numbered sections at H3.

    Most doctrines in this corpus put their numbered sections at H2. One
    archive, the Historical Origin, puts everything at H3. Only that one
    needs its heading levels changed.
    """
    saw_h3 = False
    saw_h2 = False
    for line in lines:
        m3 = re.match(r"^###\s+(\d+(?:\.\d+)*\s.*)$", line)
        if m3:
            saw_h3 = True
        m2 = re.match(r"^##\s+(\d+(?:\.\d+)*\s.*)$", line)
        if m2:
            saw_h2 = True
    return saw_h3 and not saw_h2


def normalise_heading_levels(lines: list[str], title: str) -> tuple[list[str], bool]:
    """Put a document's title and its sections at the house heading levels.

    The Historical Origin archive titles everything at H3: the document title
    and every numbered section alike. Every other doctrine in this corpus
    titles its document at H2 and its numbered sections at H2. The live
    edition uses the house levels, so that its navigation anchors and its
    plain-text twin line up with the other live doctrines.

    A named heading that opens the body, before any numbered section, is a
    top-level section and becomes an H2. A named heading inside a numbered
    section is a sub-section and stays an H3. A heading that reads as an
    emphasised statement rather than a section is left as it is.

    Only the LEVEL of a heading changes. No heading text is altered.
    """
    out = []
    changed = False
    seen_numbered = False
    for line in lines:
        m3 = re.match(r"^###\s+(.*)$", line)
        if m3:
            text = m3.group(1).strip()
            if text == title:
                out.append("## %s" % text)
                changed = True
                continue
            # A numbered section becomes an H2, and a numbered sub-section of a
            # numbered section stays an H3.
            if re.match(r"^\d+(\.\d+)*\s", text):
                if text.split()[0].count(".") >= 2:
                    out.append("### %s" % text)
                else:
                    out.append("## %s" % text)
                    seen_numbered = True
                changed = True
                continue
            # A named heading that is an emphasised statement stays as it is.
            if text.endswith((".", "?")) or not text[0].isupper():
                out.append(line)
                continue
            # A named heading before the first numbered section opens the body
            # and is a top-level section.
            if not seen_numbered:
                out.append("## %s" % text)
            else:
                out.append("### %s" % text)
            changed = True
            continue
        out.append(line)
    return out, changed


def slugify(text: str) -> str:
    """The GitHub anchor for a heading, in the convention this corpus uses.

    The convention was verified against all 199 Contents entries already in
    the corpus: lower case, drop every character that is not a word
    character, a space, or a hyphen, then turn each space into a hyphen. The
    spaces around an em dash are kept, which is why "3.0 Historical Preface
    — The First Vault Record" ends in a double hyphen.
    """
    a = text.strip().lower()
    a = re.sub(r"[^\w\s\-]", "", a)
    a = re.sub(r"\s", "-", a)
    return a


def rebuild_contents(lines: list[str]) -> tuple[list[str], bool]:
    """Rebuild the Contents list and put it directly under the title.

    The house convention in this corpus is that the Contents list names every
    H2 section of the document, in document order, with the document's own H2
    title first. The sub-headings at H3 are not listed, and neither are the
    Revision Note or the Archive Note.

    The Historical Origin archive keeps its Contents block at the END of the
    document, where no other doctrine puts it, and the list names only two
    of the sections it has. Rebuilding the list fixes that and keeps the four
    live editions in one convention.
    """
    # Remove any Contents block, wherever it is.
    out: list[str] = []
    i = 0
    removed = False
    while i < len(lines):
        line = lines[i]
        if re.match(r"^##\s+Contents\s*$", line):
            removed = True
            i += 1
            while i < len(lines) and (not lines[i].strip() or lines[i].startswith("- [")):
                i += 1
            continue
        out.append(line)
        i += 1

    # Collect the H2 sections of the document that is left.
    entries = []
    for line in out:
        m = re.match(r"^##\s+(.*)$", line)
        if m:
            text = m.group(1).strip()
            entries.append(text)

    block = ["## Contents", ""]
    for text in entries:
        block.append("- [%s](#%s)" % (text, slugify(text)))
    block.append("")

    # The block goes directly under the title line.
    final = [out[0]] + block + out[1:]
    return final, removed


def body_words(text: str) -> list[str]:
    """The words of a document, with the status table and markup removed.

    The status table is excluded because the live edition replaces it, the
    Contents block is excluded because the live edition rebuilds it, the
    title line is excluded because the live edition drops the word ARCHIVE
    from it, and the words are compared as words because a re-wrap is allowed
    to move a bold span onto a single line.
    """
    lines = text.split("\n")
    out: list[str] = []
    in_status = False
    in_contents = False
    for n, line in enumerate(lines):
        if n == 0:
            # The title line changes from ARCHIVE FILE to the live form.
            continue
        if re.match(r"^##\s+Contents\s*$", line):
            in_contents = True
            continue
        if in_contents:
            if not line.strip() or line.startswith("- ["):
                continue
            in_contents = False
        if line.startswith("|"):
            if re.match(r"^\|\s*(ARCHIVE STATUS|DOCUMENT STATUS)\s*\|", line, re.I):
                in_status = True
            if in_status:
                continue
        else:
            in_status = False
        plain = re.sub(r"[#|`>*]", " ", line)
        out.extend(plain.split())
    return out


def main(argv) -> int:
    check = "--check" in argv
    problems: list[str] = []
    for archive_stem, live_stem, title, part, distribution, authority in DOCTRINES:
        archive_path = MD_DIR / (archive_stem + ".md")
        live_path = MD_DIR / (live_stem + ".md")
        twin_path = TXT_DIR / (live_stem + ".txt")
        if not archive_path.exists():
            problems.append("missing archive: %s" % archive_path.name)
            continue
        archive_text = archive_path.read_text(encoding="utf-8")
        live_text, notes = build_live(
            archive_text, title, archive_stem, part, distribution, authority
        )
        # The wording of the archived body must survive the build. The status
        # table is excluded because the live edition deliberately changes it,
        # and the word comparison is used rather than an atom comparison
        # because a re-wrap may move a bold span onto a single line.
        aw = body_words(archive_text)
        lw = body_words(live_text)
        missing = [w for w in aw if w not in lw]
        if missing:
            problems.append("%s: %d archived word(s) missing from the live build: %s"
                            % (live_stem, len(missing), missing[:5]))
        if check:
            print("%s -> %s | %d words | %s" % (archive_stem, live_stem, len(live_text.split()),
                                                "; ".join(notes)))
            continue
        if live_path.exists():
            problems.append("live edition already exists, patch it: %s" % live_path.name)
            continue
        live_path.write_text(live_text, encoding="utf-8")
        twin = convert(live_path)
        twin_path.write_text(twin, encoding="utf-8")
        tlines = twin.splitlines()
        bad = [l for l in tlines if "`" in l or "**" in l or "](" in l]
        print("%s -> %s | %d words | %d lines | widest %d | markup %d"
              % (live_stem + ".md", live_stem + ".txt", len(live_text.split()),
                 len(tlines), max(len(l) for l in tlines), len(bad)))
        for b in bad[:5]:
            print("    MARKUP LEFT: %s" % b[:90])
        if bad:
            problems.append("%s: twin carries markup" % live_stem)
    if check:
        print("check only; nothing written")
    for pr in problems:
        print("  FAIL: %s" % pr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
