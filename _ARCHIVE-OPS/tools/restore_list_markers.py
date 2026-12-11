#!/usr/bin/env python3
"""Restore the list markers a re-wrapping pass stripped out of the corpus.

THE DEFECT

Several passages in the archive were lists in the volume they were compiled
from. A later pass that re-wrapped the prose read a list item whose text
begins with a bold run - "**Recovery Division**: Tasked with ..." - as a
continuation of the item above it, because the marker check could not tell a
bold run from a marker. The item lost its marker and was absorbed into the
item before it. In places the absorbed item was given an em dash instead, so
one list ended up carrying two different markers, and the archive's own
"one list, one marker" rule could no longer see it as a list at all.

This tool does for the corpus what restore_book_list_markers.py did for the
History BOOK: it puts the marker back.

WHAT THIS TOOL DOES

It reads the source volume from a git object, aligns its word stream with the
word stream of the file being repaired, and asks, for every item the source
volume carried, whether the current edition still opens that item with a
marker. An item that is not opened with a marker has lost one, and the marker
the source volume gave it is put back.

A list that this tool touches is written entirely with the marker that list
has in the source volume, so that a list repaired here does not end up
carrying two different markers. The source volume is the authority for the
form of a list: it is the volume the archive was compiled from, and it is
where the marker of every item is recorded. The marker is taken from the
source line verbatim, indent and spacing included, so that a list written
"- ", "*   " or "1.  " in the source volume is written the same way here.

The wording is never changed. The text of every item is taken from the file
as it stands and only the marker in front of it is put back. An item whose
text was split across lines by the damage is rejoined and re-wrapped to the
house limit, because a restored marker changes where the line ends.

A marker word that sits at the end of an item, where the item that follows
begins, is the displaced marker of that next item. It is dropped, so that the
list carries one marker and not two.

WHAT THIS TOOL DOES NOT TOUCH

  * headings
  * pipe tables
  * fenced code blocks
  * prose that was never a list
  * the wording of any item
  * a list that lost nothing

THE SOURCE VOLUME IS READ FROM GIT

The source volume is read from a git object, so the tool needs the path of
that object and the path of the file being repaired. The source object is used
for the markers only; the text always comes from the file.

Usage:
    python3 restore_list_markers.py <source-ref> <file.md> [more.md ...]
    python3 restore_list_markers.py <source-ref> <file.md> ... --dry
"""
from __future__ import annotations

import collections
import difflib
import pathlib
import re
import subprocess
import sys

# The house line limit for a live prose line.
MAXC = 118
# The house word limit for a live prose line.
MAXW = 14

# A marker token on its own: the hyphen bullet, an asterisk bullet, a plus
# bullet, an em dash, an en dash, or a number.
MARKER_TOKEN = re.compile(r"^(?:[-*+—–]|\d+[.)])$")
# The prefix of a line that opens an item: the indent, the marker, and the
# space that follows it.
ITEM_PREFIX = re.compile(r"^([ \t]*)((?:[-*+—–]|\d+[.)])([ \t]+))")
# The prefix of a line that opens a nested item. A nested item in this
# archive is written with an asterisk or a number; a hyphen, an em dash or
# an en dash at an indent is a re-wrapping artefact that leaves a marker at
# the start of a continuation line, and is not an item.
NESTED_PREFIX = re.compile(r"^([ \t]+)((?:[*+]|\d+[.)])([ \t]+))")
# An inline span that must not be broken across lines.
ATOMIC = re.compile(r"(`[^`]*`|\*\*[^*]+\*\*|\[[^\]]*\]\([^)]*\))")


def marker_kind(marker: str) -> str:
    """The kind of a marker, so that "1." and "2." count as one kind."""
    if marker in ("-", "*", "+", "\u2014", "\u2013"):
        return marker
    if re.match(r"^\d+[.)]$", marker):
        return "number"
    return marker


# --------------------------------------------------------------------- read


def git(*args: str) -> str:
    out = subprocess.run(["git", *args], capture_output=True, text=True,
                         errors="replace")
    return out.stdout


def source_paths(ref: str) -> dict[str, list[str]]:
    by_name: dict[str, list[str]] = collections.defaultdict(list)
    for line in git("ls-tree", "-r", "--name-only", ref).split("\n"):
        if line.strip():
            by_name[pathlib.PurePosixPath(line).name].append(line)
    return by_name


