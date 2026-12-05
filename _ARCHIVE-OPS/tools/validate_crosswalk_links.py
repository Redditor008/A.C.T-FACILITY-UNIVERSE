#!/usr/bin/env python3
"""Check that every link in the crosswalked index files points at a real file.

WHAT THIS CHECKS
The crosswalk added links to both editions of every technology record, in
four files. A link that does not resolve is worse than no link, so each one
is checked against the working tree.

THE TWO KINDS OF LINK
A relative link is resolved against the folder the file sits in, which is
what a reader's browser does.

An absolute link is a GitHub blob address of the form:

    https://github.com/<owner>/<repo>/blob/<branch>/<path in the repository>

The path part is matched against the working tree. The repository is laid
out with the folder name written two ways: on disk as "A.C.T Universe
Document" and in a GitHub address as "A.C.T%20Universe%20Document". Both
spellings are accepted for the folder name, and nothing else is guessed.

WHAT IT REPORTS
One line per link that does not resolve, and a count. Exit status is 1 if
any link fails.

Usage:  python3 validate_crosswalk_links.py
"""
from __future__ import annotations

import pathlib
import re
import sys
import urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent

DOCS = ROOT / "A.C.T Universe Document"
TECH = DOCS / "A.C.T Technology Document"

TARGETS = [
    TECH / "README.md",
    TECH / "TECH_MD" / "README.md",
    TECH / "TECH_TXT" / "README.txt",
    DOCS / "A.C.T .md Document" / "ACT_Technological_Master_Index_50.md",
    DOCS / "A.C.T .txt Document" / "ACT_Technological_Master_Index_50.txt",
]

LINK_RE = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")
# the folder name is spelled with a space on disk and percent-encoded in an
# address; both are accepted so that neither form is a false failure
FOLDER_ALIASES = {
    "A.C.T Universe Document": "A.C.T Universe Document",
    "A.C.T%20Universe%20Document": "A.C.T Universe Document",
}


def resolve_absolute(url: str) -> pathlib.Path | None:
    """The working-tree path an absolute GitHub blob address points at.

    The branch may itself carry a slash, as this session's branch does, so the
    path is found by looking for the first segment that names a top-level
    folder of the working tree rather than by counting segments.
    """
    m = re.match(r"^https://github\.com/[^/]+/[^/]+/blob/(.*)$", url)
    if not m:
        return None
    rest = urllib.parse.unquote(m.group(1))
    parts = [x for x in rest.split("/") if x]
    for k, seg in enumerate(parts):
        if seg in FOLDER_ALIASES:
            return ROOT.joinpath(*([FOLDER_ALIASES[seg]] + parts[k + 1:]))
    return None


def main() -> int:
    problems = 0
    checked = 0
    for p in TARGETS:
        if not p.is_file():
            print("  missing file: %s" % p)
            problems += 1
            continue
        text = p.read_text(encoding="utf-8")
        for label, url in LINK_RE.findall(text):
            if url.startswith("#"):
                continue
            checked += 1
            if url.startswith("http"):
                target = resolve_absolute(url)
                if target is None:
                    print("  %s: not a blob address: %s" % (p.name, url))
                    problems += 1
                elif not target.exists():
                    print("  %s: does not resolve: %s" % (p.name, url))
                    problems += 1
                continue
            target = (p.parent / urllib.parse.unquote(url.split("#")[0])).resolve()
            if not target.exists():
                print("  %s: does not resolve: %s" % (p.name, url))
                problems += 1
    print("crosswalk link validation")
    print("  links checked   : %d" % checked)
    print("  links unresolved: %d" % problems)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
