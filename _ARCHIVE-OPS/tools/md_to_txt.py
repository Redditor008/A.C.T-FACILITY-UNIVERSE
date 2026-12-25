#!/usr/bin/env python3
"""Render a new .txt twin from its .md source without overwriting existing content.

House rules enforced here:
  * .txt twins carry NO markup at all - no backticks, no bold, no link syntax,
    no heading markers. Every line, INCLUDING TABLE CELLS, is passed through
    clean(). An earlier version of this converter cleaned prose and headings
    but sent cells straight to the box renderer, and backticks leaked.
  * Ordinary data renders as an ASCII box at house widths: two columns use
    [28, 87], three columns use [28, 43, 43]. Both total 118.
  * One H1 per document; the title stack collapses to plain lines.

Usage:  python3 md_to_txt.py <path-to-record.md> [more.md ...]
        python3 md_to_txt.py --replace <path-to-record.md> [more.md ...]
Writes only when the structurally paired .txt target does not already exist.
--replace rebuilds a twin whose Markdown source has legitimately changed; it is
refused by default so that a canonical twin is never silently overwritten.
Technology, GOI, anomaly, doctrine and ITHYOS collections route to their paired
sibling trees; working and personnel folders and ACT MAIN STORY keep their twins
beside the source. Unknown layouts and existing targets are refused. Reports
counts, width and remaining markup.
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from engine import box, widths, MAXC  # noqa: E402

W2 = [28, 87]
W3 = [28, 43, 43]


def clean(s):
    """Strip every markdown construct the twin is not allowed to carry."""
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)          # bold
    s = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"\1", s)  # italics
    s = re.sub(r"`([^`]*)`", r"\1", s)              # code span
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)  # link -> short name only
    return s.rstrip()


def _strip_paired(text, marker):
    """Remove a paired marker, honouring a run that crosses a line break.

    The marker is removed and the text between the markers is kept, including
    the line break inside it. A bold run, a code span, and a link label may
    all straddle a line break, and the plain-text twin must not carry the
    leftover marker.

    This is a single left-to-right pass with a toggle, not a regular
    expression. A regular expression over the joined run has to try every
    possible end position for a span when the markers are unbalanced, and on
    a long run that backtracks until the process appears to hang.
    """
    out = []
    i = 0
    n = len(text)
    size = len(marker)
    inside = False
    while i < n:
        if text.startswith(marker, i):
            inside = not inside
            i += size
            continue
        out.append(text[i])
        i += 1
    return "".join(out)


def _strip_bold(text):
    """Remove bold markers, honouring a run that crosses a line break.

    A bold run may start on one line and end on the next, as in::

        around **10% of the wider
        government structure** possesses

    Cleaning each line on its own leaves the two stray ``**`` markers in the
    middle of a sentence, because neither line holds a complete span.
    """
    return _strip_paired(text, "**")


def _strip_links(text):
    """Reduce a link to its label, honouring a label that crosses a line break.

    A link is written as ``[label](target)``. The label may straddle a line
    break, in which case the per-line rule cannot see the closing bracket and
    the twin is left holding the tail of the link. The label is kept,
    including the line break inside it, and the target is dropped.
    """
    out = []
    i = 0
    n = len(text)
    while i < n:
        start = text.find("[", i)
        if start < 0:
            out.append(text[i:])
            break
        out.append(text[i:start])
        close = text.find("]", start + 1)
        if close < 0:
            out.append(text[start:])
            break
        if not text.startswith("](", close):
            out.append(text[start:close + 1])
            i = close + 1
            continue
        paren = text.find(")", close + 2)
        if paren < 0:
            out.append(text[start:close + 1])
            i = close + 1
            continue
        out.append(text[start + 1:close])
        i = paren + 1
    return "".join(out)


def clean_block(lines):
    """Strip markup from a RUN of lines, honouring spans that cross a break.

    Bold is stripped first across the whole run, so that a span that crosses
    a line break is recognised. A link label may itself carry bold, as in
    ``[**Closing Summary**](#closing-summary)``; because the bold is removed
    first, the label arrives at the link rule already clean.

    Code spans and links are then stripped across the whole run as well,
    because both may straddle a line break. Italics are handled per line.
    """
    text = _strip_bold("\n".join(lines))
    text = _strip_paired(text, "`")
    text = _strip_links(text)
    out = []
    for line in text.split("\n"):
        s = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"\1", line)  # italics
        out.append(s.rstrip())
    return out


def convert(md_path):
    src = md_path.read_text(encoding="utf-8").split("\n")
    out = []
    i = 0
    while i < len(src):
        ln = src[i]
        if ln.strip() == "---":                      # horizontal rule: drop
            i += 1
            continue
        if ln.startswith("|"):                       # pipe table -> ASCII box
            rows = []
            while i < len(src) and src[i].startswith("|"):
                cells = [clean(c) for c in src[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            n = len(rows[0])
            if n == 2:
                w = W2
            elif n == 3:
                w = W3
            else:
                # A register table can be wider than three columns. The engine
                # divides the house line width between the columns, so the box
                # keeps the house width instead of growing past it.
                w = widths(n)
            out.extend(box(rows[0], rows[1:], w))
            out.append("")
            continue
        if ln.startswith("```"):                     # code fence -> plain block
            i += 1
            while i < len(src) and not src[i].startswith("```"):
                line = clean(src[i])
                # A bare dash line is art or a separator; the house rendering
                # gives it a + terminated rule spanning the house width, never
                # a bare md rule line.
                if re.fullmatch(r"\s*-{2,}\s*", line):
                    line = "+" + "-" * (MAXC - 2) + "+"
                out.append(line)
                i += 1
            i += 1
            out.append("")
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", ln)
        if m:
            lvl, txt = m.groups()
            if lvl == "##":
                out.append("")
            out.append(clean(txt))
            out.append("")
            i += 1
            continue
        # A md horizontal rule is markup with no plain-text meaning; the house
        # rendering is a + terminated rule spanning the house width.
        if re.fullmatch(r"\s*-{2,}\s*", ln):
            out.append("+" + "-" * (MAXC - 2) + "+")
            i += 1
            continue
        # A blank line is a paragraph break. It must be consumed here, or the
        # prose run below gathers nothing and the loop never advances.
        if not ln.strip():
            out.append("")
            i += 1
            continue
        # A prose run: gather the lines that follow so a span that crosses a
        # line break can be cleaned as one piece.
        run = []
        while i < len(src):
            nxt = src[i]
            if (not nxt.strip() or nxt.startswith("|") or nxt.startswith("```")
                    or re.match(r"^(#{1,4})\s+", nxt) or nxt.strip() == "---"):
                break
            run.append(nxt)
            i += 1
        out.extend(clean_block(run))
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip() + "\n"


# Structural pairing rules. These are collection roots, not filename exemptions;
# descendants preserve their relative path in the paired tree.
PAIRED_ROOTS = {
    "TECH_MD": "TECH_TXT",
    "GOI_MD": "GOI_TXT",
    "Anomaly Modern md": "Anomaly Modern txt",
    "Anomaly Legacy 01 md": "Anomaly Legacy 01 txt",
    "A.C.T .md Document": "A.C.T .txt Document",
    "ITHYOS md": "ITHYOS txt",
}
STORY_ROOT = "ACT MAIN STORY"

# Working and personnel folders keep their twins beside the source, the way
# ACT MAIN STORY does. They are working areas rather than collections: a
# mirrored tree would give "Working Files" a second body under the paired
# root, and the R3-06 detector counts folders, not editions. "ITHYOS Log" is
# the ITHYOS shelf's dossier collection, which keeps its twin beside the
# source the same way (Review 00).
SIBLING_ROOTS = ("Working Files", "Technology Working Files", "Personnel Records",
                 "ITHYOS Log")


def resolve_twin_path(md):
    """Resolve a twin by collection structure; refuse unrecognised layouts."""
    md = pathlib.Path(md)
    if any(part in SIBLING_ROOTS for part in md.parts):
        return md.with_suffix(".txt")
    for root in (md.parent, *md.parent.parents):
        counterpart = PAIRED_ROOTS.get(root.name)
        if counterpart:
            relative = md.relative_to(root)
            return root.parent / counterpart / relative.with_suffix(".txt")
        if root.name == STORY_ROOT:
            return md.with_suffix(".txt")
    raise ValueError("unsupported Markdown collection layout: %s" % md)


def main(argv):
    if not argv:
        raise SystemExit(__doc__)

    # --replace is the deliberate path for a twin that is being rebuilt from a
    # source that has legitimately changed. It is refused by default, because
    # an existing twin is usually canonical user content that must be patched
    # rather than regenerated.
    replace = False
    if argv and argv[0] == "--replace":
        replace = True
        argv = argv[1:]
    if not argv:
        raise SystemExit(__doc__)

    # Resolve and validate the entire batch before writing anything. Existing
    # twins are canonical user content and must be patched, never regenerated.
    jobs = []
    targets = set()
    for arg in argv:
        md = pathlib.Path(arg)
        if md.suffix.lower() != ".md" or not md.is_file():
            raise SystemExit("REFUSED: source must be an existing .md file: %s" % md)
        try:
            txt = resolve_twin_path(md)
        except ValueError as exc:
            raise SystemExit("REFUSED: %s" % exc)
        canonical = txt.absolute()
        if canonical in targets:
            raise SystemExit("REFUSED: multiple sources resolve to %s" % txt)
        targets.add(canonical)
        if (txt.exists() or txt.is_symlink()) and not replace:
            raise SystemExit("REFUSED: twin already exists; patch it, do not regenerate: %s" % txt)
        jobs.append((md, txt))

    rendered = [(md, txt, convert(md)) for md, txt in jobs]
    failed = False
    for md, txt, body in rendered:
        txt.parent.mkdir(parents=True, exist_ok=True)
        if replace and txt.exists():
            txt.write_text(body, encoding="utf-8")
            lines = body.splitlines()
            bad = [
                l for l in lines
                if "`" in l or "**" in l or "](" in l or l.lstrip().startswith("#")
            ]
            widest = max((len(l) for l in lines), default=0)
            print(
                "%s -> %s | REPLACED | %d words | %d lines | widest %d | markup lines %d"
                % (md.name, txt.name, len(body.split()), len(lines), widest, len(bad))
            )
            for l in bad[:5]:
                print("    MARKUP LEFT: %s" % l[:90])
            if bad or widest > 118:
                failed = True
            continue
        # Exclusive creation closes the race between preflight and write.
        try:
            with txt.open("x", encoding="utf-8") as stream:
                stream.write(body)
        except FileExistsError:
            raise SystemExit("REFUSED: twin appeared during conversion; left untouched: %s" % txt)
        lines = body.splitlines()
        bad = [
            l for l in lines
            if "`" in l or "**" in l or "](" in l or l.lstrip().startswith("#")
        ]
        widest = max((len(l) for l in lines), default=0)
        print(
            "%s -> %s | %d words | %d lines | widest %d | markup lines %d"
            % (md.name, txt.name, len(body.split()), len(lines), widest, len(bad))
        )
        for l in bad[:5]:
            print("    MARKUP LEFT: %s" % l[:90])
        if bad or widest > 118:
            failed = True
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