def find_source(ref: str, current: pathlib.Path, by_name) -> str | None:
    """The path the file being repaired had in the source volume.

    The source volume is matched on the path below the top-level folder,
    because the top-level folder was renamed on the way to the source volume
    and the rest of the path was not. A file whose name is not unique in the
    source volume is matched on that path instead, so that a README is never
    matched against another README.
    """
    names = by_name.get(current.name, [])
    if not names:
        return None
    if len(names) == 1:
        return names[0]
    # The name is not unique in the source volume. The path below the
    # top-level folder says which of them it was.
    parts = current.as_posix().split("/")
    tail = "/".join(parts[1:]) if len(parts) > 1 else current.name
    same = [n for n in names if n.endswith("/" + tail)]
    if len(same) == 1:
        return same[0]
    if not same:
        return None
    # The path is not unique either. The file's own history says which of
    # them it was.
    for sha in git("log", "--follow", "--format=%H", "--", str(current)).split():
        tree = set(git("ls-tree", "-r", "--name-only", sha).split("\n"))
        for n in same:
            if n in tree:
                return n
    return None


# ----------------------------------------------------------------- tokenize


def tokenize(text: str):
    """Split a file into marker tokens and words.

    A line that opens an item gives its prefix - the indent, the marker, and
    the space after it - as one marker token. The rest of the line is words.
    Every other line is words only. Every word keeps the span of characters
    it sits at, so that a line that has to be cut in two can be cut in the
    right place.
    """
    toks: list[dict] = []
    wi = 0
    for n, line in enumerate(text.split("\n")):
        m = ITEM_PREFIX.match(line)
        if m and m.group(1):
            m = NESTED_PREFIX.match(line)
        rest = line
        offset = 0
        if m:
            toks.append({"kind": "mark", "line": n, "text": m.group(1) + m.group(2),
                         "marker": m.group(2).strip(), "widx": None})
            rest = line[m.end():]
            offset = m.end()
        for w in re.finditer(r"\S+", rest):
            toks.append({"kind": "word", "line": n, "text": w.group(0), "widx": wi,
                         "at": offset + w.start(), "to": offset + w.end()})
            wi += 1
    return toks, wi


def block_spans(lines: list[str]) -> list[tuple[int, int]]:
    """The line spans of the blocks of a file: a run of lines with no blank."""
    out = []
    i = 0
    while i < len(lines):
        if not lines[i].strip():
            i += 1
            continue
        j = i
        while j < len(lines) and lines[j].strip():
            j += 1
        out.append((i, j))
        i = j
    return out


def items_of(toks: list[dict], blocks: list[tuple[int, int]]):
    """The list items of a file.

    Each item is the word index it opens at, the prefix that opens it, the
    marker it carries, and the line span of the block it belongs to.
    """
    line_block = {}
    for bi, (a, b) in enumerate(blocks):
        for ln in range(a, b):
            line_block[ln] = bi
    items = []
    pending = None
    for t in toks:
        if t["kind"] == "mark":
            pending = t
            continue
        if pending is None:
            continue
        items.append({"start": t["widx"], "prefix": pending["text"],
                      "marker": pending["marker"], "line": t["line"],
                      "block": line_block.get(t["line"], -1)})
        pending = None
    return items, line_block


# ------------------------------------------------------------------- align


def align(src_words, cur_words):
    sm = difflib.SequenceMatcher(None, [w["text"] for w in src_words],
                                 [w["text"] for w in cur_words], autojunk=False)
    u2c, c2u = {}, {}
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                u2c[i1 + k] = j1 + k
                c2u[j1 + k] = i1 + k
    return u2c, c2u


# -------------------------------------------------------------------- wrap


def atoms(text: str) -> list[str]:
    """Split text into the pieces that must not be broken apart."""
    spans: list[str] = []

    def mask(m: re.Match) -> str:
        spans.append(m.group(0))
        return "\x00%d\x00" % (len(spans) - 1)

    out = []
    for w in ATOMIC.sub(mask, text).split():
        out.append(re.sub(r"\x00(\d+)\x00", lambda m: spans[int(m.group(1))], w))
    return out


