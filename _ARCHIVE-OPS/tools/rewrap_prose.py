#!/usr/bin/env python3
"""Structure-aware re-wrap of live doctrine prose to the house limit.

The house limit for a live prose line is BOTH of:

  * at most 14 words, and
  * at most 118 characters.

Word count is a whitespace split, the same measure the rest of the archive
tooling uses (corpus_numbers.py counts record length with ``len(body.split())``).
Attached markup does not change the count: ``**Government`` is one word, and
``**10% of the wider government structure**`` is six.

WHAT THIS TOOL DOES

It re-wraps a paragraph: a run of consecutive prose lines is joined and
re-emitted as a new run of lines that satisfies the limit. THE WORDING IS NEVER
CHANGED. Only line breaks move. The tool compares the atom sequence of every
block before and after and refuses to write the file if any atom changed.

WHAT THIS TOOL DOES NOT TOUCH

  * fenced code blocks
  * pipe tables (a table row is a record, not prose)
  * headings
  * horizontal rules
  * list markers themselves, though a long list item is wrapped with the
    house two-space continuation indent
  * blank lines, which carry the paragraph structure

WHY THE INLINE SPANS ARE ATOMIC

A bold run, an italic run, a code span, and a link are indivisible. Splitting
one across a line break breaks the markup itself: ``**10% of the wider`` +
``government structure**`` is no longer a bold run, and the plain-text twin,
which strips markup line by line, is left with a stray ``**`` in the middle
of a sentence. Holding the span on one line fixes both problems at once.

WHY THE SEPARATORS ARE TRACKED

A span can sit flush against punctuation: ``**L.F.**,``. If the wrapper split
that pair it would write ``**L.F.** ,`` and silently add a space before the
comma, which changes the words of the document. So every atom records whether
a space separated it from the atom before it. Two atoms that touch are kept
touching, and a line break is only ever placed where a space already stood.

This tool is for LIVE editions. Archived editions are evidence and keep the
line breaks they were filed with.

Usage:  python3 rewrap_prose.py <file.md> [more.md ...]
        python3 rewrap_prose.py --check <file.md> [more.md ...]

--check reports the violations it would fix and writes nothing.
"""
from __future__ import annotations

import pathlib
import re
import sys

MAXC = 118          # house line limit in characters
MAXW = 14           # house line limit in words

# An inline span that must not be broken across lines.
ATOMIC = re.compile(r"(`[^`]*`|\*\*[^*]+\*\*|\[[^\]]*\]\([^)]*\))")

# A whole link, used to recognise a line whose width is carried by the link.
LINK_ATOM = re.compile(r"\[[^\]]*\]\([^)]*\)")

# A labelled field and its short value are one unit. The register and the
# worked examples are written as "**Nature Class:** Government". If the wrap
# can separate the label from its value, a reader of the plain-text twin sees
# "Anomalous Capability:" at the end of one line and "Engineering" at the
# start of the next, and the two no longer read as a pair. The value is
# bounded and may not cross a sentence-ending period, so a long prose field
# such as "**Role in Doctrine:** ..." is never swallowed whole.
FIELD = re.compile(
    r"\*\*[^*\n]+?:\*\*[ ]+(?!\*\*)((?:(?!\. )[^\n]){1,100}?)(?=\s*\*\*|$)"
)

# A field unit is tried first, because it is the more specific shape.
UNIT = re.compile("(?:%s)|(?:%s)" % (FIELD.pattern, ATOMIC.pattern))
LIST_RE = re.compile(r"^(\s*)(?:[-*+]|\d+[.)])\s+(.*)$")
FENCE_RE = re.compile(r"^\s*```")
HEADING_RE = re.compile(r"^\s{0,3}#{1,6}\s")
RULE_RE = re.compile(r"^\s*(?:[-*_]\s*){3,}$")


