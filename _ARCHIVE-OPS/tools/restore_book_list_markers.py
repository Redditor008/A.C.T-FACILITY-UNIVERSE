#!/usr/bin/env python3
"""Restore the list markers a paragraph-balancing pass stripped out of a file.

THE DEFECT

Several passages in the archive were lists in the volume they were compiled
from. A later pass that re-wrapped the prose read a list item whose text
begins with a bold run - "**Recovery Division**: Tasked with ..." - as a
continuation of the item above it, because the marker check could not tell a
bold run from a marker. The item lost its marker and was absorbed into the
item before it. In places the absorbed item was given an em dash instead, so
one list ended up carrying two different markers, and the archive's own
"one list, one marker" rule could no longer see it as a list at all.

WHAT THIS TOOL DOES

It restores the marker each item had in the source volume. The wording is
never changed: the text of every item is taken from the file as it stands and
only the marker in front of it is put back. The items are then re-wrapped to
the file's own width, because a restored marker changes where the line ends.

A list that the tool touches is written entirely with the marker that list
has in the source volume, so that a list repaired here does not end up
carrying two different markers. A list that lost nothing is left alone.

WHAT THIS TOOL DOES NOT TOUCH

  * headings
  * pipe tables
  * prose that was never a list
  * the wording of any item

The source volume is read from a git object, so the tool needs the path of
that object and the path of the file being repaired. The source object is
used for the markers only; the text always comes from the file.

Usage:  python3 restore_book_list_markers.py <source.md> <target.md> [--dry]
"""
from __future__ import annotations

import difflib
import pathlib
import re
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))


MAXC = 118          # the file's own line width
CONT = " "          # the file's own continuation indent for a list item

# The archive writes its lists with a hyphen, an em dash, or a number. The
# em dash is an established form in this corpus, so it is read as a marker
# here: an item that carries one is a list item, not a paragraph.
LIST_RE = re.compile(r"^(\s*)([-*+—]|\d+[.)])\s+(.*)$")
# The same shape, matched line by line. A compiled pattern takes its flags at
# compile time, because finditer takes a position and an end position and no
# flags argument of its own.
LIST_RE_M = re.compile(LIST_RE.pattern, re.M)


def read(path: str) -> str:
    if ":" in path and not pathlib.Path(path).exists():
        out = subprocess.run(["git", "show", path], capture_output=True, text=True)
        if out.returncode != 0:
            raise SystemExit("cannot read %s: %s" % (path, out.stderr.strip()))
        return out.stdout
    return pathlib.Path(path).read_text(encoding="utf-8")


def words_of(text: str):
    """The words of a text, with the character offsets they sit at."""
    return [(m.group(0), m.start(), m.end()) for m in re.finditer(r"\S+", text)]


def item_markers(text: str):
    """The character offsets at which a list item body begins, with its marker."""
    return [(m.start(3), m.group(2)) for m in LIST_RE_M.finditer(text)]


# An inline span that must not be broken across lines. A bold run may hold
# spaces, so the span is masked out before the text is split into words.
ATOMIC = re.compile(r"(`[^`]*`|\*\*[^*]+\*\*|\[[^\]]*\]\([^)]*\))")


def tokenize(text: str) -> list[str]:
    """Split a text into the words it is written with.

    A word is a run of non-space characters, except that a bold run, a code
    span, or a link is one word even when it holds spaces. A word that sits
    against the next one with no space between them - the open bracket of a
    code span, for instance - stays one word, because there is nowhere to
    break it.
    """
    spans = []

    def mask(m):
        spans.append(m.group(0))
        return "\x00%d\x00" % (len(spans) - 1)

    masked = ATOMIC.sub(mask, text)
    words = masked.split()
    out = []
    for w in words:
        out.append(re.sub(r"\x00(\d+)\x00",
                          lambda m: spans[int(m.group(1))], w))
    return out


def wrap_item(marker: str, body: str) -> list[str]:
    """Re-wrap one list item to the file's width, keeping its marker."""
    words = tokenize(body)
    lines = []
    cur = []
    cur_len = 0
    for w in words:
        cand = cur_len + (1 if cur else 0) + len(w)
        if cur and len(marker) + 1 + cand > MAXC:
            lines.append(cur)
            cur = [w]
            cur_len = len(w)
            continue
        cur.append(w)
        cur_len = cand
    if cur:
        lines.append(cur)
    out = []
    for i, group in enumerate(lines):
        text = " ".join(group)
        if i == 0:
            out.append(marker + " " + text)
        else:
            out.append(CONT + text)
    return out


def rebuild(text: str, starts: dict[int, str]):
    """Restore the markers and re-wrap every list that lost one.

    ``starts`` maps the index of a word in the whole-file word stream to the
    marker that word opens an item with.
    """
    lines = text.split("\n")
    out = []
    i = 0
    word_base = 0
    changed = 0
    while i < len(lines):
        if not lines[i].strip():
            out.append(lines[i])
            i += 1
            continue
        j = i
        while j < len(lines) and lines[j].strip():
            j += 1
        block = lines[i:j]
        nwords = sum(len(l.split()) for l in block)
        rebuilt, touched = rebuild_block(block, starts, word_base)
        if touched:
            changed += 1
        out.extend(rebuilt)
        word_base += nwords
        i = j
    return "\n".join(out), changed


