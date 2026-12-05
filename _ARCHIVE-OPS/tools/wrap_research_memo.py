"""Wrap a research memo's prose to the research-folder width (118 characters).

WHY THIS EXISTS
The archive's own rewrap_prose.py enforces a 14-word limit. That limit belongs
to the live doctrine editions. The research folder is exempt from the width
gates -- corpus_numbers.py lists _ARCHIVE-OPS in SKIP_PARTS -- and its memos
wrap their prose at 118 characters instead. This script does that.

WHAT IT TOUCHES
Prose paragraphs, list items (with the house hanging indent), and blockquotes.
It leaves tables, headings, horizontal rules, fenced code blocks, and blank
lines exactly as they are, because a table row is a record and not prose.

WHY THE INLINE SPANS ARE ATOMIC
A code span, a bold run, and a link are indivisible, and the archive's atom
rules are reused from rewrap_prose.py so that the two tools agree. A span that
cannot be fitted carries its line past the limit, which is the same allowance
the corpus makes for a wide link line.

WHAT IT GUARANTEES
The wording is never changed. Every block is compared before and after and the
script refuses to write the file if any word moved. Re-running it on an
already-wrapped file changes nothing.

Usage:  python3 wrap_research_memo.py <file.md> [more.md ...]
"""
import sys, re, pathlib
sys.path.insert(0, "_ARCHIVE-OPS/tools")
import rewrap_prose as R

MAXC = 118


class Atom:
    __slots__ = ("text", "spaced")

    def __init__(self, text, spaced):
        self.text, self.spaced = text, spaced


def atomize(text):
    """Atoms with the gap in front of each one measured from the source."""
    atoms, pos = [], 0
    for m in R.ATOMIC.finditer(text):
        base = pos
        for tm in re.finditer(r"\S+", text[base:m.start()]):
            s = base + tm.start()
            atoms.append(Atom(tm.group(0), bool(text[pos:s])))
            pos = s + len(tm.group(0))
        atoms.append(Atom(m.group(0), bool(text[pos:m.start()])))
        pos = m.end()
    base = pos
    for tm in re.finditer(r"\S+", text[base:]):
        s = base + tm.start()
        atoms.append(Atom(tm.group(0), bool(text[pos:s])))
        pos = s + len(tm.group(0))
    return atoms


def emit(atoms):
    out = []
    for i, a in enumerate(atoms):
        if i and a.spaced:
            out.append(" ")
        out.append(a.text)
    return "".join(out)


def wrap_chars(text, first_prefix="", cont_indent=""):
    atoms = atomize(text)
    groups, cur, cur_text = [], [], ""
    for a in atoms:
        cand = cur_text + (" " if (cur and a.spaced) else "") + a.text
        limit = len((first_prefix if not groups else cont_indent) + cand)
        if cur and limit > MAXC:
            if not a.spaced:
                cur.append(a)
                cur_text = cand
                continue
            groups.append(cur)
            cur = [a]
            cur_text = a.text
            continue
        cur.append(a)
        cur_text = cand
    if cur:
        groups.append(cur)
    return [(first_prefix if i == 0 else cont_indent) + emit(g) for i, g in enumerate(groups)]


def same_text(a, out_lines, first_prefix="", cont_indent=""):
    """The source and the written lines must be the same words.

    The line prefixes are not part of the words, so they are stripped from the
    written side before the two are compared.
    """
    stripped = []
    for i, l in enumerate(out_lines):
        pre = first_prefix if i == 0 else cont_indent
        if l.startswith(pre):
            l = l[len(pre):]
        stripped.append(l)
    return re.sub(r"\s+", " ", a).strip() == re.sub(r"\s+", " ", " ".join(stripped)).strip()


LIST = re.compile(r"^(\s*)((?:[-*+]|\d+[.)])\s+)(.*)$")


def wrap_document(text):
    lines = text.split("\n")
    out, i, in_fence, problems = [], 0, False, []
    while i < len(lines):
        line = lines[i]
        if R.FENCE_RE.match(line):
            in_fence = not in_fence
            out.append(line)
            i += 1
            continue
        if in_fence:
            out.append(line)
            i += 1
            continue
        s = line.strip()
        if not s or s.startswith("|") or R.HEADING_RE.match(line) or R.RULE_RE.match(line):
            out.append(line)
            i += 1
            continue
        if s.startswith(">"):
            body = s[1:].strip()
            res = wrap_chars(body, "> ", "> ")
            if not same_text(body, res, "> ", "> "):
                problems.append(("blockquote", body[:60]))
            out.extend(res)
            i += 1
            continue
        m = LIST.match(line)
        if m:
            indent, marker, body = m.group(1), m.group(2), m.group(3)
            cont = []
            i += 1
            while i < len(lines) and lines[i].strip() and not R.is_structural(lines[i]):
                cont.append(lines[i].strip())
                i += 1
            joined = " ".join([body] + cont)
            res = wrap_chars(joined, indent + marker, " " * (len(indent) + len(marker)))
            if not same_text(joined, res, indent + marker, " " * (len(indent) + len(marker))):
                problems.append(("list item", joined[:60]))
            out.extend(res)
            continue
        para = []
        while i < len(lines) and lines[i].strip() and not R.is_structural(lines[i]):
            para.append(lines[i].strip())
            i += 1
        joined = " ".join(para)
        res = wrap_chars(joined)
        if not same_text(joined, res):
            problems.append(("paragraph", joined[:60]))
        out.extend(res)
    return out, problems


if __name__ == "__main__":
    p = pathlib.Path(sys.argv[1])
    original = p.read_text(encoding="utf-8")
    out, problems = wrap_document(original)
    if problems:
        print("WORDING PROBLEMS:")
        for kind, frag in problems[:8]:
            print("  %-12s %s" % (kind, frag))
        raise SystemExit(1)
    new = "\n".join(out)
    if not new.endswith("\n"):
        new += "\n"
    p.write_text(new, encoding="utf-8")
    print("%s: %d lines, wording unchanged" % (p.name, len(out)))