# A word that would open a line with a marker is a marker that Markdown
# would read as a bullet, so a line is never broken in front of one.
LINE_OPENER = re.compile(r"^(?:[-*+—–]|\d+[.)]\s)")


def wrap_item(prefix: str, cont: str, body: str) -> list[str]:
    """Lay one item out in the house width. The first line carries the marker."""
    lines: list[list[str]] = []
    cur: list[str] = []
    cur_text = ""
    for w in atoms(body):
        cand = (cur_text + " " + w) if cur else w
        if cur and (len(prefix + cand) > MAXC or len(cont + cand) > MAXC
                    or len(cand.split()) > MAXW):
            if LINE_OPENER.match(w) and len(cur) > 1:
                # The line is broken one word earlier, so that the word
                # which opens with a marker is not left at the head of the
                # next line.
                moved = cur.pop()
                lines.append(cur)
                cur = [moved, w]
                cur_text = moved + " " + w
                continue
            lines.append(cur)
            cur = [w]
            cur_text = w
            continue
        cur.append(w)
        cur_text = cand
    if cur:
        lines.append(cur)
    out = []
    for i, group in enumerate(lines):
        head = prefix if i == 0 else cont
        for part in split_wide_bold(head, group):
            out.append(part)
    return out


BOLD_SPAN = re.compile(r"^(\*\*(.+)\*\*)(.*)$", re.S)


def split_wide_bold(head: str, group: list[str]) -> list[str]:
    """Lay one group out, breaking an over-wide bold run across lines.

    A bold run is indivisible, so a run that is wider than the house limit
    cannot be fitted on one line. It may still be broken across lines: the
    markers stay at the ends of the run. The wording is untouched, because
    the words of the run and the words of the broken run are the same words.
    """
    text = " ".join(group)
    if len(head + text) <= MAXC:
        return [head + text]
    for j, atom in enumerate(group):
        lead = " ".join(group[:j])
        first = MAXC - len(head) - (len(lead) + 1 if lead else 0)
        rest = MAXC - len("  ")
        pieces = split_bold_atom(atom, first, rest)
        if not pieces:
            continue
        out = [head + " ".join(group[:j] + [pieces[0]])]
        for piece in pieces[1:-1]:
            out.append("  " + piece)
        out.append("  " + pieces[-1] + " " + " ".join(group[j + 1:]))
        return [r.rstrip() for r in out]
    return [head + text]


def split_bold_atom(atom: str, first_width: int, rest_width: int) -> list[str] | None:
    """Break one over-wide bold run into the pieces it is written as.

    The first piece has to fit on the line the run is written on, with the
    words that come before it; the other pieces have the width of a
    continuation line.
    """
    m = BOLD_SPAN.match(atom)
    if not m:
        return None
    words = m.group(2).split()
    if len(words) < 2:
        return None
    chunks: list[list[str]] = []
    cur: list[str] = []
    for w in words:
        trial = cur + [w]
        reserve = 4 if not chunks else 2
        width = first_width if not chunks else rest_width
        if cur and (len(trial) > MAXW or len(" ".join(trial)) + reserve > width):
            chunks.append(cur)
            cur = [w]
        else:
            cur = trial
    if cur:
        chunks.append(cur)
    if len(chunks) < 2:
        return None
    out = []
    for i, chunk in enumerate(chunks):
        piece = " ".join(chunk)
        if i == 0:
            piece = "**" + piece
        if i == len(chunks) - 1:
            piece = piece + "**"
        width = first_width if i == 0 else rest_width
        if len(piece.split()) > MAXW or len(piece) > width:
            return None
        out.append(piece)
    out[-1] = out[-1] + m.group(3)
    return out


# ----------------------------------------------------------- file measures


