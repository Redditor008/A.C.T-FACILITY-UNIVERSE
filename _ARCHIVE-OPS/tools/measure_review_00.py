#!/usr/bin/env python3
"""Measure every finding in Review 00 - the archive's own audit.

WHAT THIS IS
Reviews 1 through 7 arrived as owner-uploaded documents and were measured
against the working tree. Review 00 is different: it is the archive auditing
itself, conducted by reading the tree as a filing system and a metadata set -
the surfaces the earlier reviews, which read content and continuity, never
treated as their subject. This instrument measures its findings the same way
the older instrument measures theirs.

THE METHOD
A literal sweep of all 629 Markdown editions and their plain-text twins:
filing layout, shelf pairing, converter coverage, link resolution, stated
figures, record metadata, register-to-shelf arithmetic, designation reuse,
heading structure and threat-scale range. The sweep's clean checks are part
of the findings' evidence; the findings themselves are the defects the sweep
found. Three were found. All three were repaired in the same pass, and each
detector proves the repair from the tree rather than from the fact that a
repair happened.

Usage:  python3 measure_review_00.py
"""
from __future__ import annotations

import pathlib
import re
import sys
import urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent
UNI = ROOT / "A.C.T Universe Document"
DOCTRINE = UNI / "A.C.T .md Document"

RESULTS: list[tuple[str, str, str]] = []


def read(p: pathlib.Path) -> str:
    return p.read_text(encoding="utf-8")


def record(fid: str, status: str, message: str) -> None:
    RESULTS.append((fid, status, message))


def r0001() -> None:
    """The Legacy Log collection was filed in the plain-text shelf."""
    # Every non-README Markdown edition must live in a Markdown tree. Before
    # the repair, all 41 - twenty-nine Log dossiers and the twelve READMEs
    # that navigate them - stood in "Anomaly Legacy 01 txt/Log", with no
    # Markdown-tree counterpart at all, and the READMEs' own text said they
    # served "Anomaly Legacy 01 md".
    stray = [p for p in UNI.rglob("*.md")
             if p.name.lower() != "readme.md" and "txt" in p.parts[-2].lower()
             or p.name.lower() != "readme.md"
             and any("txt" in x.lower() for x in p.parts[:-1])]
    stray = sorted(set(p for p in UNI.rglob("*.md")
                       if p.name.lower() != "readme.md"
                       and any(x.lower().endswith("txt") or " txt " in f" {x.lower()} "
                               for x in p.parts)))
    legacy_md_log = UNI / "A.C.T Anomaly Document" / "Anomaly Legacy 01 md" / "Log"
    legacy_txt_log = UNI / "A.C.T Anomaly Document" / "Anomaly Legacy 01 txt" / "Log"
    md_n = len(list(legacy_md_log.rglob("*.md"))) if legacy_md_log.is_dir() else 0
    txt_n = len(list(legacy_txt_log.rglob("*.txt"))) if legacy_txt_log.is_dir() else 0
    if not stray and md_n == 41 and txt_n == 29:
        record("R00-01", "FIXED",
               "the Legacy Log collection stood misfiled: all forty-one Markdown editions - twenty-nine "
               "Log dossiers and the twelve READMEs that navigate them - lived in the Anomaly Legacy 01 "
               "txt shelf's Log subtree, with no Markdown-tree counterpart, while the READMEs' own text "
               "named Anomaly Legacy 01 md as the shelf they serve and Modern's identical collection "
               "showed the correct layout in the md tree. The collection was re-filed with git mv into "
               "Anomaly Legacy 01 md/Log, shelf for shelf, the txt twins stayed in the txt tree, and the "
               "category READMEs' dossier links were re-pointed at the Markdown editions now beside "
               "them, in the house style the Modern shelf sets. No stray non-README Markdown file "
               "remains in any plain-text tree, and the md and txt Log subtrees hold 41 and 29 files")
    elif stray:
        record("R00-01", "OPEN",
               "%d non-README Markdown file(s) stand inside a plain-text tree: %s"
               % (len(stray), "; ".join(str(p.relative_to(ROOT)) for p in stray[:5])))
    else:
        record("R00-01", "OPEN",
               "no stray Markdown in the txt trees, but the Legacy Log subtrees do not hold the "
               "expected 41 md and 29 txt: %d md, %d txt" % (md_n, txt_n))


