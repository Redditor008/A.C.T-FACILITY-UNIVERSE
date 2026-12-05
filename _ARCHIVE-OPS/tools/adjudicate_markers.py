#!/usr/bin/env python3
"""Adjudicate the em-dash marker conversions against the repository's own history.

WHY THIS TOOL EXISTS

The list-marker sweep converted 531 em-dash lines into hyphen bullets across
116 files. Most of those conversions are correct: an em dash standing where a
bullet belongs is a mixed-marker defect. A few are not: an em dash used as an
inline clause separator was a separator, and turning it into a bullet silently
changed the sentence.

Guessing from context alone is not safe. The repository keeps its own history,
and the history records what the author originally wrote before a later pass
introduced the em dashes. That record is the authority: if the original line
was a hyphen bullet, the conversion restored it; if the original line carried
the em dash, the conversion broke it.

THE METHOD

Every line the sweep converted is looked up by its text in the tree of the
session base commit, the last commit before the branch's own work began. The
base tree is searched for a line with the same text and the marker it carried
there. The verdict follows:

  RESTORED    the same text was a hyphen bullet at the base, so the sweep put
              back the marker the author had written
  NOT-AT-BASE the text was not a bullet line at the base, so the base cannot
              settle it and the line is read by hand

The lines that reach the hand-read column are few, and each one is settled by
the surrounding sentence, by the file's own continuation convention, and by the
live edition of the same doctrine when one exists.

Usage:  python3 adjudicate_markers.py [--json]
"""
from __future__ import annotations

import json
import pathlib
import re
import subprocess
import sys
from collections import Counter, defaultdict

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import corpus_numbers as cn  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parents[2]
BASE = "a17dfd048c8666ce55c1dc2363bc40a0cfa0bf80"
SKIP = (".git", ".arena", "_ARCHIVE-OPS")
EM = ("— ", "– ")


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True,
                          text=True).stdout


def corpus_files() -> list[pathlib.Path]:
    return [
        p for p in sorted(ROOT.rglob("*"))
        if p.is_file() and p.suffix in (".md", ".txt")
        and not any(x in SKIP for x in p.parts)
    ]


def key(text: str) -> str:
    """A comparison key for a line body: letters, digits, and spaces only."""
    t = re.sub(r"[*_`]", "", text)
    t = re.sub(r"[^0-9A-Za-z ]+", " ", t)
    return re.sub(r"\s+", " ", t).strip().lower()


def base_marker_index() -> dict[str, Counter]:
    """Every hyphen-bullet line in the session base tree, indexed by its text."""
    index: dict[str, Counter] = defaultdict(Counter)
    names = git("ls-tree", "-r", "--name-only", BASE).split("\n")
    for name in names:
        if not name.endswith((".md", ".txt")):
            continue
        if any(x in SKIP for x in name.split("/")):
            continue
        text = git("show", "%s:%s" % (BASE, name))
        if not text:
            continue
        for line in text.split("\n"):
            s = line.strip()
            if s[:2] in ("- ", "— ", "– "):
                index[key(s[2:])][s[:2]] += 1
    return index


def conversions() -> list[tuple[str, int, str]]:
    """Every em-dash marker line that the sweep converted, with its body."""
    out = []
    for p in corpus_files():
        rel = p.relative_to(ROOT).as_posix()
        head = git("show", "HEAD:%s" % rel)
        if not head:
            continue
        lines = head.split("\n")
        for block in cn.mixed_list_blocks(head):
            for index, marker, _body in block:
                if marker in EM:
                    out.append((rel, index + 1, lines[index][2:]))
    return out


def main() -> int:
    index = base_marker_index()
    convs = conversions()
    verdicts = []
    for rel, line, body in convs:
        counts = index.get(key(body))
        if not counts:
            verdict = "NOT-AT-BASE"
        elif counts.get("- ", 0) >= counts.get("— ", 0) + counts.get("– ", 0):
            verdict = "RESTORED"
        else:
            verdict = "BASE-EM-DASH"
        verdicts.append({"file": rel, "line": line, "body": body.strip(),
                          "verdict": verdict, "base": dict(counts or {})})

    tally = Counter(v["verdict"] for v in verdicts)
    print("converted marker lines at HEAD: %d" % len(verdicts))
    for name in ("RESTORED", "BASE-EM-DASH", "NOT-AT-BASE"):
        print("  %-13s %d" % (name, tally.get(name, 0)))
    print()
    for v in verdicts:
        if v["verdict"] == "RESTORED":
            continue
        print("%-13s %s:%d" % (v["verdict"], v["file"], v["line"]))
        print("              %s" % v["body"][:96])
    if "--json" in sys.argv:
        (ROOT / "_ARCHIVE-OPS" / "marker_adjudication.json").write_text(
            json.dumps(verdicts, indent=2), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