def continuation_indent(lines: list[str], blocks, skip: set[int]) -> str:
    """The hanging indent the file uses under a list item.

    The measure is taken from every item the file writes, because the
    archive writes its continuation lines at one indent throughout a file.
    A file that writes no list item at all falls back on the house rule of
    two spaces.
    """
    counts: collections.Counter = collections.Counter()
    for bi, (a, b) in enumerate(blocks):
        for i in range(a, b):
            m = re.match(r"^([ \t]*)(?:[-*+—–]|\d+[.)])[ \t]+", lines[i])
            if not m:
                continue
            base = len(m.group(1))
            j = i + 1
            while j < b:
                nxt = lines[j]
                if (not nxt.strip() or nxt[:1] not in (" ", "\t")
                        or re.match(r"^[ \t]*(?:[-*+—–]|\d+[.)])[ \t]+", nxt)
                        or re.match(r"^[ \t]*#", nxt)):
                    break
                counts[len(nxt) - len(nxt.lstrip()) - base] += 1
                j += 1
    if not counts:
        return "  "
    return " " * counts.most_common(1)[0][0]


# ----------------------------------------------------------------- rebuild


def repair(text: str, src_text: str):
    """Put the lost markers back. Returns (new_text, report)."""
    lines = text.split("\n")
    cur_toks, ncur = tokenize(text)
    src_toks, nsrc = tokenize(src_text)
    cur_words = [t for t in cur_toks if t["kind"] == "word"]
    src_words = [t for t in src_toks if t["kind"] == "word"]
    u2c, c2u = align(src_words, cur_words)

    cur_blocks = block_spans(lines)
    src_blocks = block_spans(src_text.split("\n"))
    cur_items, cur_line_block = items_of(cur_toks, cur_blocks)
    src_items, _ = items_of(src_toks, src_blocks)

    # The source item each source word belongs to. An item is the line it
    # opens and the lines that continue it, so that the prose that follows a
    # list is not read as part of the last item of that list.
    src_ranges = source_ranges(src_text, src_blocks, src_items, src_words, nsrc)
    owner: dict[int, int] = {}
    for n, (lo, hi) in src_ranges.items():
        for wi in range(lo, hi):
            owner[wi] = n

    # The current items that still open with a marker.
    cur_open = {it["start"] for it in cur_items}

    # A source item has lost its marker when the word that opens it is still
    # in the file but no longer opens an item. An item whose text the file
    # has rewritten is left alone: the marker cannot be put back on text
    # that is no longer there.
    #
    # The source item is assigned to the block that holds most of its words,
    # not to the block that holds its first word, because the first word of
    # an absorbed item sits on the line of the item that swallowed it.
    src_item_block: dict[int, int] = {}
    for n, it in enumerate(src_items):
        lo, hi = src_ranges.get(n, (it["start"], it["start"] + 1))
        votes: collections.Counter = collections.Counter()
        for wi in range(lo, hi):
            cj = u2c.get(wi)
            if cj is None:
                continue
            bi = cur_line_block.get(cur_words[cj]["line"], -1)
            if bi >= 0:
                votes[bi] += 1
        if votes:
            src_item_block[n] = votes.most_common(1)[0][0]

    lost_by_block: dict[int, list[int]] = collections.defaultdict(list)
    for n, it in enumerate(src_items):
        # Only a line the source volume opens with a real list marker can be
        # a lost list item. A line the source volume opens with an em dash
        # or an en dash is a sentence a wrap put a dash at the front of, not
        # an item, and Markdown reads no list into it.
        mk = it["marker"]
        if mk not in ("-", "*", "+") and not re.match(r"^\d+[.)]$", mk):
            continue
        cj = u2c.get(it["start"])
        if cj is None or cj in cur_open:
            continue
        lo, hi = src_ranges.get(n, (it["start"], it["start"] + 1))
        total = hi - lo
        found = sum(1 for wi in range(lo, hi) if wi in u2c)
        if total and found / total < 0.50:
            continue
        bi = src_item_block.get(n, -1)
        if bi >= 0:
            lost_by_block[bi].append(n)

    report = {"blocks": 0, "items": 0, "restored": 0, "dropped": 0, "renamed": 0,
              "skipped": []}
    if not lost_by_block:
        return text, report

    cont = continuation_indent(lines, cur_blocks, set(lost_by_block))
    report["cont"] = cont

    # The items of the source volume that the repair touches are worked out
    # for each block of the file on its own, because the damage sometimes
    # merges two lists of the source volume into one block.
    src_block_of_item = {n: it["block"] for n, it in enumerate(src_items)}

    # The marker each list of the source volume is written with. A list the
    # source volume writes with one marker keeps that marker; a list it
    # writes with more than one is written with the hyphen bullet, which is
    # the archive's dominant list marker and the only one Markdown reads.
    src_form = source_forms(src_text, src_blocks, src_items)

    # The blocks that carry a table row or sit inside a fenced code block
    # are not lists, and this tool does not touch them.
    fenced: set[int] = set()
    inside = False
    for n, line in enumerate(lines):
        if line.strip().startswith("```"):
            inside = not inside
            fenced.add(n)
            continue
        if inside:
            fenced.add(n)
    table_blocks = set()
    for bi, (a, b) in enumerate(cur_blocks):
        if any(lines[n].lstrip().startswith("|") for n in range(a, b)):
            table_blocks.add(bi)
        if any(n in fenced for n in range(a, b)):
            table_blocks.add(bi)

    # A block is only repaired when the source volume still answers for it.
    # The test is made block by block, because a file can be rewritten in
    # one part and left alone in another, and the part that was rewritten
    # carries words the source volume has no answer for.
    #
    # The measure is the share of the block's words that the source volume
    # also carries, with the corpus-wide hyphen-to-em-dash promotion set
    # aside: a dash the promotion wrote where the source has a hyphen is
    # not a rewrite. A block that still carries four fifths of the source
    # volume's words is the source volume's block, however a later pass
    # rewrapped it, and its markers may be put back. A block below that
    # share - the rewritten crosswalk lists, the technology index, the
    # register roadmaps - is left alone, because putting markers back into
    # a block whose wording a later pass replaced would guess. Words the
    # block holds that belong to source items living in another block are
    # counted apart, and almost none of them are tolerated.
    dash_word = re.compile(r"^[-\u2014\u2013]+$")
    block_sound: dict[int, bool] = {}
    for bi, (a, b) in enumerate(cur_blocks):
        block_words = [w for w in cur_words if a <= w["line"] < b]
        if not block_words:
            continue
        same = 0
        foreign = 0
        eligible = 0
        answered = 0
        for w in block_words:
            su = c2u.get(w["widx"])
            if su is None:
                continue
            same += 1
            n_owner = owner.get(su)
            if n_owner is None:
                continue
            eligible += 1
            if src_item_block.get(n_owner) == bi:
                answered += 1
            else:
                foreign += 1
        sound = same / len(block_words) >= 0.80 and foreign / len(block_words) <= 0.05
        if sound and eligible and answered / eligible < 0.60:
            sound = False
        block_sound[bi] = sound

    out_lines: list[str] = []
    bi = 0
    i = 0
    while i < len(lines):
        if not lines[i].strip():
            out_lines.append(lines[i])
            i += 1
            continue
        j = i
        while j < len(lines) and lines[j].strip():
            j += 1
        block_line = lines[i:j]
        if bi not in lost_by_block or bi in table_blocks or not block_sound.get(bi, False):
            if bi in lost_by_block and bi not in table_blocks and not block_sound.get(bi, False):
                report["skipped"].append((bi, i + 1, "the source volume answers for too little of this block"))
            out_lines.extend(block_line)
        else:
            new_block, stats = rebuild_block(
                block_line, i, cur_words, c2u, u2c, src_items, owner,
                src_ranges, src_form, cont)
            if stats.get("conflict"):
                report["skipped"].append((bi, i + 1, stats["conflict"]))
                out_lines.extend(block_line)
            else:
                out_lines.extend(new_block)
                report["blocks"] += 1
                report["items"] += stats["items"]
                report["restored"] += stats["restored"]
                report["dropped"] += stats["dropped"]
                report["renamed"] += stats.get("renamed", 0)
                for d in stats.get("drops", []):
                    report.setdefault("drop_words", []).append(d)
        bi += 1
        i = j

    new_text = "\n".join(out_lines)

    # The wording must not have moved. Compare the words of the file before
    # and after, with the markers taken out, because a marker is not a word.
    # The only words that may go are the marker words the damage displaced.
    before = plain_words(text)
    after = plain_words(new_text)
    if before != after:
        sm = difflib.SequenceMatcher(None, before, after, autojunk=False)
        gone = []
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == "equal":
                continue
            gone.extend(before[i1:i2])
            gone.extend(after[j1:j2])
        if not all(MARKER_TOKEN.match(w) for w in gone):
            raise AssertionError("wording changed: %r"
                                 % ([(t, before[i1:i2][:4], after[j1:j2][:4])
                                     for t, i1, i2, j1, j2 in sm.get_opcodes()
                                     if t != "equal"][:3],))
        report["dropped"] = len(gone)
    return new_text, report