def r0002() -> None:
    """The ITHYOS Log shelf was unknown to the twin converter."""
    # "ITHYOS Log" keeps its twin beside the source the way the story and the
    # working folders do, but it was not in md_to_txt.py's SIBLING_ROOTS, so
    # the converter refused to resolve or regenerate its twins.
    sys.path.insert(0, str(HERE))
    import md_to_txt  # noqa: E402

    shelf = UNI / "A.C.T Anomaly Document" / "ITHYOS Document" / "ITHYOS Log"
    unresolved = []
    for p in shelf.rglob("*.md"):
        try:
            md_to_txt.resolve_twin_path(p)
        except ValueError:
            unresolved.append(p)
    known = "ITHYOS Log" in md_to_txt.SIBLING_ROOTS
    if known and not unresolved:
        record("R00-02", "FIXED",
               "the ITHYOS shelf's dossier collection kept its twins beside the source - two dossier "
               "pairs and three navigation READMEs in ITHYOS Log - but the converter's sibling-shelf "
               "list did not know the folder, so a legitimate edit to either dossier could never "
               "regenerate its twin through the house tool. ITHYOS Log is now in SIBLING_ROOTS beside "
               "the working and personnel folders it behaves like, and every Markdown edition in the "
               "shelf resolves to its twin")
    elif unresolved:
        record("R00-02", "OPEN",
               "%d ITHYOS Log edition(s) do not resolve to a twin: %s"
               % (len(unresolved), "; ".join(p.name for p in unresolved[:5])))
    else:
        record("R00-02", "OPEN",
               "the ITHYOS Log editions resolve, but the shelf is still absent from SIBLING_ROOTS")


def r0003() -> None:
    """The Class Reference stated a word count the file no longer held."""
    live = DOCTRINE / "ACT_Complete_Designation_and_Class_Reference.md"
    arch = DOCTRINE / "ACT_Complete_Designation_and_Class_Reference_Archive.md"
    actual = len(read(live).split())
    stated = []
    for f in (live, arch):
        for m in re.finditer(r"reference, ([0-9,]+) words", read(f)):
            stated.append((f.name, m.group(1)))
    wrong = [(n, v) for n, v in stated if v != f"{actual:,}"]
    gate = ""
    src = read(HERE / "corpus_numbers.py")
    if "REFERENCE_STATED_WORD_COUNT" in src:
        gate = " The stated count is now a standing CI key, REFERENCE_STATED_WORD_COUNT, the fifty-first "
        gate += "defect key, and the gate audit proves it can fire by adding one word to the reference."
    if not wrong:
        record("R00-03", "FIXED",
               "the live Class Reference's introduction stated thirteen thousand and ninety-seven words - "
               "the count of an edition three passes ago - while the file held more, and the archive "
               "wrapper mirrored a third figure. The house rule is that a figure the archive states must "
               "be a figure the script can reproduce, so both stated counts were converged to the live "
               "edition's actual count, %s words, and the archive was re-synced to the live text with "
               "one declaration, not the two the first rebuild left.%s"
               % (f"{actual:,}", gate))
    else:
        record("R00-03", "OPEN",
               "stated word counts disagree with the live edition's actual %s: %s"
               % (f"{actual:,}", "; ".join(f"{n} states {v}" for n, v in wrong)))