class Atom:
    """One indivisible piece of text and the space in front of it."""

    __slots__ = ("text", "spaced")

    def __init__(self, text: str, spaced: bool):
        self.text = text
        self.spaced = spaced

    def __repr__(self) -> str:  # pragma: no cover - debugging aid
        return "Atom(%r, spaced=%s)" % (self.text, self.spaced)


def atomize(text: str) -> list[Atom]:
    """Split text into atoms, recording whether a space preceded each one.

    An inline code span, bold run, or link is one atom, and a labelled field
    with its value is one atom. Everything else is split on whitespace. The
    gap between two atoms is read from the source: when a bold run sits flush
    against punctuation, as in ``**L.F.**,``, the comma is its own atom but is
    marked as NOT spaced, so the pair stays together through a re-wrap.
    """
    atoms: list[Atom] = []
    prev_end = 0
    for m in UNIT.finditer(text):
        for tm in re.finditer(r"\S+", text[prev_end:m.start()]):
            start = prev_end + tm.start()
            atoms.append(Atom(tm.group(0), text[prev_end:start] != ""))
        gap = text[prev_end:m.start()]
        atoms.append(Atom(m.group(0), bool(gap)))
        prev_end = m.end()
    for tm in re.finditer(r"\S+", text[prev_end:]):
        start = prev_end + tm.start()
        atoms.append(Atom(tm.group(0), text[prev_end:start] != ""))
    return atoms


def emit(atoms: list[Atom]) -> str:
    """Rebuild the text of an atom list, restoring the original separators."""
    out = []
    for i, a in enumerate(atoms):
        if i and a.spaced:
            out.append(" ")
        out.append(a.text)
    return "".join(out)


def wrap(atoms: list[Atom], first_prefix: str, cont_indent: str) -> list[str]:
    """Greedy wrap that respects both the word limit and the character limit.

    ``first_prefix`` is prepended to the first line only (a list marker);
    ``cont_indent`` is prepended to every following line (a hanging indent).
    A line break is only placed before an atom that had a space in front of
    it, so atoms that touch are never pulled apart.
    """
    lines: list[Atom] = []
    cur: list[Atom] = []
    cur_text = ""
    cur_words = 0
    for a in atoms:
        candidate = cur_text + (" " if (cur and a.spaced) else "") + a.text
        cand_words = len(candidate.split())
        if cur and (cand_words > MAXW or len(first_prefix + candidate) > MAXC
                    or len(cont_indent + candidate) > MAXC):
            if not a.spaced:
                # This atom touches the one before it, so the break cannot go
                # here without inserting a space that was not in the source.
                # The pair stays together even if the line runs long.
                cur.append(a)
                cur_text = candidate
                cur_words = cand_words
                continue
            lines.append(cur)
            cur = [a]
            cur_text = a.text
            cur_words = len(a.text.split())
            continue
        cur.append(a)
        cur_text = candidate
        cur_words = cand_words
    if cur:
        lines.append(cur)
    out = []
    for i, group in enumerate(lines):
        text = emit(group)
        if i == 0:
            out.append(first_prefix + text)
        else:
            out.append(cont_indent + text)
    return out


def is_structural(line: str) -> bool:
    """True when a line is structure rather than prose."""
    s = line.strip()
    if not s:
        return True
    if s.startswith("|"):
        return True
    if HEADING_RE.match(line):
        return True
    if RULE_RE.match(line):
        return True
    if s.startswith(">"):
        return True
    if LIST_RE.match(line):
        return True
    return False


def body_of(lines: list[str], first_prefix: str, cont_indent: str) -> str:
    """Rebuild the body text of a rewritten block, minus the added markers."""
    out = []
    for i, line in enumerate(lines):
        if i == 0:
            if not line.startswith(first_prefix):
                raise AssertionError("lost prefix: %r" % line)
            out.append(line[len(first_prefix):])
        else:
            if not line.startswith(cont_indent):
                raise AssertionError("lost indent: %r" % line)
            out.append(line[len(cont_indent):])
    return " ".join(out)