def plain_words(text: str) -> list[str]:
    """The words of a file with the markers taken out.

    A marker is not a word, so the marker of a line is left out of the
    comparison. A line that opens with a marker of any kind, indented or
    not, is compared without it, so that a marker that moves from an em dash
    to a hyphen is not read as a change of wording.
    """
    out: list[str] = []
    for line in text.split("\n"):
        m = ITEM_PREFIX.match(line)
        rest = line[m.end():] if m else line
        out.extend(w.group(0) for w in re.finditer(r"\S+", rest))
    return out


def source_ranges(src_text: str, src_blocks, src_items, src_words, nsrc):
    """The words each item of the source volume carries.

    An item is the line it opens and the lines that continue it, so that the
    prose that follows a list is not read as part of the last item of that
    list.
    """
    lines = src_text.split("\n")
    first_word = {}
    for w in src_words:
        first_word.setdefault(w["line"], w["widx"])
    block_end = {}
    for bi, (a, b) in enumerate(src_blocks):
        idx = [w["widx"] for w in src_words if a <= w["line"] < b]
        block_end[bi] = (idx[-1] + 1) if idx else 0
    ranges = {}
    for n, it in enumerate(src_items):
        last = it["line"]
        while (last + 1 < len(lines) and lines[last + 1].strip()
               and lines[last + 1][:1] in (" ", "\t")):
            last += 1
        stop = first_word.get(last + 1, nsrc)
        stop = min(stop, block_end.get(it["block"], nsrc))
        ranges[n] = (it["start"], max(stop, it["start"] + 1))
    return ranges


