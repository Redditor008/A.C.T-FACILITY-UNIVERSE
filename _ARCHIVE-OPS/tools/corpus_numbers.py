#!/usr/bin/env python3
"""Measure every figure the Patch Saver and memos quote, and print it.

Anything a report cites must appear here first. A figure that cannot be measured
by this script is not a figure the archive may state.
"""
from __future__ import annotations

import collections
import pathlib
import re
import subprocess
import urllib.parse
import sys

# A silent workspace reset takes local history back to this commit and wipes
# scratch folders. HISTORY_PARENT_IS_SESSION_BASE 1 means the working tree has
# been reset since the last push and must be recovered before any commit.
SESSION_BASE = "a17dfd048c8666ce55c1dc2363bc40a0cfa0bf80"

ROOT = pathlib.Path(__file__).resolve().parents[2]
DOC = ROOT / "A.C.T Universe Document"
TECH_MD = DOC / "A.C.T Technology Document" / "TECH_MD"
TECH_TXT = DOC / "A.C.T Technology Document" / "TECH_TXT"
GOI = DOC / "A.C.T GOI Document"
ANOM = DOC / "A.C.T Anomaly Document"
STORY = DOC / "ACT MAIN STORY"
DOCTRINE = DOC / "A.C.T .md Document"
PATCH = ROOT / "_ARCHIVE-OPS" / "PATCH SAVER" / "Technology_Phase_Patch_Saver.md"

SKIP_PARTS = (".git", ".arena", "_ARCHIVE-OPS")

# House registry fields. Owner ruling: gate the registry shape. Sixteen records
# were found carrying a first registry table without these fields, a variance no
# gate covered and one that stayed invisible for the whole technology pass.
HOUSE_REGISTRY = [
    "TECHNOLOGY DESIGNATION", "TECHNOLOGY NAME", "ORIGIN", "PRIMARY CONTROLLER",
    "ATTACHED DIVISIONS", "OPERATIONAL STATUS", "RISK STATUS", "CLEARANCE REQUIRED",
]

# Owner ruling: what counts as one Patch Saver entry. The file carries four
# heading families that all read as an update, so a hand count silently picks
# whichever family the counter happened to match. This figure was quoted as 132
# from session memory and measured at 103, and nothing in the archive could say
# which was wrong. Only `## Prompt End Update — <date>, <title>` is an entry: it
# is the batch-closing record the Standing Update Rule requires, and it is the
# only family that carries both a date and a title. A Prompt Log records a prompt
# exchange, a Prompt Start Update opens a batch rather than closing one, and a
# Post-Push Verification Update annotates a push already logged elsewhere.
PATCH_ENTRY_HEAD = re.compile(r"^## Prompt End Update — \d{4}-\d{2}-\d{2}, .+$")


def longest_common_run(a: list[str], b: list[str]) -> int:
    """Length of the longest run of words appearing in order in both lists."""
    best = 0
    prev = [0] * (len(b) + 1)
    for i in range(1, len(a) + 1):
        row = [0] * (len(b) + 1)
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                row[j] = prev[j - 1] + 1
                if row[j] > best:
                    best = row[j]
        prev = row
    return best


def texts(include_ops: bool = False) -> list[pathlib.Path]:
    """Every Markdown and plain-text file in the archive.

    ``DOCUMENT_COUNT`` is the figure every report quotes and it counts the
    whole tree, backstage folders included. ``include_ops=False`` narrows to
    the reader-facing documents only, which is what the defect gates run over.
    """
    skip = (".git", ".arena") if include_ops else SKIP_PARTS
    out = []
    for p in ROOT.rglob("*"):
        if not p.is_file() or p.suffix not in (".md", ".txt"):
            continue
        if any(part in skip for part in p.parts):
            continue
        out.append(p)
    return out


def _in_log_tree(p):
    """True when p sits somewhere under an anomaly Log folder.

    Owner ruling 2026-10-25: the Log folders were divided into per-category
    subfolders, so a log's immediate parent is now a folder named after its
    category rather than one named Log. Testing only p.parent.name would have made
    LOG_CATEGORY_MISMATCHES and LOG_HOUSE_FORM_DEFECTS read 0 over an empty set the
    moment the move landed, which is the silent-zero failure the suite exists to
    prevent. Any ancestor named Log, or ending in " Log" as ITHYOS Log does, counts.
    """
    return any(q == "Log" or q.endswith(" Log") for q in p.parts)


def read(p: pathlib.Path) -> str:
    return p.read_text(encoding="utf-8", errors="replace")


# The three markers a list item may carry. A hyphen is the only one Markdown
# treats as a bullet; an em dash and an en dash are ordinary prose characters,
# so a line that opens with one renders as a paragraph line and not as an item.
LIST_MARKERS = ("- ", "— ", "– ")


def list_blocks(text: str):
    """Yield the top-level list blocks of a document.

    A block is the run of list items that belong to one list. The block is read
    the way Markdown reads it: an item may carry indented continuation lines and
    flush-left lazy continuation lines, a blank line may sit between items, and
    the list ends at the first line that follows a blank line and is neither an
    item nor a continuation.

    The block is the unit a marker rule can be applied to, because a rule that
    looked at the file instead would drag in lists that merely share a page.
    """
    fence = False
    block: list[tuple[int, str, str]] = []
    after_blank = True
    for i, line in enumerate(text.split("\n")):
        s = line.strip()
        if s.startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        if not s:
            after_blank = True
            continue
        if line.startswith((" ", "\t")):
            after_blank = False
            continue
        if s.startswith(LIST_MARKERS):
            block.append((i, s[:2], s[2:]))
            after_blank = False
            continue
        if block and not after_blank:
            after_blank = False
            continue
        if block:
            yield block
            block = []
        after_blank = False
    if block:
        yield block


def mixed_list_blocks(text: str) -> list[list[tuple[int, str, str]]]:
    """The list blocks whose items do not all carry the same marker.

    A block that mixes a hyphen bullet with an em dash renders as a list with
    one real item followed by a paragraph, which is the defect the fresh
    proofreading review found in the Brazil dossiers and which was never a gate.
    """
    out = []
    for block in list_blocks(text):
        if len({m for _, m, _ in block}) > 1:
            out.append(block)
    return out


