#!/usr/bin/env python3
"""The R7-03 item-level verifier.

For every item the compiled source volume carried: is it still an item in the
current file? If it is not, is its text still in the file at all? An item
whose text is still in the file but is not an item is a marker that is still
lost. An item whose text is gone has been rewritten, which is not a marker
question, because a marker cannot be put back on text that is no longer
there.

This is the instrument the corpus marker repair of 2026-12-09 was accepted
by. The block-level comparison in `measure_review_findings.py` (R7-03) only
reads blocks that are word for word the source volume's blocks; this one
reads items, so it also sees a marker that is lost inside a block that a
later pass rewrapped. Its counts are measurement, not a gate: the corpus
carries a recorded residual of items whose blocks were deliberately
rewritten after the source volume was compiled, and the verifier still
reports those, because reporting them is how the residual stays measured
rather than forgotten.
"""
from __future__ import annotations

import collections
import difflib
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
REF = "a17dfd048c8666ce55c1dc2363bc40a0cfa0bf80"

LIST_RE = re.compile(r"^([ \t]*)((?:[-*+\u2014\u2013]|\d+[.)])([ \t]+))(.*)$")


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=str(ROOT),
                          capture_output=True, text=True, errors="replace").stdout


def items(text: str) -> list[tuple[int, str, str]]:
    """The list items of a file: the line it opens at, its marker, its body."""
    lines = text.split("\n")
    out = []
    i = 0
    while i < len(lines):
        m = LIST_RE.match(lines[i])
        if not m:
            i += 1
            continue
        body = [m.group(4)]
        j = i + 1
        while j < len(lines) and lines[j].strip() and not LIST_RE.match(lines[j]):
            body.append(lines[j].strip())
            j += 1
        out.append((i, m.group(2).strip(), " ".join(body)))
        i = j
    return out


def norm(s: str) -> str:
    return " ".join(s.split())


def plain(text: str) -> str:
    """The text of a file with the markers taken out."""
    out = []
    for line in text.split("\n"):
        m = LIST_RE.match(line)
        out.append(line[m.end():] if m else line)
    return "\n".join(out)


def source_paths() -> dict[str, list[str]]:
    """Every path in the source volume, keyed by basename."""
    by_name: dict[str, list[str]] = collections.defaultdict(list)
    for p in git("ls-tree", "-r", "--name-only", REF).split("\n"):
        if p.strip():
            by_name[pathlib.PurePosixPath(p).name].append(p)
    return by_name


def source_of(f: str, by_name: dict[str, list[str]]) -> str | None:
    """The source volume path of a current file, or None.

    The lookup is by the path below the top-level folder, not by basename
    alone: basename-only lookup matched unrelated README files.
    """
    names = by_name.get(pathlib.PurePosixPath(f).name, [])
    if not names:
        return None
    tail = "/".join(f.split("/")[1:])
    same = [n for n in names if n.endswith("/" + tail)]
    if len(same) == 1:
        return same[0]
    if not same:
        return None
    for sha in git("log", "--follow", "--format=%H", "--", f).split():
        tree = set(git("ls-tree", "-r", "--name-only", sha).split("\n"))
        for n in same:
            if n in tree:
                return n
    return None


def scope(from_list: str | None) -> list[str]:
    if from_list:
        return [l.strip() for l in pathlib.Path(from_list).read_text(
            encoding="utf-8").split("\n") if l.strip()]
    out = []
    for p in sorted(ROOT.rglob("*")):
        if not p.is_file() or p.suffix not in (".md", ".txt"):
            continue
        if any(part in (".git", ".arena", "_ARCHIVE-OPS") for part in p.parts):
            continue
        out.append(str(p.relative_to(ROOT)))
    return out


def main(argv: list[str]) -> int:
    from_list = None
    if "--from-list" in argv:
        at = argv.index("--from-list")
        from_list = argv[at + 1]
        del argv[at:at + 2]
    by_name = source_paths()
    pairs = []
    for f in scope(from_list):
        sp = source_of(f, by_name)
        if sp:
            pairs.append((sp, f))
    still_lost = []
    rewritten = []
    no_source = len(scope(from_list)) - len(pairs)
    ok = 0
    for up, cur_path in pairs:
        src = git("show", "%s:%s" % (REF, up))
        cur = (ROOT / cur_path).read_text(encoding="utf-8", errors="replace")
        si = items(src)
        ci = items(cur)
        cnorm = [norm(b) for _, _, b in ci]
        curplain = norm(plain(cur))
        pool = collections.Counter(cnorm)
        for ln, mk, b in si:
            key = norm(b)
            if pool.get(key, 0) > 0:
                pool[key] -= 1
                ok += 1
                continue
            best = max(range(len(cnorm)),
                       key=lambda k: difflib.SequenceMatcher(None, key, cnorm[k]).ratio()
                       ) if cnorm else None
            r = difflib.SequenceMatcher(None, key, cnorm[best]).ratio() if best is not None else 0
            if r >= 0.55:
                ok += 1
                continue
            # The text is not an item any more. Is it in the file at all?
            head = " ".join(key.split()[:6])
            if head and head in curplain:
                still_lost.append((cur_path, ln + 1, mk, b[:90]))
            else:
                rewritten.append((cur_path, ln + 1, mk, b[:90]))

    print("files compared       :", len(pairs), "(%d with no source twin)" % no_source)
    print("source items compared :", ok + len(still_lost) + len(rewritten))
    print("held as an item       :", ok)
    print("text rewritten        :", len(rewritten))
    print("MARKER STILL LOST     :", len(still_lost))
    for r in still_lost[:40]:
        print("    %-46s line %-6d %-4s %s" % (r[0].split("/")[-1][:46], r[1], r[2], r[3]))
    if len(still_lost) > 40:
        print("    ... (%d more)" % (len(still_lost) - 40))
    print()
    byfile = collections.Counter(r[0] for r in rewritten)
    print("rewritten, by file (top 12):")
    for f, n in byfile.most_common(12):
        print("   %4d  %s" % (n, f))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