def rebuild_block(block: list[str], starts: dict[int, str], base: int):
    """Rebuild one block, restoring the marker of every item in it."""
    # The tokens of the block, with the index each one has in the whole-file
    # word stream.
    lines_tok = []
    gi = base
    for l in block:
        toks = []
        for m in re.finditer(r"\S+", l):
            toks.append((m.group(0), m.start(), m.end(), gi))
            gi += 1
        lines_tok.append(toks)
    if not any(toks for toks in lines_tok):
        return block, False

    # Does this block hold an item that lost its marker? An item lost its
    # marker when the word that opens it is not the body of a marker line.
    lost = False
    for l, toks in zip(block, lines_tok):
        lm = LIST_RE.match(l)
        body_gi = None
        if lm and toks:
            body_gi = toks[1][3] if len(toks) > 1 else None
            if body_gi is None:
                body_gi = None
        for tok in toks:
            if tok[3] in starts and tok[3] != body_gi:
                lost = True
    if not lost:
        return block, False

    pre = []            # lines before the first item, kept as they are
    items = []          # (marker, [tokens])
    cur = None          # (marker, [tokens]) of the item being filled

    def close():
        nonlocal cur
        if cur is not None:
            items.append(cur)
            cur = None

    for l, toks in zip(block, lines_tok):
        if not toks:
            continue
        lm = LIST_RE.match(l)
        if lm and len(toks) > 1 and toks[1][3] not in starts:
            # The line carries a marker whose item the source volume does not
            # know about, or knows under another word. The list keeps the
            # marker it has.
            close()
            cur = [lm.group(2), list(toks[1:])]
            for tok in toks[2:]:
                if tok[3] in starts:
                    close()
                    cur = [starts[tok[3]], [tok]]
                    continue
                cur[1].append(tok)
            continue
        # The marker token of a line is dropped: the marker the source volume
        # gives the item is written in its place.
        start = 1 if lm else 0
        if not lm and cur is None:
            # The line carries no marker and no item has begun. It is prose
            # before the first item of the block and is kept line for line.
            if not any(tok[3] in starts for tok in toks):
                pre.append(l)
                continue
            # The line holds the start of an item in the middle of it. The
            # prose in front of the item stays on its own line.
            first = next(j for j, tok in enumerate(toks) if tok[3] in starts)
            head = l[:toks[first][1]].rstrip()
            if head:
                pre.append(head)
            start = first
        for tok in toks[start:]:
            if tok[3] in starts:
                close()
                cur = [starts[tok[3]], [tok]]
                continue
            if cur is None:
                # Prose that follows the last item of the block. It is kept
                # line for line, because it is not part of any list.
                pre.append(l)
                cur = None
                continue
            cur[1].append(tok)
    close()

    if not items:
        return block, False

    out = list(pre)
    for marker, toks in items:
        body = " ".join(t[0] for t in toks)
        out.extend(wrap_item(marker, body))

    # The wording must not have moved. Compare the words of the block before
    # and after, with the markers taken out, because a marker is not a word.
    # Refuse to write a block whose words changed.
    before = [w for l in block for w in _words_without_marker(l)]
    after = [w for l in out for w in _words_without_marker(l)]
    if before != after:
        detail = []
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(
                None, before, after, autojunk=False).get_opcodes():
            if tag != "equal":
                detail.append("%s %r -> %r" % (tag, before[i1:i2][:6], after[j1:j2][:6]))
        raise AssertionError("wording changed in block %r: %s"
                             % (block[0][:60], "; ".join(detail[:4])))
    return out, True


def _words_without_marker(line: str):
    """The words of a line, with a list marker taken out."""
    m = LIST_RE.match(line)
    body = m.group(3) if m else line
    return body.split()


def main(argv: list[str]) -> int:
    dry = "--dry" in argv
    args = [a for a in argv if a != "--dry"]
    if len(args) != 2:
        raise SystemExit(__doc__)
    src = read(args[0])
    target = pathlib.Path(args[1])
    text = target.read_text(encoding="utf-8")

    src_words = words_of(src)
    dst_words = words_of(text)

    # The words that open an item in the source volume.
    src_item_starts = {}
    for off, marker in item_markers(src):
        for idx, (w, s, e) in enumerate(src_words):
            if s == off:
                src_item_starts[idx] = marker
                break

    # Align the two word streams.
    sm = difflib.SequenceMatcher(
        None, [w for w, _, _ in src_words], [w for w, _, _ in dst_words], autojunk=False)
    u2c = {}
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                u2c[i1 + k] = j1 + k
    starts = {}
    for idx, marker in src_item_starts.items():
        cj = u2c.get(idx)
        if cj is not None:
            starts[cj] = marker

    new, changed = rebuild(text, starts)
    if not dry and new != text:
        target.write_text(new, encoding="utf-8")
    print("%s: %d block(s) rebuilt, %d item(s) marked%s"
          % (target.name, changed, len(starts), " (dry run)" if dry else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