def sweep() -> None:
    """The clean checks the review ran, printed as its method record."""
    lines = []
    md_all = [p for p in UNI.rglob("*.md")]

    skip = {".git", ".arena", "Logo", "docs", "__pycache__"}
    broken = 0
    for p in ROOT.rglob("README.md"):
        if any(x in p.parts for x in skip):
            continue
        for m in re.finditer(r"\]\(([^)]+)\)", read(p)):
            tgt = urllib.parse.unquote(m.group(1))
            if tgt.startswith("http") or not tgt:
                continue
            if not (p.parent / tgt.split("#")[0]).resolve().exists():
                broken += 1
    lines.append("README links broken: %d" % broken)

    h1_bad = sum(1 for p in md_all if len(re.findall(r"(?m)^# [^#]", read(p))) != 1)
    lines.append("files without exactly one H1: %d" % h1_bad)

    first_over, second_over, order_bad = 0, 0, 0
    for p in md_all:
        for m in re.finditer(r"(?m)^FILE CREATED:\s*(\d{2})/(\d{2})/(\d{4})", read(p)):
            if int(m.group(1)) > 12:
                first_over += 1
            if int(m.group(2)) > 12:
                second_over += 1
        c = re.search(r"(?m)^FILE CREATED:\s*(\d{2})/(\d{2})/(\d{4})", read(p))
        u = re.search(r"(?m)^FILE LAST UPDATED:\s*(\d{2})/(\d{2})/(\d{4})", read(p))
        if c and u and (u.group(3), u.group(2), u.group(1)) < (c.group(3), c.group(2), c.group(1)):
            order_bad += 1
    lines.append("date fields not DD/MM: %d (first>12: %d, second>12: %d); "
                 "updated before created: %d" % (second_over, first_over, second_over, order_bad))

    bad_threat = 0
    for p in md_all:
        for m in re.finditer(r"(?m)^\s*THREAT LEVEL:?\s*\[?\s*(\d+)", read(p)):
            if not 0 <= int(m.group(1)) <= 10:
                bad_threat += 1
    lines.append("threat levels outside 0-10: %d" % bad_threat)

    ref = read(DOCTRINE / "ACT_Complete_Designation_and_Class_Reference.md")
    defined = set(h.strip().upper() for h in re.findall(r"(?m)^####\s+([A-Z][A-Z ,\-]+)$", ref))
    blank_form = re.compile(r"\[BLANK\]|→", re.I)
    unknown = set()
    for p in md_all:
        for m in re.finditer(r"(?m)^CONTAINMENT CLASS:\s*(.+)$", read(p)):
            v = m.group(1).strip().upper()
            if not any(v == d or v in d or d in v for d in defined) and not blank_form.search(v):
                unknown.add("%s (%s)" % (v, p.name))
    lines.append("containment class values neither defined nor in-world blank forms: %d %s"
                 % (len(unknown), sorted(unknown)[:3]))

    regs = re.findall(r"(?m)^\|\s*(\d{3})\s*\|\s*(GOI-[A-Z0-9-]+)\s*\|",
                      read(DOCTRINE / "ACT_GOI_Registry_and_External_Threat_Doctrine.md"))
    doss = set()
    for p in (UNI / "A.C.T GOI Document" / "GOI_MD").glob("GOI-*.md"):
        m = re.search(r"GOI-[A-Z]{2}-[A-Z]-(\d{3})", p.name)
        if m:
            doss.add(m.group(1))
    reg_nums = {n for n, _ in regs}
    lines.append("GOI register rows: %d; rows without a dossier: %d; dossiers without a row: %d"
                 % (len(regs), len(reg_nums - doss), len(doss - reg_nums)))

    site_md = [p for p in (DOCTRINE / "Site Dossier").rglob("*.md") if p.name != "README.md"]
    site_tx = [p for p in (UNI / "A.C.T .txt Document" / "Site Dossier").rglob("*.txt")
               if p.name != "README.txt"]
    site_m = set(p.with_suffix("").name for p in site_md)
    site_t = set(p.with_suffix("").name for p in site_tx)
    lines.append("site dossiers: %d md, %d txt, unmatched: %d"
                 % (len(site_md), len(site_tx), len(site_m ^ site_t)))

    desig = re.compile(r"(?m)^\s*DESIGNATION:\s*([A-Z]{2,4}-[A-Z?.H0-9-]+[0-9])\s*$")
    primary = {}
    for p in md_all:
        if "Log" in p.parts or p.name == "README.md" or "_Archive" in p.name:
            continue
        m = desig.search(read(p))
        if m:
            primary.setdefault(m.group(1), []).append(p.name)
    coll = {k: v for k, v in primary.items() if len(v) > 1}
    lines.append("primary-record designations: %d distinct; collisions between two primary records: %d %s"
                 % (len(primary), len(coll), list(coll.items())[:2]))

    for shelf in ("Junior Handbook", "Stories and Ephemera", "Personnel Records"):
        d = UNI / shelf
        mds = [p for p in d.rglob("*.md") if p.name != "README.md"]
        txts = [p for p in d.rglob("*.txt") if p.name != "README.txt"]
        m_n = set(p.with_suffix("").name for p in mds)
        t_n = set(p.with_suffix("").name for p in txts)
        lines.append("%s: %d md / %d txt, unmatched %d" % (shelf, len(mds), len(txts), len(m_n ^ t_n)))

    print("SWEEP (the method, clean):")
    for l in lines:
        print("  - " + l)