def main() -> int:
    files = texts()
    md = [p for p in files if p.suffix == ".md"]
    tx = [p for p in files if p.suffix == ".txt"]
    r: "collections.OrderedDict[str, object]" = collections.OrderedDict()

    r["DOCUMENT_COUNT"] = len(texts(include_ops=True))
    r["DOCUMENT_COUNT_EX_OPS"] = len(files)
    r["MD_FILES"] = len(md)
    r["TXT_FILES"] = len(tx)
    # A file whose whole name is an extension has no suffix, so every
    # suffix-matching tool in this suite skips it and no count ever sees it.
    # That is how `_ARCHIVE-OPS/STORY WRITING RULE/.txt` survived: it held the
    # word PLACEHOLDER, it was invisible to every gate, and DOCUMENT_COUNT was
    # short by one for as long as it existed. The class is now counted so it
    # cannot return unseen.
    r["EXTENSION_NAMED_FILES"] = sum(
        1 for p in ROOT.rglob("*")
        if p.is_file() and p.suffix == "" and p.name in (".md", ".txt")
    )
    r["RECORDS_NOT_ONE_H1"] = sum(
        1 for p in md if len(re.findall(r"^# ", read(p), re.M)) != 1
    )
    r["RECORDS_ZERO_H1"] = sum(
        1 for p in md if len(re.findall(r"^# ", read(p), re.M)) == 0
    )
    r["BAD_EOF"] = sum(
        1 for p in files if not read(p).endswith("\n") or read(p).endswith("\n\n")
    )
    r["ODD_FENCE"] = sum(1 for p in files if read(p).count("\n```") % 2)
    r["TXT_BOLD_FILES"] = sum(1 for p in tx if "**" in read(p))
    r["TXT_LINK_FILES"] = sum(1 for p in tx if "](" in read(p))
    r["TXT_BACKTICK_FILES"] = sum(1 for p in tx if "`" in read(p))
    r["TXT_MD_HEADING_FILES"] = sum(
        1 for p in tx if re.search(r"^#{1,6} ", read(p), re.M)
    )
    # The four gates above never caught the markdown that was actually leaking.
    # TXT_BOLD/LINK/BACKTICK/HEADING all read 0 on 2026-10-23 while 3,584 markdown
    # horizontal rules and 93 markdown italics spans sat in the corpus. A gate is
    # only as good as the pattern it checks, so these two close that hole:
    # a bare --- line is a markdown rule (the house bar is 71 box characters), and
    # a single-asterisk pair is markdown italics. In-world notation is exempt:
    # ^_* is a stage direction in the MAGICAL MEW lyric scripts and a lone * is a
    # scene break, so only paired spans on one line count.
    # Owner ruling 2026-10-23: the corpus carries no box-drawing characters at all.
    # Every rule and box is ASCII, so a stray ═ or ╔ is a regression.
    boxdraw = "\u2550\u2551\u2554\u2557\u255a\u255d"
    r["BOXDRAW_CHARACTERS"] = sum(
        read(p).count(c) for p in files for c in boxdraw
    )
    r["TXT_MD_RULE_LINES"] = sum(
        1
        for p in tx
        for line in read(p).split("\n")
        if re.match(r"^[ \t]*(---+|\*\*\*+|___+)[ \t]*$", line)
    )
    r["TXT_MD_ITALIC_SPANS"] = sum(
        1
        for p in tx
        for m in re.finditer(r"(?<!\*)\*(?!\s)([^*\n]{1,120}?)(?<!\s)\*(?!\*)", read(p))
    )
    # A rule narrower than the widest line in its own file reads as a broken rule,
    # so it must span the text it separates. Owner ruling 2026-10-23: measure the
    # file's own max character count per row first, then size every rule to it.
    # Covers both the box-bar form and the ASCII +---+ form.
    #
    # This gate shipped blind on its first draft. It used set(x) > set("═ "),
    # which tests proper superset, not "is not made only of bar characters", so
    # widest collapsed to its 0 default and the comparison could never fire. The
    # injection audit caught it: the gate read 0 against a file holding a
    # 9-character bar over 100 characters of text.
    # Owner ruling 2026-10-23: two box separators in a row is a defect. 25 of them
    # sat unnoticed in 4 GOI records until they were counted by hand, which is the
    # whole argument for a gate: a defect nobody counts stays a defect.
    # Owner ruling 2026-10-24: a markdown heading is already emphasised, so bold
    # markup inside one is redundant and renders literally in some viewers. 131 of
    # them sat across 13 files, found only because a newcomer read turned up one.
    # Owner ruling 2026-10-24: an H1 immediately followed by 2 or more sibling H2s
    # with no prose between makes one document appear in a table of contents as
    # several separate entries. A newcomer read found one instance by hand; scanning
    # the shape found 60. The shape is the defect, so the gate tests the shape.
    # Owner ruling 2026-10-24: a chapter whose opening tells the same beat twice.
    # Seven chapters carried a leftover paragraph from the RULE 3.1 opening rewrite,
    # where the new opening was prepended and the old one never removed. The
    # manuscript lockstep gate could not see it: the manuscript carried the same
    # duplication, so the two still agreed.
    # Owner ruling: gate the wording, not the string. The previous version matched
    # an exact 24-character fragment within the first 30 character offsets of the
    # first six sentences, and it read 0 against two chapters that repeat their own
    # opening in reworded form. Two causes compounded. Markdown italics directly
    # after a full stop defeated the sentence splitter, so "there.* Not the" never
    # split and several sentences merged into one. The fragment scan then covered
    # only the first 30 offsets of a sentence, so a duplicate sitting further along
    # a long merged sentence was invisible.
    #
    # The replacement compares word runs. Five consecutive shared words between two
    # of the first eight sentences is the threshold. It was validated against every
    # chapter before installation: it fires on the two chapters that repeat an
    # opening in reworded form and stays silent on the other eleven, including the
    # five hand-verified as clean, whose highest shared run is four words.
    r["STORY_OPENING_REPEATS"] = 0
    for p in sorted(STORY.glob("Chapters/*.md")):
        if p.name == "README.md":
            continue
        body = re.sub(r"^#.*$", "", read(p), flags=re.M)
        body = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", body)
        body = re.sub(r"[*_`]", "", body)
        opens: list[list[str]] = []
        for s in re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", body).strip()):
            w = re.findall(r"[a-z0-9']+", s.lower())
            if len(w) >= 6:
                opens.append(w)
            if len(opens) >= 8:
                break
        if any(
            longest_common_run(opens[i], opens[j]) >= 5
            for i in range(len(opens))
            for j in range(i + 1, len(opens))
        ):
            r["STORY_OPENING_REPEATS"] += 1
    # Owner ruling: gate the sentence-case defect. The pattern is restricted to a
    # single line on purpose. Quoted artefacts in this story are deliberately
    # lowercase and sit on their own line after a sentence-ending full stop, so a
    # pattern whose whitespace class matched line breaks would flag them. It did
    # exactly that once, in the fix that introduced this gate, and it capitalised
    # five quoted lines including a one-word pacing beat. Matching within a line
    # only keeps the defect class and excludes the artefact class, so no exemption
    # list is needed.
    #
    # The full stop must also follow a lowercase letter or a closing quote, which
    # excludes abbreviations such as A.R.R. and A.C.T where it follows a capital.
    r["STORY_LOWERCASE_SENTENCE_STARTS"] = 0
    _lowstart = re.compile(r"(?<=[a-z\u201d)\u2019])\.[ \t]+[a-z]")
    for p in sorted(STORY.glob("Chapters/*.md")):
        if p.name == "README.md":
            continue
        if any(_lowstart.search(ln) for ln in read(p).split("\n")):
            r["STORY_LOWERCASE_SENTENCE_STARTS"] += 1
    # Owner ruling, from a fresh-eyes reader review: a README that describes the
    # folder and then stops is a dead end, and a link that does not resolve is
    # worse than no link. Both were found by hand walking the repository as a new
    # reader, so both are gated here. Presentation folders are excluded because
    # they hold assets and reserved space rather than documents to open.
    _rd_skip = {".git", ".arena", "Logo", "docs", "__pycache__"}
    _readmes = [p for p in ROOT.rglob("README.md")
                if p.is_file() and not any(x in p.parts for x in _rd_skip)]
    r["README_BROKEN_LINKS"] = 0
    r["README_DEAD_ENDS"] = 0
    r["README_ABSOLUTE_LINKS_DEAD"] = 0
    _lk = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
    # Review 9 (F1): the two shelf READMEs carried 547 absolute GitHub links
    # pinned to blob/main, a ref whose layout no longer exists. An absolute
    # blob link is checkable - the branch ref may hold a slash, so the repo
    # path is whatever follows the ref - and a link whose path is not in the
    # tree is dead wherever it points.
    _blob = re.compile(
        r"https://github\.com/Redditor008/A\.C\.T-FACILITY-UNIVERSE/"
        r"blob/((?:arena/)?[A-Za-z0-9._-]+|main)/([^\s)]+)")
    for p in _readmes:
        text = read(p)
        if not _lk.search(text):
            r["README_DEAD_ENDS"] += 1
            continue
        for m in _lk.finditer(text):
            tgt = m.group(2)
            if tgt.startswith("http"):
                gm = _blob.match(tgt)
                if gm and not (ROOT / urllib.parse.unquote(gm.group(2))).exists():
                    r["README_ABSOLUTE_LINKS_DEAD"] += 1
                continue
            if not (p.parent / urllib.parse.unquote(tgt.split("#")[0])).resolve().exists():
                r["README_BROKEN_LINKS"] += 1
                break

    # Review 9 (F2): the corpus-wide relative-link check. Every Markdown
    # edition outside the operations tree must resolve its own relative links,
    # and its absolute blob links must name paths that exist in the tree.
    r["CORPUS_MD_DEAD_LINKS"] = 0
    # Owner rule 2026-12-29: a link must be a git link - a relative repository
    # path or an immutable commit link - never a link that embeds the arena
    # session branch ref, which dies with the session. The count covers every
    # Markdown file in the repository, corpus and operations alike.
    r["ARENA_BRANCH_LINKS"] = 0
    _arena_ref = re.compile(
        r"https://github\.com/[^/\s)\]]+/[^/\s)\]]+/(?:blob|tree)/arena/[^\s)\]]+")
    for p in ROOT.rglob("*.md"):
        if ".git" in p.parts:
            continue
        r["ARENA_BRANCH_LINKS"] += len(_arena_ref.findall(read(p)))
    # Merge-proof links, owner rule 2026-12-29: an absolute link must point at
    # an immutable commit hash, never a branch ref, so it keeps working after
    # the working branch merges with any branch - a branch ref can be deleted
    # or repointed, a commit hash cannot. Commit links (/commit/<40 hex>) are
    # the allowed absolute form; blob and tree links whose ref is not a full
    # commit hash are counted here, across every Markdown file in the
    # repository, corpus and operations alike.
    r["BRANCH_REF_LINKS"] = 0
    _branch_ref = re.compile(
        r"https://github\.com/[^/\s)\]]+/[^/\s)\]]+/(?:blob|tree)/"
        r"(?![0-9a-f]{40}(?:/|[)\s]))[^/\s)\]]+")
    for p in ROOT.rglob("*.md"):
        if ".git" in p.parts:
            continue
        r["BRANCH_REF_LINKS"] += len(_branch_ref.findall(read(p)))
    for p in DOC.rglob("*.md"):
        for m in _lk.finditer(read(p)):
            tgt = m.group(2)
            if tgt.startswith("http"):
                gm = _blob.match(tgt)
                if gm and not (ROOT / urllib.parse.unquote(gm.group(2))).exists():
                    r["CORPUS_MD_DEAD_LINKS"] += 1
                continue
            if not tgt or tgt.startswith("mailto:"):
                continue
            if not (p.parent / urllib.parse.unquote(tgt.split("#")[0])).resolve().exists():
                r["CORPUS_MD_DEAD_LINKS"] += 1
    # Owner finding: six Experiment & Testing dossiers claimed CATEGORY IV, which
    # the doctrine reserves for Incident & Breach. The correct number is III. The
    # gate parses the canonical list out of the doctrine rather than hardcoding it,
    # so it stays correct if a category is ever renamed. Files with no DOCUMENT
    # CATEGORY line are deliberately not counted: the Log folders also hold
    # recovered in-world artefacts, memoranda, personnel dossiers and side tales,
    # which are not Anomaly Log Category documents and correctly carry no such line.
    _cat_doc = ROOT / ("A.C.T Universe Document/A.C.T .md Document/"
                       "ACT_Anomaly_Log_Categories_In_World_Explanation.md")
    r["LOG_CATEGORY_MISMATCHES"] = 0
    if _cat_doc.is_file():
        _canon = {m.group(1): re.sub(r"[^a-z]", "", m.group(2).lower())
                  for m in re.finditer(r"^## CATEGORY (\w+) \u2014 (.+?)\s*$",
                                       read(_cat_doc), re.M)}
        _norm = lambda x: re.sub(r"[^a-z]", "", x.lower())
        _anom = ROOT / "A.C.T Universe Document/A.C.T Anomaly Document"
        for p in sorted(_anom.rglob("*.txt")):
            if not p.is_file() or not _in_log_tree(p):
                continue
            text = read(p)
            m = re.search(r"DOCUMENT CATEGORY:\s*(.*?)(?:\n(?!\s{20})|\Z)", text, re.S)
            if not m:
                continue
            line = re.sub(r"\s+", " ", m.group(1)).strip()
            mm = re.match(r"CATEGORY\s+(\w+)\s*[\u2014-]\s*(.+)", line)
            if not mm:
                r["LOG_CATEGORY_MISMATCHES"] += 1
                continue
            num, name = mm.group(1), _norm(mm.group(2))
            exp = _canon.get(num)
            if exp is None:
                r["LOG_CATEGORY_MISMATCHES"] += 1
            # Owner finding 2026-10-25. The comparison used to allow a substring
            # either way, which made the gate blind to a truncated category title:
            # 5 dossiers read "CATEGORY XII — Personal & Recovered Journal" and
            # "CATEGORY X — Communication & Internal Correspondence", both dropping
            # the trailing word Dossier. Because the stripped form of the short title
            # is a prefix of the stripped canonical title, `name in exp` was true and
            # the gate read 0 while 5 files disagreed with the doctrine. Exact
            # equality is now required, and the 5 titles were corrected to match.
            elif name != exp:
                r["LOG_CATEGORY_MISMATCHES"] += 1
    # Owner ruling after a correction that logs had drifted into a flat generic
    # shape. The house form was read out of the richest existing dossiers and
    # consists of an INCLUDED LOG TYPES list, a CATEGORY PURPOSE statement,
    # numbered SECTION blocks, and a DOSSIER CLOSING.
    #
    # Only the numbered SECTION block is gated, and the reason is measured rather
    # than chosen. Across the 84 anomaly logs that carry a DOCUMENT CATEGORY line,
    # every one has a numbered section, so the requirement is already universal and
    # gating it changes nothing. The other markers are not universal: CATEGORY
    # PURPOSE is absent from 52 and DOSSIER CLOSING from 29. Gating those would
    # flag legitimate pre-existing owner content, which the standing rule forbids
    # rewriting unilaterally. They are recorded here as measured findings, not
    # enforced.
    #
    # The eight logs with no DOCUMENT CATEGORY line are excluded because they are
    # not Anomaly Log Category documents: three are recovered in-world artefacts,
    # two are internal memoranda, one is a personnel dossier, one is a recovered
    # diary, and one is a side tale.
    # Owner ruling 2026-10-25: the three anomaly Log folders were divided into
    # per-category shelves, so a reader looking for testing records or sensor
    # records goes to one shelf instead of scanning a flat list of 92. Every
    # dossier must therefore sit in the shelf its DOCUMENT CATEGORY names, and a
    # file dropped back into the Log root or filed on the wrong shelf is a
    # defect. Shelves are numbered 01 to 12 after the doctrine's own category
    # numbers so they sort in doctrine order rather than alphabetically, and
    # files carrying no DOCUMENT CATEGORY line go to 00-Non-Category-Records.
    # The gate tests the numeric prefix rather than the whole folder name so a
    # shelf may be renamed without the gate going stale.
    # Owner ruling 2026-10-26. The four house-form markers were backfilled across
    # the whole corpus, so coverage is now 86 of 86 for LOG TYPE, INCLUDED LOG
    # TYPES and CATEGORY PURPOSE. That is the condition that makes gating safe:
    # earlier in this work CATEGORY PURPOSE was missing from 52 dossiers and
    # DOSSIER CLOSING from 29, and gating then would have flagged legitimate
    # pre-existing owner content. Gating now costs nothing and stops the markers
    # being dropped again.
    #
    # DOSSIER CLOSING carries one exception and it is structural rather than a list
    # of filenames. The owner ruled that the two Thorne memoranda should not have a
    # closing block because they are internal correspondence rather than dossiers.
    # Those files are detected by the INTERNAL MEMORANDUM line in their own title
    # block, so a new memorandum is exempted by the same rule without anyone
    # editing this gate.
    # Owner finding 2026-10-26. One dossier of the 86 carried no PRIMARY FILE line
    # at all, while both its sibling dossiers named theirs. A supplementary dossier
    # that does not say which anomaly it supports cannot be filed against anything,
    # so every one must name its primary file.
    #
    # This gate tests presence and not resolution, deliberately. AFD-715 names
    # ACT-715-Unknown-ACT-Reality-List and no file in the repository matches it, but
    # whether that list should exist here is an open owner decision, and a gate that
    # tested resolution would fail CI on a question nobody has answered yet.
    r["LOG_PRIMARY_FILE_GAPS"] = 0
    _anom5 = ROOT / "A.C.T Universe Document/A.C.T Anomaly Document"
    for p in sorted(_anom5.rglob("*.txt")):
        if not _in_log_tree(p):
            continue
        text = read(p)
        if "DOCUMENT CATEGORY:" not in text or "PRIMARY FILE:" in text:
            continue
        # Two record types are not about an anomaly and so have no primary file
        # to name. Both are detected from their own text rather than from a list
        # of filenames: an internal memorandum says so in its title block, and a
        # personnel record carries "(Personnel Record)" in its DESIGNATION. Four
        # files are exempted by these rules today, two of each kind.
        if "INTERNAL MEMORANDUM" in text:
            continue
        desig = re.search(r"^(?:PERSONNEL FILING|DESIGNATION):\s*(.+)$", text, re.M)
        if desig and "Personnel Record" in desig.group(1):
            continue
        r["LOG_PRIMARY_FILE_GAPS"] += 1
    r["LOG_MARKER_GAPS"] = 0
    _anom4 = ROOT / "A.C.T Universe Document/A.C.T Anomaly Document"
    for p in sorted(_anom4.rglob("*.txt")):
        if not _in_log_tree(p):
            continue
        text = read(p)
        if "DOCUMENT CATEGORY:" not in text:
            continue
        memo = "INTERNAL MEMORANDUM" in text
        for marker in ("LOG TYPE:", "INCLUDED LOG TYPES:",
                       "CATEGORY PURPOSE", "DOSSIER CLOSING"):
            if marker in text:
                continue
            if marker == "DOSSIER CLOSING" and memo:
                continue
            r["LOG_MARKER_GAPS"] += 1
    r["LOG_SHELF_MISMATCHES"] = 0
    _arabic = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7,
               "VIII": 8, "IX": 9, "X": 10, "XI": 11, "XII": 12}
    _anom3 = ROOT / "A.C.T Universe Document/A.C.T Anomaly Document"
    for p in sorted(_anom3.rglob("*.txt")):
        if not _in_log_tree(p):
            continue
        m = re.search(r"DOCUMENT CATEGORY:\s*CATEGORY\s+([IVX]+)", read(p))
        want = (f"{_arabic[m.group(1)]:02d}-"
                if m and m.group(1) in _arabic else "00-")
        if not p.parent.name.startswith(want):
            r["LOG_SHELF_MISMATCHES"] += 1
    r["LOG_HOUSE_FORM_DEFECTS"] = 0
    _anom2 = ROOT / "A.C.T Universe Document/A.C.T Anomaly Document"
    for p in sorted(_anom2.rglob("*.txt")):
        if not p.is_file() or not _in_log_tree(p):
            continue
        text = read(p)
        if "DOCUMENT CATEGORY:" not in text:
            continue
        if not re.search(r"SECTION\s+\d+", text):
            r["LOG_HOUSE_FORM_DEFECTS"] += 1
    r["TITLE_STACK_DOCUMENTS"] = 0
    for p in md:
        ls = read(p).split("\n")
        if not ls or not ls[0].startswith("# "):
            continue
        i = 1
        stack = 0
        while i < len(ls):
            s = ls[i].strip()
            if not s:
                i += 1
                continue
            if s.startswith("## ") and not s.startswith("### "):
                stack += 1
                i += 1
                continue
            break
        if stack >= 2:
            r["TITLE_STACK_DOCUMENTS"] += 1
    r["MD_BOLD_IN_HEADING_LINES"] = sum(
        1
        for p in md
        for line in read(p).split("\n")
        if re.match(r"^#{1,6} ", line) and "**" in line
    )
    # Owner ruling 2026-10-24: GitHub renders a folder's README as its landing page,
    # so every folder needs one. ROOT_FOLDERS_WITHOUT_README only ever tested the
    # top level and read 0 while 24 nested folders had nothing.
    # `__pycache__` is Python bytecode written by running the tools in this folder.
    # It is a build artifact and can never need a README, but it appeared the moment
    # the tools were executed and took the figure from 0 to 1.
    # `.github` holds workflow definitions rather than archive content, so it is
    # exempt for the same reason `Logo` and `docs` are: there is nothing in it for
    # a reader to be orientated inside. Found when CI ran on a fresh checkout and
    # reported two folders the local workspace had not yet grown.
    _skip = {".git", ".arena", ".github", "Logo", "docs", "node_modules", "__pycache__"}
    # Owner ruling 2026-10-24: a README that renders is not the same as a README
    # worth reading. The first 24 were generated with a correct shape and nothing to
    # say, and no gate complained because none tested quality.
    r["THIN_READMES"] = 0
    r["READMES_WITHOUT_SECTIONS"] = 0
    for p in ROOT.rglob("README.md"):
        if any(part in {".git", ".arena"} for part in p.parts):
            continue
        body = read(p)
        if len(body.split()) < 40:
            r["THIN_READMES"] += 1
        if not re.search(r"^## ", body, re.M):
            r["READMES_WITHOUT_SECTIONS"] += 1
    # TXT records remain in Anomaly Modern txt/ and Anomaly Legacy 01 txt/,
    # while their hand-written Markdown navigation lives in the structurally
    # parallel md/ trees. Accept the README at the matching relative path for
    # those TXT shelves; this covers the root, Log and category directories
    # without per-folder exceptions.
    _readme_names = ("README.md", "readme.md", "README.txt", "README")
    _anomaly_doc = ROOT / "A.C.T Universe Document" / "A.C.T Anomaly Document"
    _modern_txt = _anomaly_doc / "Anomaly Modern txt"
    _modern_md = _anomaly_doc / "Anomaly Modern md"
    _legacy_txt = _anomaly_doc / "Anomaly Legacy 01 txt"
    _legacy_md = _anomaly_doc / "Anomaly Legacy 01 md"

    def _has_navigation_readme(folder: pathlib.Path) -> bool:
        if any((folder / name).exists() for name in _readme_names):
            return True
        for txt_root, md_root in ((_modern_txt, _modern_md),
                                  (_legacy_txt, _legacy_md)):
            try:
                relative = folder.relative_to(txt_root)
            except ValueError:
                continue
            parallel = md_root / relative
            return any((parallel / name).exists() for name in _readme_names)
        return False

    r["FOLDERS_WITHOUT_README"] = 0
    for d in ROOT.rglob("*"):
        if not d.is_dir() or any(part in _skip for part in d.parts):
            continue
        if not _has_navigation_readme(d):
            r["FOLDERS_WITHOUT_README"] += 1
    r["DOUBLED_RULE_LINES"] = 0
    for p in files:
        ls = read(p).split("\n")
        for a, b in zip(ls, ls[1:]):
            if (a.strip() and set(a.strip()) <= set("+= ") and "=" in a
                    and b.strip() and set(b.strip()) <= set("+= ") and "=" in b):
                r["DOUBLED_RULE_LINES"] += 1
    r["TXT_NARROW_BAR_LINES"] = 0
    rule_chars = set("═+- ")
    for p in tx:
        ls = read(p).split("\n")
        widest = max(
            (len(x) for x in ls if x.strip() and not set(x.strip()) <= rule_chars),
            default=0,
        )
        for i, x in enumerate(ls):
            if not (x.strip() and set(x.strip()) <= rule_chars and {"═", "-"} & set(x.strip())):
                continue
            # A rule flanked by pipe cell rows belongs to a box and must match the
            # width of those cells, not the width of the file. Only a standalone
            # separator is required to span the text it divides.
            above = ls[i - 1].strip() if i else ""
            below = ls[i + 1].strip() if i + 1 < len(ls) else ""
            if above.startswith("|") or below.startswith("|"):
                continue
            # Below 40 characters a rule is a small label frame, not a separator.
            if len(x.strip()) >= 40 and len(x.strip()) < min(widest, 118):
                r["TXT_NARROW_BAR_LINES"] += 1
    r["TXT_WIDE_PROSE_LINES"] = sum(
        1
        for p in tx
        for line in read(p).split("\n")
        if len(line) > 118
        and not line.lstrip().startswith(("|", "+", "-", "*", "#", "=", "`", ">"))
    )
    # A wide line carrying a link target is atomic and cannot be wrapped without
    # breaking the link, so it is counted apart from wide prose. Owner ruling:
    # links are written as [Short Name](GitHub blob URL) and the URL length is
    # accepted. Prose over the limit is still a defect.
    wide_link = 0
    wide_prose = 0
    for p in md:
        for line in read(p).split("\n"):
            if len(line) <= 118 or line.lstrip().startswith(
                ("|", "+", "-", "*", "#", "=", "`", ">")
            ):
                continue
            if "](" in line:
                wide_link += 1
            else:
                wide_prose += 1
    r["MD_WIDE_LINK_LINES"] = wide_link
    r["MD_WIDE_PROSE_LINES"] = wide_prose

    # Owner finding 2026-12-06: a list that opens with a hyphen bullet and
    # continues with em dashes renders as one list item followed by a paragraph,
    # because Markdown does not treat an em dash as a bullet. The Brazil site
    # dossiers were found this way, and the same shape was sitting in 120
    # Markdown blocks and 97 plain-text blocks across the corpus with no gate
    # over it. Blocks that use one marker throughout are left alone: a file that
    # writes its whole list with em dashes is that file's established form, and
    # a rule that rewrote it would be rewriting the archive's voice.
    r["MIXED_LIST_MARKERS"] = sum(
        len(mixed_list_blocks(read(p))) for p in files
    )

    # Owner finding 2026-12-06: the story index said of itself that it was
    # generated and therefore could not drift, quoted the manuscript at 24,546
    # words and the dossier at 24,275, and then said of the dossier that it was
    # longer than the manuscript. No generator exists; the manuscript figure was
    # 202 words stale; and the comparison was the wrong way round, because on
    # the archive's own measure the dossier is 69 words SHORTER than the story.
    # The convention is recoverable from history - at the commit that corrected
    # these figures the quoted pair was exactly the whitespace-token count of
    # the two Markdown files - so the figures are now measured against the
    # files and the claim is gated instead of asserted.
    r["STORY_INDEX_WORD_COUNTS"] = 0
    _story_index = STORY / "00-Story-Index.md"
    _story_dossier = STORY / "08-The_Complete_Abyssal_Archive_Dossier.md"
    _story_ms = STORY / "01-The-Facility-That-Forgot-Its-First-Lie-Full-Manuscript.md"
    if _story_index.is_file() and _story_dossier.is_file() and _story_ms.is_file():
        _measured = {len(read(_story_ms).split()), len(read(_story_dossier).split())}
        _quoted_all: set[int] = set()
        _quoted_index: set[int] = set()
        for _f in (_story_index, _story_dossier):
            for m in re.finditer(r"(\d{1,3}(?:,\d{3})+)(?:\s+words|-word)", read(_f)):
                _quoted_all.add(int(m.group(1).replace(",", "")))
                if _f == _story_index:
                    _quoted_index.add(int(m.group(1).replace(",", "")))
        r["STORY_INDEX_WORD_COUNTS"] = (
            len(_quoted_all - _measured) + len(_measured - _quoted_index)
        )

    # Owner finding 2026-12-06: the story index gave its reading order as
    # backticked paths, so the eight entries a newcomer is told to open first
    # were not clickable. They are relative links now, and a rename in the
    # story folder would break them silently unless something checks.
    r["STORY_INDEX_LINKS"] = 0
    _story_index_links = STORY / "00-Story-Index.md"
    if _story_index_links.is_file():
        for _m in re.finditer(r"\[([^\]]+)\]\(([^)]+)\)", read(_story_index_links)):
            _t = _m.group(2)
            if _t.startswith("http"):
                continue
            if not (_story_index_links.parent
                    / urllib.parse.unquote(_t.split("#")[0])).resolve().exists():
                r["STORY_INDEX_LINKS"] += 1

    tmd = sorted(p for p in TECH_MD.iterdir() if p.is_file() and p.suffix == ".md")
    ttx = sorted(p for p in TECH_TXT.iterdir() if p.is_file() and p.suffix == ".txt")
    r["TECH_MD_FILES"] = len(tmd)
    r["TECH_TXT_FILES"] = len(ttx)
    r["TECH_RECORDS"] = len(tmd) - 2
    # Owner ruling 2026-10-24: the house record shape is 14 named H2s in a fixed
    # order and 1,800 to 2,600 words. Nine records sat below the floor and one was
    # off-shape, and both were found by hand-listing rather than by a gate.
    HOUSE_H2 = [
        "FUNCTION SUMMARY", "ORIGIN AND CUSTODY", "PHYSICAL OR SYSTEM DESCRIPTION",
        "TECHNICAL SPECIFICATION", "INTERFACE AND OPERATING ENVELOPE", "OPERATING PROCEDURE",
        "SERVICING AND CALIBRATION", "FAULT ISOLATION", "KNOWN LIMITS", "FAILURE HISTORY",
        "DIVISION USE", "CROSS-REFERENCES", "OPEN QUESTIONS", "FILE METADATA",
    ]
    r["TECH_RECORDS_UNDER_1800"] = 0
    # Owner ruling: audit first, then decide. The audit found ZERO .txt lines over
    # 118 characters across the whole corpus, so this gate reads 0 today and is a
    # pure regression guard. It exists because a hand-built box once came out 186
    # characters wide and every existing wide-line gate exempted box rows, so
    # nothing saw it. TXT_WIDE_PROSE_LINES measures prose and skips box geometry;
    # this one measures every line.
    r["TXT_LINES_OVER_118"] = 0
    for f in texts():
        if f.suffix != ".txt":
            continue
        for line in read(f).split("\n"):
            if len(line) > 118:
                r["TXT_LINES_OVER_118"] += 1

    r["STORY_TWIN_WORD_DRIFT"] = 0
    r["TECH_RECORDS_OFF_SHAPE"] = 0
    r["TECH_RECORDS_REGISTRY_OFF_SHAPE"] = 0
    for f in tmd:
        # The record template is a scaffold, not a record: it is short by design and
        # names every section without filling it in. Counting it made both gates
        # report a defect that is not one.
        if f.name == "README.md" or f.name.startswith("00_"):
            continue
        body = read(f)
        if len(body.split()) < 1800:
            r["TECH_RECORDS_UNDER_1800"] += 1
        heads = [h.strip() for h in re.findall(r"^## (.+)$", body, re.M)]
        # Match on the leading phrase, not the exact string. 123 records carry the
        # origin section as ORIGIN AND DEPLOYMENT, ORIGIN AND DOCTRINE or ORIGIN AND
        # DEVELOPMENT, and an exact-name test reported all of them as missing a
        # section they plainly have. The first reading of this gate gave 131
        # off-shape records when the real count is far lower.
        # Key on the FIRST WORD only. The previous fix keyed on the phrase before
        # " AND ", which handled ORIGIN AND DEPLOYMENT but still missed FUNCTION
        # OUTLINE against FUNCTION SUMMARY, leaving 33 records falsely flagged.
        # A section is present when a heading opens with the same first word.
        # Punctuation must be stripped too. TECH-GOI-071-1..4 carry the heading
        # "ORIGIN, CUSTODY, AND OPERATION"; a bare split() yields "ORIGIN," which
        # never equals "ORIGIN", so all four were flagged for a section they have.
        def first(h):
            return h.split()[0].strip(",.;:-") if h.split() else ""

        # FIFTH correction. First-word matching cannot see a house phrase that
        # appears later in a heading: TECH-ACT-004 heads its physical section
        # "GRADE STRUCTURE AND SYSTEM DESCRIPTION" and TECH-ACT-137 heads its
        # division section "OPERATOR QUALIFICATION AND DIVISION USE". Both were
        # reported missing a section they plainly carry.
        #
        # A section is now present when any accepted phrase for it occurs anywhere
        # in a heading. The phrase list is curated, not derived, because a derived
        # rule is what produced the four earlier false readings. Every entry below
        # was read out of a real record and is cited.
        PHRASES = {
            "FUNCTION SUMMARY": ["FUNCTION SUMMARY", "FUNCTION OUTLINE",
                                 "FUNCTIONAL IDENTITY"],
            "ORIGIN AND CUSTODY": ["ORIGIN", "PROVENANCE", "ACQUISITION AND CUSTODY"],
            "PHYSICAL OR SYSTEM DESCRIPTION": ["PHYSICAL", "SYSTEM DESCRIPTION",
                                               "THEATER LAYOUT", "OPERATING PRINCIPLE"],
            "TECHNICAL SPECIFICATION": ["TECHNICAL SPECIFICATION"],
            "INTERFACE AND OPERATING ENVELOPE": ["INTERFACE", "FITMENT",
                                                 "DEPLOYMENT ENVELOPE"],
            # TECH-ACT-137 heads its procedure section "DEPLOYMENT ENVELOPE" and
            # carries the numbered operating sequence inside it. It is genuinely the
            # operating procedure, so the phrase is accepted for both sections in the
            # one record that uses it for both.
            "OPERATING PROCEDURE": ["OPERATING PROCEDURE", "TRANSFER PROCEDURE",
                                    "DEPLOYMENT ENVELOPE"],
            "SERVICING AND CALIBRATION": ["SERVICING"],
            "FAULT ISOLATION": ["FAULT ISOLATION"],
            "KNOWN LIMITS": ["KNOWN LIMITS", "RESTRICTIONS"],
            "FAILURE HISTORY": ["FAILURE"],
            "DIVISION USE": ["DIVISION USE", "DIVISION ACCESS"],
            "CROSS-REFERENCES": ["CROSS-REFERENCE"],
            "OPEN QUESTIONS": ["OPEN QUESTIONS", "OPEN ENGINEERING",
                               "KNOWLEDGE GAPS"],
            "FILE METADATA": ["FILE METADATA"],
        }

        def present(want):
            return any(ph in h for ph in PHRASES[want] for h in heads)
        if any(not present(h) for h in HOUSE_H2):
            r["TECH_RECORDS_OFF_SHAPE"] += 1

        # Owner ruling: gate the registry shape too. Sixteen records were found
        # carrying a first registry table without the house fields, a variance that
        # no gate covered and that stayed invisible for the whole technology pass.
        # This counts the first pipe table only, which is the record registry.
        reg = re.search(r"^(?:\|.+\n)+", body, re.M)
        if reg:
            cells = [x.strip().upper() for x in reg.group(0).split("|")]
            if any(k not in cells for k in HOUSE_REGISTRY):
                r["TECH_RECORDS_REGISTRY_OFF_SHAPE"] += 1

    r["TECH_UNPAIRED_TWINS"] = len({p.stem for p in tmd} ^ {p.stem for p in ttx})

    goi_md = [p for p in GOI.rglob("*") if p.is_file() and p.suffix == ".md"]
    r["GOI_MD_FILES"] = len(goi_md)
    # GOI_MD_FILES counts every Markdown file under the GOI folder, READMEs,
    # templates and format notes included. GOI_DOSSIERS counts the dossiers
    # themselves, which is the figure the root README quotes.
    r["GOI_DOSSIERS"] = len(
        [
            p
            for p in goi_md
            if re.match(r"GOI-[A-Z]{2}-[A-Z]-\d{3}", p.stem)
        ]
    )
    letters: "collections.Counter[str]" = collections.Counter()
    for p in GOI.rglob("*"):
        if p.is_file() and p.suffix in (".md", ".txt"):
            for m in re.finditer(r"GOI-([A-Z]{2})-([A-Z])-\d{3}", p.name):
                letters[m.group(2)] += 1
    r["GOI_ALIGNMENT_LETTERS"] = len(letters)
    r["GOI_LETTER_TALLY"] = " ".join(f"{k}{letters[k]}" for k in sorted(letters))

    anom = [
        p
        for p in ANOM.rglob("*")
        if p.is_file()
        and p.suffix in (".md", ".txt")
        and p.name != "ANOMALY_RECORD_INDEX.md"
    ]
    r["ANOMALY_FILES"] = len(anom)

    # Owner ruling 2026-09-16: BOX CLASS and FILE METADATA are two mandated
    # fields that the corpus did not carry, and the review found them to be two
    # separate shapes of the same defect: the templates that define the fields
    # omitted one of them, and the records that use the templates omitted both.
    # The two are counted together so they cannot be fixed one at a time and
    # left in this state separately.
    #
    # A format template is identified by shape, not by name: a document that
    # offers a bracketed CONTAINMENT CLASS option list is defining the field,
    # not filing a record. The option list carries a separator, either a slash
    # between choices or the arrow of a range, so a record whose containment
    # class is the single bracketed value [BLANK] is a record and not a
    # template. An archive variant declares itself in its own first heading
    # line, so the exemption is structural rather than a filename list.
    def is_template(body: str) -> bool:
        m = re.search(r"(?m)^\s*CONTAINMENT CLASS:\s*(\[[^\]]*\].*)$", body)
        if not m:
            return False
        value = m.group(1)
        return "/" in value or "\u2192" in value

    def self_declared_archive(body: str) -> bool:
        first = next((l for l in body.split("\n") if l.strip()), "")
        return "ARCHIVE FILE" in first.upper()

    template_docs = []
    for p in files:
        body = read(p)
        if not is_template(body) or self_declared_archive(body):
            continue
        template_docs.append((p, body))
    r["ANOMALY_FORMAT_TEMPLATES"] = len(template_docs)
    # The template field is the option list, not the worked example inside the
    # same document. A test that accepts any BOX CLASS line would pass a file
    # that kept only the example and lost the field definition.
    r["ANOMALY_TEMPLATE_BOX_CLASS_MISSING"] = sum(
        1 for _, body in template_docs if not re.search(r"(?m)^BOX CLASS:\s*\[", body)
    )
    r["ANOMALY_TEMPLATE_FILE_METADATA_MISSING"] = sum(
        1 for _, body in template_docs if not re.search(r"(?m)^FILE CREATED:", body)
    )
    # A filed record is a document that states a CONTAINMENT CLASS value rather
    # than an option list. Both fields are measured on that population so a
    # template can never satisfy the record count.
    record_docs = []
    for p in anom:
        body = read(p)
        m = re.search(r"(?m)^\s*CONTAINMENT CLASS:\s*(\S.*)$", body)
        if not m or is_template(body):
            continue
        record_docs.append((p, body))
    # The 2026-09-16 record sweep closed the field gap on every record that can
    # carry it. Two grounds of exemption remain, and both are declared by the
    # document itself rather than by a filename list:
    #   R1  a document whose own first heading declares it an ARCHIVE FILE is a
    #       snapshot, and a snapshot is evidence of an earlier form.
    #   R2  a record whose own body states that its filed entries must be
    #       redacted cannot carry filing metadata without breaking its own rule.
    # The exempt population is counted and reported. It is never hidden, and it
    # is never a blanket: the gate audit injects the defect into an exempt
    # record after removing the ground for the exemption, and the gate must
    # fire, which proves the exemption is targeted rather than a blind spot.
    def record_exempt(body: str) -> bool:
        first = next((l for l in body.split("\n") if l.strip()), "")
        if "ARCHIVE FILE" in first.upper():
            return True
        return "All public-facing entries for this anomaly" in body

    live_records = [(p, b) for p, b in record_docs if not record_exempt(b)]
    r["ANOMALY_RECORDS_WITH_CONTAINMENT_CLASS"] = len(record_docs)
    r["ANOMALY_RECORDS_METADATA_EXEMPT"] = len(record_docs) - len(live_records)
    r["ANOMALY_RECORD_BOX_CLASS_MISSING"] = sum(
        1 for _, body in live_records if not re.search(r"(?m)^BOX CLASS:", body)
    )
    r["ANOMALY_RECORD_FILE_METADATA_MISSING"] = sum(
        1 for _, body in live_records if not re.search(r"(?m)^FILE CREATED:", body)
    )

    # The second fixed spelling rule, from I-12 of the designation reference:
    # a redacted value is written `[ REDACTED ]` and a redacted name is written
    # `[REDACTED]`. A field whose whole value is the marker is a value by
    # position, so it must carry the spaced form. Writing it unspaced makes a
    # removed value read as a withheld name, which is the confusion the rule
    # exists to prevent.
    _red_val = 0
    for p in texts(include_ops=True):
        _red_val += len(
            re.findall(r"(?m)^\s*[A-Za-z][A-Za-z0-9 /()&.'-]{1,48}:\s*\[REDACTED\]\s*$", read(p))
        )
    r["REDACTED_VALUE_SPACING"] = _red_val

    # R00-03 (Review 00): the Class Reference states its own word count in its
    # intro, the archive wrapper states the live reference's count, and the
    # archive body mirrors the live intro. A figure the archive states must be
    # a figure the script can reproduce, so every stated count is measured
    # against the live edition's actual word count.
    # R00-04 (Review 00 continuation): the archive declarations and flags the
    # corpus carries - Sync Declaration, Archive Standing, Vault Status Note,
    # the reference's Un-written type flag - must appear in the plain-text twin
    # of any edition that carries them. Four archive twins regenerated stale
    # after the declaration pass, so the twin said nothing about the archive's
    # standing while the md edition declared it. The twin resolver mirrors the
    # converter's: mirrored roots for the six collections, siblings beside the
    # source everywhere else.
    r["CORPUS_TWIN_DECLARATION_DRIFT"] = 0
    _markers = ("Sync Declaration", "Archive Standing", "Vault Status Note",
                "Un-written type")
    _paired = {"A.C.T .md Document": "A.C.T .txt Document",
               "ITHYOS md": "ITHYOS txt",
               "Anomaly Modern md": "Anomaly Modern txt",
               "Anomaly Legacy 01 md": "Anomaly Legacy 01 txt",
               "GOI_MD": "GOI_TXT", "TECH_MD": "TECH_TXT"}
    _sibling = ("ACT MAIN STORY", "Working Files", "Technology Working Files",
                "Personnel Records", "ITHYOS Log")
    for _md in DOC.rglob("*.md"):
        if _md.name.lower() == "readme.md":
            continue
        _twin = None
        for _i, _part in enumerate(_md.parts):
            if _part in _paired:
                _rel = _md.relative_to(pathlib.Path(*_md.parts[:_i + 1]))
                _twin = pathlib.Path(*_md.parts[:_i]) / _paired[_part] / _rel.with_suffix(".txt")
                break
            if _part in _sibling:
                _twin = _md.with_suffix(".txt")
                break
        if _twin is None or not _twin.is_file():
            continue
        _m_txt, _t_txt = read(_md), read(_twin)
        for _mk in _markers:
            if _mk in _m_txt and _mk not in _t_txt:
                r["CORPUS_TWIN_DECLARATION_DRIFT"] += 1

    r["REFERENCE_STATED_WORD_COUNT"] = 0
    _ref_live = DOCTRINE / "ACT_Complete_Designation_and_Class_Reference.md"
    _ref_arch = DOCTRINE / "ACT_Complete_Designation_and_Class_Reference_Archive.md"
    _ref_actual = len(read(_ref_live).split())
    for _f in (_ref_live, _ref_arch):
        for _m in re.finditer(r"reference, ([0-9,]+) words", read(_f)):
            if _m.group(1) != f"{_ref_actual:,}":
                r["REFERENCE_STATED_WORD_COUNT"] += 1

    doc_md = [
        p
        for p in DOCTRINE.rglob("*.md")
        if p.is_file() and p.name != "README.md" and "Dossier" not in str(p.parent)
    ]
    r["DOCTRINE_MD_FILES"] = len(doc_md)
    r["DOCTRINE_WITH_CONTENTS"] = sum(1 for p in doc_md if "## Contents" in read(p))

    r["PATCH_SAVER_ENTRIES"] = len(
        re.findall(r"^## Prompt (?:Start|End) Update", read(PATCH), re.M)
    )
    r["PATCH_SAVER_WORDS"] = len(read(PATCH).split())

    # Story gates. The house rules live in
    # _ARCHIVE-OPS/STORY WRITING RULE/Unified-Narrative-Writing-Rules-for-AI-updated.md.
    # RULE 0.10 sets a 1,500-word floor per part. RULE 3.1 requires a chapter to open
    # on action or dialogue. The lockstep gate keeps the manuscript and the chapters
    # agreeing, because editing one without the other is how the drift happened.
    chap_files = sorted(
        f
        for f in (STORY / "Chapters").glob("*.md")
        # A folder README is navigation, not a chapter. Adding Chapters/README.md
        # for GitHub made the lockstep gate count it as a thirteenth chapter and
        # report a failure that was not there.
        if f.is_file() and f.name != "README.md"
    ) if (STORY / "Chapters").is_dir() else []
    # Owner ruling: gate the story twins. An inline converter once regenerated the
    # manuscript twin and left bold markup on ten lines; nothing caught it at the
    # time. A word-count drift between a story .md and its .txt catches a bad
    # regeneration immediately, whether the cause is markup, dropped prose or a
    # partial patch.
    # A FIXED word tolerance is wrong here and was measured to be wrong: at 25
    # words this flagged 16 of 21 story pairs, and at a stripped-markup count it
    # still flagged 16. The story corpus carries systematic prose drift of 40 to
    # 90 words per chapter, pre-existing and not a defect. A relative tolerance
    # reads 0 on that baseline and still fires when a regeneration drops a whole
    # section. NOTE RECORDED FOR THE OWNER: this gate would NOT have caught the
    # markup leak it was commissioned after, because leaving ** in a line adds no
    # words. TXT_BOLD_FILES and TXT_BACKTICK_FILES caught that, and read 0.
    r["STORY_TWIN_WORD_DRIFT"] = 0
    # B2: the 1% prose-loss precedent (R4-15's Chapter-01 sentence) shows a
    # healthy twin sits far below even 2%; 10% allowed a dropped sentence
    # to pass. The repaired corpus re-baselines the gate at 2%. The count is
    # content words on both sides, matching the F-09 detector: the twin strips
    # markup by design, so raw token counts measure markup, not prose drift.
    for f in sorted(STORY.rglob("*.md")):
        if not f.is_file():
            continue
        twin = f.with_suffix(".txt")
        if not twin.is_file():
            continue
        a = len(re.findall(r"[a-z0-9]+",
                           re.sub(r"\]\([^)]*\)", "]", read(f).lower())))
        b = len(re.findall(r"[a-z0-9]+", read(twin).lower()))
        if max(a, b) and abs(a - b) > 0.02 * max(a, b):
            r["STORY_TWIN_WORD_DRIFT"] += 1

    r["STORY_PARTS_UNDER_1500"] = sum(
        1 for f in chap_files if len(read(f).split()) < 1500
    )
    action_open = 0
    for f in chap_files:
        if not f.stem.startswith("Chapter-"):
            continue
        body = [line for line in read(f).split("\n") if line.strip()]
        if len(body) < 2:
            continue
        first = body[1].strip()
        # Dialogue, or a named subject doing something. Irregular past tenses are
        # listed because a regex on \w+ed alone missed "wrote" and "read" and
        # reported two compliant chapters as violations.
        if first.startswith(('"', "“")) or re.match(
            r"^(She|He|Sera|Someone|The order|The clerk|The reviewer)\s+"
            r"(?:\w+ed|wrote|read|said|went|sat|stood|took|put|ran|held|kept|found|left)\b",
            first,
        ):
            action_open += 1
    r["STORY_CHAPTERS_TOTAL"] = sum(
        1 for f in chap_files if f.stem.startswith("Chapter-")
    )
    r["STORY_CHAPTERS_ACTION_OPEN"] = action_open

    ms = sorted(STORY.glob("01-*.md"))
    lockstep = -1
    if ms and chap_files:
        mstext = read(ms[0])
        agree = 0
        for f in chap_files:
            body = [line for line in read(f).split("\n") if line.strip()]
            if len(body) < 2:
                continue
            opener = " ".join(body[1].split())[:60]
            if opener in " ".join(mstext.split()):
                agree += 1
        lockstep = len(chap_files) - agree
    r["STORY_MANUSCRIPT_LOCKSTEP_FAILURES"] = lockstep

    chap_dir = STORY / "Chapters"
    chapters = (
        [p for p in chap_dir.rglob("*.md") if p.is_file()]
        if chap_dir.is_dir()
        else []
    )
    r["STORY_CHAPTER_MD_FILES"] = len(chapters)

    width = 0
    for p in files:
        for line in read(p).split("\n"):
            width = max(width, len(line))
    r["WIDEST_LINE_ANY_FILE"] = width

    # A root folder holding documents with no README gives a newcomer a bare file
    # listing and no orientation. Reported as a count, not a failure, because some
    # folders are legitimately backstage.
    r["ROOT_FOLDERS_WITHOUT_README"] = sum(
        1
        for d in sorted(ROOT.iterdir())
        if d.is_dir()
        and not d.name.startswith((".", "_"))
        and not (d / "README.md").is_file()
        and any(
            f.is_file() and f.suffix in (".md", ".txt") for f in d.rglob("*")
        )
    )

    # Counted here so the figure cannot be quoted from memory. The off-shape
    # count exists because an entry heading without a date and a title can be
    # counted but not ordered or cited, which is the same failure the record
    # registry gate covers for technology records.
    entries = 0
    entries_off_shape = 0
    for line in read(PATCH).split("\n"):
        if line.startswith("## Prompt End Update"):
            entries += 1
            if not PATCH_ENTRY_HEAD.match(line):
                entries_off_shape += 1
    r["PATCH_SAVER_ENTRIES"] = entries
    r["PATCH_SAVER_ENTRIES_OFF_SHAPE"] = entries_off_shape

    # Owner finding B1: TECH_UNPAIRED_TWINS gated the technology tree alone,
    # and Review 3 found the inverse gaps everywhere else - two LEGACY
    # plain-text dossiers with no Markdown edition, a personnel biography with
    # no source edition, and a log dossier whose Markdown edition was missing.
    # The pairing rule is corpus-wide, so the gate is too: every content file
    # in the paired collections must have its structurally paired twin.
    # READMEs are navigation and are exempt. Working files are paired beside
    # the source and are covered by R3-06's own detector, so the working
    # folders are exempt here. Review 00 re-filed the Legacy Log subtree into
    # the Legacy Markdown tree, so the Legacy shelf pairs across the two trees
    # like every other paired shelf.
    r["CORPUS_UNPAIRED_TWINS"] = count_unpaired()

    r["HISTORY_PARENT_IS_SESSION_BASE"] = history_reset()

    for key, value in r.items():
        print(f"{key} {value}")
    bad = r["HISTORY_PARENT_IS_SESSION_BASE"]
    if bad:
        print("REFUSED: local HEAD sits on the session base. Recover before committing.")
        return 1
    return 0