def source_forms(src_text: str, src_blocks, src_items) -> dict[int, str]:
    """The marker kind each list of the source volume is written with.

    The kind is keyed by the index of the first item of the list. A list the
    source volume writes with one marker keeps that marker; a list it writes
    with more than one is written with the hyphen bullet.
    """
    lines = src_text.split("\n")
    # The line each source item opens at.
    line_of = {}
    for n, it in enumerate(src_items):
        line_of.setdefault(it["line"], n)
    forms: dict[int, str] = {}
    for a, b in src_blocks:
        group: list[int] = []
        for ln in range(a, b):
            if ln in line_of:
                if group:
                    give(forms, group, src_items)
                group = [line_of[ln]]
            elif group and lines[ln][:1] not in (" ", "\t"):
                # A line of prose between two items ends the list.
                give(forms, group, src_items)
                group = []
        if group:
            give(forms, group, src_items)
    return forms


def give(forms: dict[int, str], group: list[int], src_items) -> None:
    """Record the marker kind of one list, for every item in it."""
    kind = list_form(group, src_items)
    for n in group:
        forms[n] = kind


def list_form(group: list[int], src_items) -> str:
    """The marker kind of one list of the source volume."""
    kinds = {marker_kind(src_items[n]["marker"]) for n in group}
    if len(kinds) == 1:
        return kinds.pop()
    return "-"