def same_atoms(before: list[Atom], after_text: str) -> bool:
    """True when the atom sequence of the rebuilt text matches the original."""
    return [a.text for a in before] == [a.text for a in atomize(after_text)]


BOLD_SPAN_LINE = re.compile(r"^\*\*(.+)\*\*$", re.S)


def split_wide_bold_span(text: str) -> list[str] | None:
    """Break a paragraph that is one over-wide bold run into several lines.

    A bold run written on one line is indivisible, so a run longer than the
    house word limit cannot be fitted by the wrapper, and the wrapper leaves
    it long. The run may still be broken across lines: the markers stay at
    the ends of the run, and the plain-text twin strips the markers across
    the whole run, because it cleans a run of lines as one piece.

    The wording is untouched. Only the line breaks move.

    Returns None when the paragraph is not a single bold run, or when the run
    cannot be broken to fit.
    """
    m = BOLD_SPAN_LINE.match(text.strip())
    if not m:
        return None
    inner = m.group(1)
    words = inner.split()
    if len(words) < 2:
        return None
    if len(words) <= MAXW and len(text) <= MAXC:
        return None
    # Pack the words into lines. The first line carries the opening marker
    # and the last line carries the closing one, so the room for the markers
    # is reserved while the lines are packed.
    chunks: list[list[str]] = []
    cur: list[str] = []
    for w in words:
        trial = cur + [w]
        reserve = 4 if not chunks else 2
        if cur and (len(trial) > MAXW or len(" ".join(trial)) + reserve > MAXC):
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
        s = " ".join(chunk)
        if i == 0:
            s = "**" + s
        if i == len(chunks) - 1:
            s = s + "**"
        if len(s.split()) > MAXW or len(s) > MAXC:
            return None
        out.append(s)
    return out


def split_wide_bold_spans(text: str) -> tuple[str, int]:
    """Break every paragraph that is one over-wide bold run.

    Returns (text, spans_split).
    """
    lines = text.split("\n")
    out: list[str] = []
    changed = 0
    i = 0
    in_fence = False
    while i < len(lines):
        line = lines[i]
        if FENCE_RE.match(line):
            in_fence = not in_fence
            out.append(line)
            i += 1
            continue
        if in_fence:
            out.append(line)
            i += 1
            continue
        if is_structural(line):
            out.append(line)
            i += 1
            continue
        para: list[str] = []
        orig: list[str] = []
        while i < len(lines):
            nxt = lines[i]
            if not nxt.strip() or is_structural(nxt) or FENCE_RE.match(nxt):
                break
            orig.append(nxt)
            para.append(nxt.strip())
            i += 1
        if len(para) == 1:
            split = split_wide_bold_span(para[0])
            if split is not None:
                out.extend(split)
                changed += 1
                continue
        # The original lines are kept, so that a continuation line keeps the
        # hanging indent it was given by the wrapper.
        out.extend(orig)
    return "\n".join(out), changed