def _git(*args: str) -> str:
    try:
        return subprocess.run(
            ["git", *args],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        ).stdout.strip()
    except OSError:
        return ""


def count_unpaired() -> int:
    """Content files in the paired collections whose twin is missing.

    The twin is read the way `md_to_txt.py` resolves it: a mirrored tree for
    the six collections, siblings beside the source for the story, and, in
    the Legacy plain-text tree's Log subtree, a sibling beside the source.
    """
    bad = 0

    def pair(md_root: pathlib.Path, txt_root: pathlib.Path, skip: tuple = ()) -> None:
        nonlocal bad
        for p in md_root.rglob("*.md"):
            rel = p.relative_to(md_root)
            if any(part in skip for part in rel.parts):
                continue
            if rel.name.lower() == "readme.md":
                continue
            if not (txt_root / rel).with_suffix(".txt").is_file():
                bad += 1
        for p in txt_root.rglob("*.txt"):
            rel = p.relative_to(txt_root)
            if any(part in skip for part in rel.parts):
                continue
            if rel.name.lower() == "readme.txt":
                continue
            if not (md_root / rel).with_suffix(".md").is_file():
                bad += 1

    goi = DOC / "A.C.T GOI Document"
    pair(goi / "GOI_MD", goi / "GOI_TXT")
    pair(DOC / "A.C.T .md Document", DOC / "A.C.T .txt Document",
         skip=("Working Files",))
    pair(DOC / "A.C.T Anomaly Document" / "Anomaly Modern md",
         DOC / "A.C.T Anomaly Document" / "Anomaly Modern txt")
    pair(DOC / "A.C.T Anomaly Document" / "ITHYOS Document" / "ITHYOS md",
         DOC / "A.C.T Anomaly Document" / "ITHYOS Document" / "ITHYOS txt")

    legacy_md = DOC / "A.C.T Anomaly Document" / "Anomaly Legacy 01 md"
    legacy_txt = DOC / "A.C.T Anomaly Document" / "Anomaly Legacy 01 txt"
    # Review 00 re-filed the Legacy Log subtree into the Markdown tree, so the
    # Legacy shelf pairs across the two trees exactly like the Modern one; the
    # old sibling-inside-the-txt-tree pairing is gone with the misfiling.
    for p in legacy_md.rglob("*.md"):
        rel = p.relative_to(legacy_md)
        if rel.name.lower() == "readme.md":
            continue
        if not (legacy_txt / rel).with_suffix(".txt").is_file():
            bad += 1
    for p in legacy_txt.rglob("*.txt"):
        rel = p.relative_to(legacy_txt)
        if rel.name.lower() == "readme.txt":
            continue
        if not (legacy_md / rel).with_suffix(".md").is_file():
            bad += 1

    story = DOC / "ACT MAIN STORY"
    for p in story.rglob("*.md"):
        if p.name.lower() == "readme.md":
            continue
        if not p.with_suffix(".txt").is_file():
            bad += 1
    for p in story.rglob("*.txt"):
        if p.name.lower() == "readme.txt":
            continue
        if not p.with_suffix(".md").is_file():
            bad += 1
    return bad


def history_reset() -> int:
    """1 when a reset has taken local history back to the session base."""
    parent = _git("rev-parse", "HEAD~1")
    if parent != SESSION_BASE:
        return 0
    branch = _git("rev-parse", "--abbrev-ref", "HEAD")
    remote = _git("rev-parse", f"origin/{branch}") if branch else ""
    return 1 if remote and remote != SESSION_BASE else 0


if __name__ == "__main__":
    sys.exit(main())