def rebuild_block(block_lines, block_start, cur_words, c2u, u2c, src_items,
                  owner, src_ranges, src_form, cont):
    """Rebuild one block, putting back the markers the items lost.

    The block is cut into items at two kinds of boundary: a line that opens
    with a marker, and the first word of a source item that is still in the
    file but no longer opens an item. A segment that opens with a marker
    keeps that marker, unless the source volume writes that list with
    another one; a segment that opens with no marker is given the marker the
    source volume gave it.

    A marker that the file already carries is never taken away. That is the
    one rule the repair must not break, because a line that opens with a
    marker is an item whoever the source volume says it is.
    """
    block_words = []
    for w in cur_words:
        if not (block_start <= w["line"] < block_start + len(block_lines)):
            continue
        su = c2u.get(w["widx"])
        block_words.append({"text": w["text"], "line": w["line"], "widx": w["widx"],
                            "at": w["at"], "to": w["to"],
                            "inserted": su is None})
    if not block_words:
        return block_lines, {"items": 0, "restored": 0, "dropped": 0, "renamed": 0}

    # The items the file still writes: the line that opens with a marker, and
    # the prefix that opens it.
    cur_prefix: dict[int, tuple[str, str]] = {}
    for idx, line in enumerate(block_lines):
        m = ITEM_PREFIX.match(line)
        if not m:
            continue
        first = next((w for w in block_words if w["line"] == block_start + idx), None)
        if first is not None:
            cur_prefix[first["widx"]] = (m.group(1) + m.group(2), m.group(2).strip())

    # The source items whose opening word is still in this block but no
    # longer opens an item: those are the items that lost their marker.
    lost_start: dict[int, int] = {}
    for n, it in enumerate(src_items):
        cj = u2c.get(it["start"])
        if cj is None or cj in cur_prefix:
            continue
        w = cur_words[cj]
        if block_start <= w["line"] < block_start + len(block_lines):
            lost_start[cj] = n

    # Cut the block into segments at those boundaries.
    index_of = {w["widx"]: k for k, w in enumerate(block_words)}
    starts = sorted(set(cur_prefix) | set(lost_start))
    places = [index_of[s0] for s0 in starts]

    # How far each item reaches. The item is the words that answer for the
    # source item it carries, and the rest of the line they sit on, so that
    # the prose that follows a list is not swallowed by the last item of it.
    extents: list[int] = []
    owners_found: list[int | None] = []
    for k, at in enumerate(places):
        limit = places[k + 1] if k + 1 < len(places) else len(block_words)
        src_n = lost_start.get(block_words[at]["widx"])
        stop = limit
        last_mapped = -1
        for j in range(at, limit):
            su = c2u.get(block_words[j]["widx"])
            n_owner = owner.get(su) if su is not None else None
            if n_owner is None:
                continue
            if src_n is None:
                src_n = n_owner
            if n_owner == src_n:
                last_mapped = j
            elif src_n is not None and last_mapped >= 0:
                stop = j
                break
        if src_n is not None and last_mapped >= 0:
            lo, hi = src_ranges.get(src_n, (0, 0))
            ln = block_words[last_mapped]["line"]
            while stop > last_mapped + 1 and block_words[stop - 1]["line"] == ln:
                stop -= 1
            stop = last_mapped + 1
            while stop < limit and block_words[stop]["line"] == ln:
                stop += 1
        extents.append(stop)
        owners_found.append(src_n)

    # Cut the block into the segments those extents describe.
    seg_index = {at: k for k, at in enumerate(places)}
    edges: list[list] = []
    cursor = 0
    for k, at in enumerate(places):
        if at > cursor:
            edges.append(["prose", cursor, at])
        edges.append(["item", at, extents[k]])
        cursor = extents[k]
    if cursor < len(block_words):
        edges.append(["prose", cursor, len(block_words)])
    segments: list[dict] = []
    for kind, at, stop in edges:
        seg = {"kind": kind, "words": block_words[at:stop]}
        if kind == "item":
            seg["start"] = block_words[at]["widx"]
            seg["src"] = owners_found[seg_index[at]]
        segments.append(seg)

    # The source item each segment carries. A segment that opens with a
    # marker is matched by the words it holds; a segment that lost its
    # marker is matched by the source item it came from.
    # The items the block carries now. The repair may add items and may
    # change the marker of an item, but it may never lose one: a line that
    # opens with a marker is an item whoever the source volume says it is.
    before = sum(1 for l in block_lines if ITEM_PREFIX.match(l))

    out: list[str] = []
    restored = 0
    renamed = 0
    dropped = 0
    items = 0
    report_drops: list = []
    for seg in segments:
        if seg["kind"] == "prose":
            out.extend(prose_lines(seg["words"], block_lines, block_start))
            continue
        words = seg["words"]
        src_n = seg.get("src")
        if src_n is None:
            owners = collections.Counter()
            for w in words:
                su = c2u.get(w["widx"])
                if su is None:
                    continue
                n_owner = owner.get(su)
                if n_owner is not None:
                    owners[n_owner] += 1
            if owners:
                src_n = owners.most_common(1)[0][0]
        # A marker word at the end of an item is the displaced marker of the
        # item that follows. It is dropped, so that the list carries one
        # marker and not two.
        words = list(words)
        while words and words[-1]["inserted"] and MARKER_TOKEN.match(words[-1]["text"]):
            report_drops.append((words[-1]["line"], words[-1]["text"],
                                 " ".join(w["text"] for w in words)[:70]))
            words.pop()
            dropped += 1
        body = " ".join(w["text"] for w in words)
        cur = cur_prefix.get(seg["start"])
        if src_n is None:
            # Nothing in the source volume answers for this item, so it is
            # left exactly as the file writes it.
            out.extend(wrap_item(cur[0] if cur else "  ", cont, body))
            items += 1
            continue
        want = src_form.get(src_n)
        src_prefix = src_items[src_n]["prefix"]
        if cur is None:
            prefix = src_prefix
            restored += 1
        elif want is not None and marker_kind(cur[1]) != want:
            prefix = prefix_for(want, src_prefix)
            renamed += 1
        else:
            prefix = cur[0]
        out.extend(wrap_item(prefix, cont, body))
        items += 1
    after = sum(1 for l in out if ITEM_PREFIX.match(l))
    if after < before:
        return block_lines, {"conflict": "an item would be lost"}

    return out, {"items": items, "restored": restored, "dropped": dropped,
                 "renamed": renamed, "drops": report_drops}