def rewrap(text: str) -> tuple[str, int]:
    """Re-wrap the prose of a document. Returns (text, blocks_changed)."""
    lines = text.split("\n")
    out: list[str] = []
    changed = 0
    i = 0
    in_fence = False
    while i < len(lines):
        line = lines[i]
        if FENCE_RE.match(line):
            in_fence = not in_fence
            out.append(line)
            i += 1
            continue
        if in_fence:
            out.append(line)
            i += 1
            continue
        # A list item: the item and its continuation lines are one block.
        m = LIST_RE.match(line)
        if m:
            indent, body = m.group(1), m.group(2)
            i += 1
            cont: list[str] = []
            cont_orig: list[str] = []
            while i < len(lines):
                nxt = lines[i]
                if not nxt.strip():
                    break
                if LIST_RE.match(nxt) or is_structural(nxt):
                    break
                cont.append(nxt.strip())
                cont_orig.append(nxt)
                i += 1
            before = atomize(" ".join([body] + cont))
            new = wrap(before, indent + "- ", " " * (len(indent) + 2))
            after = body_of(new, indent + "- ", " " * (len(indent) + 2))
            if not same_atoms(before, after):
                raise AssertionError("wording changed in list item: %r" % body)
            # The baseline keeps the indentation the source gave the
            # continuation lines, so that a wrapped list item is not counted
            # as changed when only its hanging indent was applied.
            if new != [indent + "- " + body] + cont_orig:
                changed += 1
            out.extend(new)
            continue
        # A prose paragraph: consecutive non-structural, non-blank lines.
        if is_structural(line):
            out.append(line)
            i += 1
            continue
        start = i
        para: list[str] = []
        while i < len(lines):
            nxt = lines[i]
            if not nxt.strip() or is_structural(nxt) or FENCE_RE.match(nxt):
                break
            para.append(nxt.strip())
            i += 1
        before = atomize(" ".join(para))
        new = wrap(before, "", "")
        after = body_of(new, "", "")
        if not same_atoms(before, after):
            raise AssertionError("wording changed in paragraph: %r" % para[0][:60])
        if new != para:
            changed += 1
        out.extend(new)
    # A bold run written on one line cannot be fitted by the wrapper, so it
    # is broken afterwards, at word boundaries, with the markers kept at the
    # ends of the run.
    text2, split_count = split_wide_bold_spans("\n".join(out))
    return text2, changed + split_count


def violations(text: str) -> list[str]:
    """Lines that break the house limit, as readable findings.

    A line whose length comes from one atomic span that cannot be split is
    reported separately and is not a prose defect. The corpus makes the same
    allowance for a wide link line: a URL cannot be wrapped without breaking
    the link, so the URL length is accepted while the prose around it is not.
    """
    bad: list[str] = []
    in_fence = False
    for n, line in enumerate(text.split("\n"), 1):
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        s = line.strip()
        if not s or s.startswith("|") or HEADING_RE.match(line) or RULE_RE.match(line):
            continue
        lm = LIST_RE.match(line)
        body = lm.group(2) if lm else s
        if len(body.split()) > MAXW:
            bad.append("%d: %d words | %s" % (n, len(body.split()), s[:80]))
        elif len(line) > MAXC:
            atoms = atomize(body)
            if any(len(a.text) > MAXC for a in atoms):
                # One atomic span carries the width. Splitting it would break
                # the span, so the line is exempt for the same reason a wide
                # link line is exempt in the corpus.
                continue
            if len(atoms) == 1 and LINK_ATOM.fullmatch(body):
                # The body is one link. A link cannot be wrapped without
                # breaking it, so the corpus accepts the width of a link
                # line. The same holds when a list marker in front of the
                # link is what carries the line past the limit.
                continue
            bad.append("%d: %d chars | %s" % (n, len(line), s[:80]))
    return bad


def main(argv: list[str]) -> int:
    if not argv:
        raise SystemExit(__doc__)
    check = False
    if argv[0] == "--check":
        check = True
        argv = argv[1:]
    rc = 0
    for arg in argv:
        p = pathlib.Path(arg)
        original = p.read_text(encoding="utf-8")
        bad = violations(original)
        if check:
            print("%s: %d violation(s)" % (p.name, len(bad)))
            for b in bad[:12]:
                print("    %s" % b)
            if bad:
                rc = 1
            continue
        new, changed = rewrap(original)
        after = violations(new)
        if after:
            print("%s: %d violation(s) remain after re-wrap" % (p.name, len(after)))
            for b in after[:5]:
                print("    STILL BAD: %s" % b)
            rc = 1
            continue
        if new != original:
            p.write_text(new, encoding="utf-8")
        print(
            "%s: %d block(s) re-wrapped, %d violation(s) remain, %d words -> %d words"
            % (p.name, changed, len(after), len(original.split()), len(new.split()))
        )
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