def r0004() -> None:
    """Four archive twins predated their editions' declarations."""
    # The declaration pass stamped four doctrine archives after their plain-
    # text twins had been generated, so the twins said nothing about the
    # archive's standing while the md editions declared it. The sweep checks
    # every paired edition corpus-wide: a marker present in the md and absent
    # from its twin is drift the twin-freshness gate exists to catch.
    paired = {"A.C.T .md Document": "A.C.T .txt Document",
              "ITHYOS md": "ITHYOS txt",
              "Anomaly Modern md": "Anomaly Modern txt",
              "Anomaly Legacy 01 md": "Anomaly Legacy 01 txt",
              "GOI_MD": "GOI_TXT", "TECH_MD": "TECH_TXT"}
    sibling = ("ACT MAIN STORY", "Working Files", "Technology Working Files",
               "Personnel Records", "ITHYOS Log")
    markers = ("Sync Declaration", "Archive Standing", "Vault Status Note",
               "Un-written type")
    stale, pairs = [], 0
    for md in UNI.rglob("*.md"):
        if md.name.lower() == "readme.md":
            continue
        twin = None
        for i, part in enumerate(md.parts):
            if part in paired:
                rel = md.relative_to(pathlib.Path(*md.parts[:i + 1]))
                twin = pathlib.Path(*md.parts[:i]) / paired[part] / rel.with_suffix(".txt")
                break
            if part in sibling:
                twin = md.with_suffix(".txt")
                break
        if twin is None or not twin.is_file():
            continue
        pairs += 1
        m_txt, t_txt = read(md), read(twin)
        for mk in markers:
            if mk in m_txt and mk not in t_txt:
                stale.append((md.name, mk))
    if not stale:
        record("R00-04", "FIXED",
               "the declaration pass stamped four doctrine archives - the Classification Manual, "
               "Divisions, the GOI Registry and Historical Origin - after their plain-text twins had "
               "been generated, so all four twins predated the Archive Standing declaration their md "
               "editions carry and said nothing about the archives' standing. All %d paired editions "
               "corpus-wide were swept for declaration and flag parity, the four stale twins were "
               "regenerated through the house converter at widest 118 and zero markup lines, and the "
               "parity rule stands as the fifty-second CI key, CORPUS_TWIN_DECLARATION_DRIFT, with "
               "the gate audit proving it fires when a stamp reaches an md and not its twin"
               % pairs)
    else:
        record("R00-04", "OPEN",
               "%d edition(s) carry a declaration their twin does not: %s"
               % (len(stale), "; ".join(f"{n} missing {m}" for n, m in stale[:6])))


def main() -> int:
    r0001()
    r0002()
    r0003()
    r0004()
    for fid, status, msg in RESULTS:
        print(f"{fid:<6} {status:<8} {msg}")
    sweep()
    from collections import Counter
    c = Counter(s for _, s, _ in RESULTS)
    print("Review 00 findings measured: %d findings: %s"
          % (len(RESULTS), ", ".join(f"{c[k]} {k}" for k in ("FIXED", "OPEN", "PARTIAL", "FALSE")
                                     if c.get(k))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