def prefix_for(kind: str, src_prefix: str) -> str:
    """The prefix that writes a list in the given marker kind.

    The spacing of the source volume is kept where the kind is the same, so
    that a list the source volume writes "*   " is written "*   " here. A
    marker kind the source volume does not use is written with the house
    hyphen bullet and a single space.
    """
    if marker_kind(src_prefix.strip()) == kind:
        return src_prefix
    if kind == "number":
        return src_prefix
    return kind + " "


def prose_lines(run, block_lines, block_start):
    """The lines of a run of prose, cut where an item takes over."""
    by_line: dict[int, list[dict]] = collections.defaultdict(list)
    for w in run:
        by_line[w["line"]].append(w)
    out = []
    for ln in sorted(by_line):
        ws = by_line[ln]
        line = block_lines[ln - block_start]
        out.append(line[ws[0]["at"]:ws[-1]["to"]])
    return out


# -------------------------------------------------------------------- main


def main(argv: list[str]) -> int:
    dry = "--dry" in argv
    args = [a for a in argv if a != "--dry"]
    listed: list[str] = []
    if "--from-list" in args:
        at = args.index("--from-list")
        listed = [l for l in pathlib.Path(args[at + 1]).read_text(encoding="utf-8").split("\n") if l.strip()]
        del args[at:at + 2]
    if len(args) < 2 and not listed:
        raise SystemExit(__doc__)
    ref = args[0] if args else "a17dfd0"
    names = args[1:] + listed
    by_name = source_paths(ref)
    total = {"blocks": 0, "items": 0, "restored": 0, "dropped": 0, "renamed": 0}
    DROPS: list = []
    for name in names:
        path = pathlib.Path(name)
        sp = find_source(ref, path, by_name)
        if sp is None:
            print("%s: no source volume path" % name)
            continue
        src_text = git("show", "%s:%s" % (ref, sp))
        text = path.read_text(encoding="utf-8", errors="replace")
        new_text, report = repair(text, src_text)
        if new_text != text and not dry:
            path.write_text(new_text, encoding="utf-8")
        for k in total:
            total[k] += report[k]
        if report.get("drop_words"):
            DROPS.append((path.name, report["drop_words"]))
        print("%-72s blocks=%-3d items=%-4d restored=%-4d dropped=%-3d cont=%r%s"
              % (path.name[:72], report["blocks"], report["items"],
                 report["restored"], report["dropped"], report.get("cont", "?"),
                 ("  SKIPPED %s" % report["skipped"]) if report["skipped"] else ""))
    print("\ntotal: %d block(s), %d item(s), %d restored, %d renamed, %d marker word(s) dropped"
          % (total["blocks"], total["items"], total["restored"], total["renamed"],
             total["dropped"]))
    for name, drops in DROPS:
        for ln, word, near in drops:
            print("   dropped %r at %s:%d   item ends: %s" % (word, name, ln + 1, near))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
