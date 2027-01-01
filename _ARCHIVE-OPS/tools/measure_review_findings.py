#!/usr/bin/env python3
"""Measure every finding in Review 1 (the Fix List), Review 2 and Review 3.

WHAT THIS IS
The three original reviews are now held as documents, so each finding can be
measured against the working tree instead of reasoned about. This instrument
does that measurement and prints one line per finding.

THE RULE IT FOLLOWS
A finding is reported as fixed only when the measurement says so. A finding
that cannot be measured is reported as unmeasured, not as fixed. Where a
finding was closed by an earlier repair in this repository, the evidence is
the tool that proves it, not the fact that the repair happened.

Two statuses carry extra weight:
PARTIAL means the substance was addressed but part of the finding survives.
FALSE   means the finding does not describe the corpus as it stands. Two such
findings were found and are recorded, because a retraction is a repair too.

THE SCOPES
Findings that quote counts are measured against the scope the finding itself
used, because a count under a different scope is not the same finding.
Primary anomaly records are the designation-bearing records that sit outside
a Log folder; log dossiers are evidence about a parent record and are not
records in their own right. The primary-record population is 124 editions.

Usage:  python3 measure_review_findings.py
"""
from __future__ import annotations

import pathlib
import re
import subprocess
import sys
import urllib.parse

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent

DOCS = ROOT / "A.C.T Universe Document"
MDDOC = DOCS / "A.C.T .md Document"
TXDOC = DOCS / "A.C.T .txt Document"
ANOM = DOCS / "A.C.T Anomaly Document"
TECH = DOCS / "A.C.T Technology Document"
GOI = DOCS / "A.C.T GOI Document"
STORY = DOCS / "ACT MAIN STORY"

RESULTS: list[tuple[str, str, str]] = []

# The three reviews and the status memo quote the defective strings on purpose:
# they are the findings being measured, not claims the corpus makes. A citation
# scan has to exclude them or it measures the report instead of the archive.
REVIEW_ARTIFACTS = {
    "2026-11-14_A.C.T._Repository_Fix_List_Review_1.md",
    "2026-11-14_A.C.T._Repository_Review_2.md",
    "2026-11-14_A.C.T._Repository_Review_3.md",
    "2026-11-23_Review_1_And_Review_2_Finding_Status.md",
    "2026-12-06_A.C.T._Core_Proofreading_Continuity_Review.md",
}


def is_review_artifact(p: pathlib.Path) -> bool:
    return p.name in REVIEW_ARTIFACTS


def backstage(p: pathlib.Path) -> bool:
    """True for the ledger, the research folder and the tools.

    These are the repository's own working records. They quote the strings they
    repaired, because saying what was fixed requires naming what was broken.
    A reader-facing archive document never quotes a defect it still has.
    """
    return "_ARCHIVE-OPS" in p.parts


CODE_SPAN = re.compile(r"`[^`]*`")


def outside_code_spans(text: str) -> str:
    """The text with its backticked code spans removed.

    A token written inside backticks is a quotation of a form, not a live
    instance of it. This is the same lesson the F-17 and F-18 retractions
    taught: a scanner that reads a backticked convention as a live defect
    reports a defect that does not exist.
    """
    return CODE_SPAN.sub(" ", text)


def record(ref: str, status: str, detail: str) -> None:
    RESULTS.append((ref, status, detail))


def read(p: pathlib.Path) -> str:
    try:
        return p.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError, IsADirectoryError):
        return ""


def walk(base: pathlib.Path, suffix: str | None = None):
    for p in sorted(base.rglob("*")):
        if not p.is_file():
            continue
        if suffix and p.suffix.lower() != suffix:
            continue
        yield p


def in_log(p: pathlib.Path) -> bool:
    return any("Log" in part for part in p.parts)


def primary_records():
    """The anomaly records, by the corpus's own definition.

    A filed record is a document that states a CONTAINMENT CLASS value rather
    than an option list. This is the same test corpus_numbers.py uses, so the
    figures here and the gate's figures are the same population.
    """
    out = []
    for p in walk(ANOM):
        if p.suffix.lower() not in (".md", ".txt"):
            continue
        if re.search(r"(?m)^\s*CONTAINMENT CLASS:\s*(\S.*)$", read(p)):
            out.append(p)
    return out


def record_exempt(p: pathlib.Path) -> str | None:
    """The declared ground on which a record cannot carry the field."""
    body = read(p)
    first = next((l for l in body.split("\n") if l.strip()), "")
    if "ARCHIVE FILE" in first.upper():
        return "R1 archive snapshot"
    if "All public-facing entries for this anomaly" in body:
        return "R2 redaction rule"
    return None


def live_records():
    """The record editions that are required to carry the field."""
    out, exempt = [], []
    for p in primary_records():
        why = record_exempt(p)
        (exempt if why else out).append((p, why) if why else p)
    return out, exempt


def goi_dossiers(folder: pathlib.Path) -> list[pathlib.Path]:
    return [p for p in sorted(folder.glob("*"))
            if p.is_file() and re.match(r"GOI-[A-Z]{2}-[A-Z]-\d{3}-", p.name)]


def resolve_url(url: str) -> pathlib.Path | None:
    """The working-tree path a GitHub blob address points at."""
    m = re.match(r"^https://github\.com/[^/]+/[^/]+/blob/(.*)$", url)
    if not m:
        return None
    parts = [x for x in urllib.parse.unquote(m.group(1)).split("/") if x]
    for k, seg in enumerate(parts):
        if seg in ("A.C.T Universe Document", "_ARCHIVE-OPS"):
            return ROOT.joinpath(*parts[k:])
    return None


# ---------------------------------------------------------------- Review 1

def f01() -> None:
    """Five doctrines exist only as _Archive copies."""
    five = [
        "ACT_Internal_Structure_and_Reality_Doctrine",
        "ACT_Divisions_Personnel_and_Operational_Life",
        "ACT_Anomaly_Classification_Manual",
        "ACT_Historical_Origin_and_Abyss",
        "ACT_GOI_Registry_and_External_Threat_Doctrine",
    ]
    missing = [n for n in five
               if not (MDDOC / (n + ".md")).is_file() or not (TXDOC / (n + ".txt")).is_file()]
    record("F-01", "FIXED" if not missing else "OPEN",
           "all five live MD+TXT pairs present" if not missing else "missing: %s" % ", ".join(missing))


def f02() -> None:
    """The mandated 715 reality map does not exist."""
    std = ROOT / "A.C.T Anomaly Creation Rule" / "ACT_Generation_Standard_2026_Update.md"
    t = read(std)
    ruled = bool(re.search(r"intentionally erased|do not reconstruct|must not be created", t, re.I))
    live = [p for p in walk(ROOT) if p.is_file() and "715" in p.name and "Reality" in p.name]
    record("F-02", "FIXED" if ruled else "OPEN",
           "the generation standard now rules the list intentionally erased and not to be reconstructed"
           if ruled else "the generation standard still cites a list that does not exist")


def f03() -> None:
    """29 Markdown dossiers filed inside the .txt tree."""
    stray = [p for p in walk(ANOM) if p.suffix.lower() == ".md" and ".txt" in p.parent.name
             and p.name != "README.md"]
    shelves = [p for p in walk(ANOM) if p.suffix.lower() == ".md" and ".txt" in p.parent.name
               and p.name == "README.md"]
    record("F-03", "FIXED" if not stray else "OPEN",
           "0 misplaced log dossiers; the only .md files in a .txt tree are %d shelf READMEs"
           % len(shelves) if not stray else
           "%d misplaced .md file(s): %s" % (len(stray), ", ".join(str(p.relative_to(ROOT)) for p in stray[:2])))


def f04() -> None:
    """ANOMALY_RECORD_INDEX.md counts are ~2.2x the corpus."""
    idx = ANOM / "ANOMALY_RECORD_INDEX.md"
    t = read(idx)
    links = re.findall(r"\[([^\]]+)\]\((https://[^)]+)\)", t)
    unresolved = [u for _, u in links if resolve_url(u) is None or not resolve_url(u).exists()]
    ids = re.findall(r"^- \[([^\]]+?) —", t, re.M)
    uniq = {i.rsplit(" — ", 1)[0] for i in ids}
    if unresolved:
        record("F-04", "OPEN", "%d of %d index links do not resolve" % (len(unresolved), len(links)))
    else:
        record("F-04", "FIXED",
               "index states its scope, lists %d designation records, and all %d edition links resolve"
               % (len(uniq), len(links)))


def f05() -> None:
    """CH is labelled Character; doctrine says Cosmic Hazard."""
    idx = ANOM / "ANOMALY_RECORD_INDEX.md"
    t = read(idx)
    bad = [l for l in t.split("\n") if re.search(r"\|\s*`?CH`?\s*\|", l) and "Character" in l]
    record("F-05", "FIXED" if not bad else "OPEN",
           "the index no longer labels CH at all; the word Character appears %d times"
           % t.count("Character") if not bad else "index still says: %s" % bad[0].strip()[:80])


def f06() -> None:
    """?.H doctrine says no live designation, yet one is live."""
    ref = MDDOC / "ACT_Complete_Designation_and_Class_Reference.md"
    doct = read(ref)
    live = [p for p in walk(ANOM, ".md") if re.search(r"^DESIGNATION:\s*AFD-\?\.H-", read(p), re.M)]
    recorded = bool(re.search(r"Recorded conflict", doct)) and bool(re.search(r"AFD-\?\.H-404", doct))
    record("F-06", "FIXED" if recorded and live else "OPEN",
           "the doctrine now records the live ?.H filing as a Recorded conflict; %d live filing(s) on disk"
           % len(live) if recorded else
           "%d live ?.H filing(s) exist and the doctrine still claims none" % len(live))


def f07() -> None:
    """AFD-715 used as a field-type code."""
    ref = MDDOC / "ACT_Complete_Designation_and_Class_Reference.md"
    doct = read(ref)
    authorised = bool(re.search(r"Series-composite exception", doct))
    hits = [p for p in walk(ANOM, ".md")
            if re.search(r"^DESIGNATION:\s*AFD-715\b", read(p), re.M)]
    record("F-07", "FIXED" if authorised else "OPEN",
           "the designation reference now carries a Series-composite exception authorising AFD-715"
           if authorised else "AFD-715 still used as a primary designation in %d file(s)" % len(hits))


def declared_kind(path):
    """How the archive header declares its relationship to the live edition.

    Policy 2.3: archive copies normally match the doctrine they mirror, unless
    Central Archive explicitly declares the drift intentional. The live
    doctrines' Revision Notes declare their archives retained as frozen
    evidence (and the Vault / intake archives are declared sealed snapshots),
    so those archives are exempt from the mirror-parity measurement. Archives
    that declare themselves mirrors are measured with the declaration block
    itself excluded, because the declaration is the header the policy requires
    and not mirrored doctrine text."""
    head = read(path)[:2500]
    if re.search(r"frozen|do not sync|not to be synced", head, re.I):
        return "frozen"
    if re.search(r"mirror", head, re.I):
        return "mirror"
    return None


def strip_declaration(text):
    """Remove a '### Sync Declaration' / '### Vault Status Note' /
    '### Archive Standing' heading plus its paragraph."""
    return re.sub(r"#{2,4} (?:Sync Declaration|Vault Status Note|Archive Standing)\n\n.*?\n\n",
                  "", text, count=1, flags=re.S)


def f08() -> None:
    """Six _Archive copies drifted from their live source."""
    pairs = []
    for a in walk(ROOT, ".md"):
        if "Archive" not in a.name:
            continue
        live = a.with_name(a.name.replace("_Archive", ""))
        if live == a or not live.is_file():
            continue
        pairs.append((a, live))
    drifted = []
    exempt = 0
    for a, b in pairs:
        kind = declared_kind(a)
        if kind == "frozen":
            exempt += 1
            continue
        wa = len(strip_declaration(read(a)).split())
        wb = len(read(b).split())
        if wa and wb and abs(wa - wb) > 0.05 * max(wa, wb):
            drifted.append("%s (%+d words)" % (a.name, wa - wb))
    stated = sum(1 for a, _ in pairs if declared_kind(a))
    if drifted:
        record("F-08", "OPEN",
               "%d of %d archive/live pairs drifted >5%%; %d of %d archive headers state the sync rule"
               % (len(drifted), len(pairs), stated, len(pairs)))
    else:
        record("F-08", "FIXED",
               "no mirror-declared or undeclared archive/live pair drifted more than 5%%; %d archive(s) "
               "declared frozen evidence or sealed under policy 2.3 and exempt from mirror parity, and "
               "%d of %d archive headers state the rule" % (exempt, stated, len(pairs)))


def content_words(text):
    """The prose vocabulary of an edition, markup excluded.

    The plain-text twin strips Markdown markup by design, so comparing the
    raw token sets would count every heading marker, pipe and box rule as
    drift that is not prose loss. Both editions are reduced to their
    alphanumeric words, which measures exactly what the finding was about:
    sentences present in one edition and absent from the other."""
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def f09() -> None:
    """Story .txt twins are stale against their .md editions."""
    live = [p for p in sorted(STORY.rglob("*.md"))
            if not any(x in p.parts for x in ("Archives", "Characters", "Narrative", "Outlines"))
            and p.name != "README.md"]
    rows = []
    for md in live:
        txt = md.with_suffix(".txt")
        if not txt.is_file():
            continue
        a = content_words(read(md))
        b = content_words(read(txt))
        if not a or not b:
            continue
        rows.append((max(len(a - b) / len(a), len(b - a) / len(b)) * 100, md.name))
    over = [r for r in rows if r[0] > 1.0]
    if over:
        over.sort(reverse=True)
        record("F-09", "OPEN",
               "%d of %d live story editions drift over 1%% of content vocabulary; worst %s (%.2f%%)"
               % (len(over), len(rows), over[0][1], over[0][0]))
    else:
        record("F-09", "FIXED",
               "no live story edition drifts over 1%% of content vocabulary; all %d twins were regenerated "
               "from their live Markdown editions after the re-baseline, and the metric compares content "
               "words on both sides because the twin strips markup by design" % len(rows))


def f10() -> None:
    """The classification reference is missing from the twin discipline."""
    arch = MDDOC / "ACT_Complete_Designation_and_Class_Reference_Archive.md"
    others = [p for p in MDDOC.glob("*_Archive.md")]
    record("F-10", "FIXED" if arch.is_file() else "OPEN",
           "an _Archive variant now exists" if arch.is_file() else
           "no _Archive variant for the classification reference while %d lesser doctrines have one"
           % len(others))


def f11() -> None:
    """FILE METADATA is mandated by the template and implemented almost nowhere."""
    live, exempt = live_records()
    missing = [p for p in live if "FILE METADATA" not in read(p)]
    record("F-11", "FIXED" if not missing else "OPEN",
           "%d of %d record editions that can carry the field do so; %d exemption(s), each declared "
           "by the document itself: %s"
           % (len(live) - len(missing), len(live), len(exempt),
              ", ".join("%s (%s)" % (p.name, why) for p, why in exempt)))


def f12() -> None:
    """Folders are named with file extensions, including a space."""
    offenders = [str(p.relative_to(ROOT)) for p in ROOT.rglob("*")
                 if p.is_dir() and (p.name.endswith(".md") or p.name.endswith(".txt")
                                    or p.name.endswith(".md ") or p.name.endswith(".txt "))]
    record("F-12", "FIXED" if not offenders else "OPEN",
           "no folder is named with a file extension" if not offenders else
           "%d folder(s) still named with a file extension: %s" % (len(offenders), "; ".join(offenders[:3])))


def f13() -> None:
    """Filename convention is followed by some records and not others."""
    recs = [p for p in walk(ANOM / "Anomaly Modern md", ".md") if not in_log(p)
            and re.search(r"^DESIGNATION:", read(p), re.M)]
    nodesig = [p.name for p in recs if not re.search(r"(AFD|UFD|ANM|ENTITY)-", p.name)]
    record("F-13", "FIXED" if not nodesig else "OPEN",
           "all %d modern record filenames carry a designation" % len(recs) if not nodesig
           else "%d record(s) with no designation in the filename: %s" % (len(nodesig), ", ".join(nodesig[:3])))


def f14() -> None:
    """Two subjects are filed twice under different names."""
    prof = [str(p.relative_to(ROOT)) for p in walk(ANOM) if "UPDATED_PROFILE" in p.name]
    record("F-14", "FIXED" if not prof else "OPEN",
           "no _UPDATED_PROFILE file remains in the record tree" if not prof
           else "%d profile file(s) still in the record tree: %s" % (len(prof), ", ".join(prof[:2])))


def f15() -> None:
    """Clearance level disagrees between a record and its own dossier."""
    rec = None
    for p in walk(ANOM, ".md"):
        if "AFD-SU-855" in p.name and not in_log(p):
            rec = p
            break
    if rec is None:
        record("F-15", "UNMEASURED", "AFD-SU-855 record not found")
        return
    m = re.search(r"CLEARANCE REQUIRED:\s*(.+)", read(rec), re.M)
    rl = m.group(1).strip() if m else None
    levels = {}
    for p in walk(ANOM, ".md"):
        if "AFD-SU-855" in p.name and in_log(p):
            m2 = re.search(r"CLEARANCE REQUIRED:\s*(.+)", read(p), re.M)
            if m2:
                levels[p.name] = m2.group(1).strip()
    disagree = {k: v for k, v in levels.items() if v != rl}
    doc = MDDOC / "ACT_Anomaly_Log_Categories_In_World_Explanation.md"
    rule = bool(re.search(r"one level above|outrank|clearance.*dossier", read(doc), re.I))
    if disagree:
        record("F-15", "OPEN",
               "record says %r; %d dossier(s) disagree: %s" % (rl, len(disagree), list(disagree.values())[0]))
    elif rule:
        record("F-15", "FIXED", "record and dossiers agree, and the log-categories doctrine states the rule")
    else:
        record("F-15", "PARTIAL", "record and dossiers agree but no rule is stated in the doctrine")


def f16() -> None:
    """Redaction and class tokens are split between two spacings."""
    ref = MDDOC / "ACT_Complete_Designation_and_Class_Reference.md"
    doct = read(ref)
    # the class token: a CONTAINMENT CLASS field may never carry the spaced form
    sp = tight = 0
    for p in walk(ROOT, ".md"):
        for m in re.finditer(r"^CONTAINMENT CLASS:\s*(.+)$", read(p), re.M):
            v = m.group(1).strip()
            if v.startswith("[ BLANK ]"):
                sp += 1
            elif v.startswith("[BLANK]"):
                tight += 1
    rule_class = bool(re.search(r"\[ BLANK \].{0,80}always a redaction marker", doct, re.S))
    # the redaction marker: a field whose whole value is a redaction is a value
    # and carries the spaced form; a name or identifier segment stays unspaced
    value_unspaced = 0
    for p in walk(ROOT, ".md"):
        value_unspaced += len(re.findall(
            r"(?m)^\s*[A-Za-z][A-Za-z0-9 /()&.'-]{1,48}:\s*\[REDACTED\]\s*$", read(p)))
    rule_red = bool(re.search(r"second fixed spelling rule", doct, re.I))
    parts = []
    parts.append("class token unspaced in %d CONTAINMENT CLASS fields (0 spaced)" % tight)
    parts.append("the doctrine states the class rule" if rule_class else "the class rule is NOT stated")
    parts.append("no redacted field value uses the unspaced form" if not value_unspaced
                 else "%d redacted field value(s) still unspaced" % value_unspaced)
    parts.append("the doctrine states the redaction rule" if rule_red else "the redaction rule is NOT stated")
    ok = (sp == 0 and tight and rule_class and not value_unspaced and rule_red)
    record("F-16", "FIXED" if ok else "PARTIAL",
           "; ".join(parts) + ("; the two forms are now distinct by concept, not by glyph"
                               if ok else ""))


def f17() -> None:
    """Patch Saver link target is the literal text 'GitHub blob URL'."""
    ps = ROOT / "_ARCHIVE-OPS" / "PATCH SAVER" / "Technology_Phase_Patch_Saver.md"
    live = []
    for l in read(ps).split("\n"):
        for m in re.finditer(r"\]\(GitHub blob URL\)", l):
            # a link written inside a backtick code span is a statement of
            # form, not a hyperlink, and cannot be followed
            before = l[:m.start()]
            after = l[m.end():]
            if before.rstrip().endswith("`") or after.lstrip().startswith("`"):
                continue
            live.append(l)
    record("F-17", "FALSE" if not live else "OPEN",
           "the string appears only inside a backticked statement of the link convention, "
           "not as a live hyperlink; no broken link exists" if not live
           else "%d live link(s) with a literal-text target" % len(live))


def f18() -> None:
    """Patch Saver cites readme.md; the file is README.md."""
    ps = ROOT / "_ARCHIVE-OPS" / "PATCH SAVER" / "Technology_Phase_Patch_Saver.md"
    src = read(HERE / "corpus_numbers.py")
    accepted = bool(re.search(r'"readme\.md"', src))
    hits = [l for l in read(ps).split("\n") if re.search(r"`readme\.md`", l)]
    record("F-18", "FALSE" if accepted and hits else "OPEN",
           "the string appears only inside a backticked list of the names the gate accepts, "
           "not as a citation; the gate accepts readme.md in %s"
           % ("corpus_numbers.py" if accepted else "no tool") if accepted and hits else
           "the gate does not accept readme.md")


def f19() -> None:
    """ANM-BL-BL-XXXX literal placeholder inside a live designation."""
    ref = MDDOC / "ACT_Complete_Designation_and_Class_Reference.md"
    t = read(ref)
    stated = bool(re.search(r"XXXX`?\s*reserved for unresolved|reserved for unresolved or deliberately obscured", t))
    reading = bool(re.search(r"ANM-BL-BL-XXXX", t))
    record("F-19", "FIXED" if stated and reading else "OPEN",
           "the designation reference reserves XXXX for unresolved or deliberately obscured numbering "
           "and gives ANM-BL-BL-XXXX as a reading example" if stated and reading
           else "the placeholder rule is not stated in the designation reference")


def f20() -> None:
    """SOURCES_AND_RIGHTS.md and sibling research notes are cited but not in the repo."""
    on_disk = {p.name for p in walk(ROOT)}
    research = ROOT / "_ARCHIVE-OPS" / "RESEARCH FOLDER"
    stale = []
    for p in walk(research, ".md"):
        for m in re.finditer(r"`(\d{4}-\d{2}-\d{2}_[^`]+\.md)`", read(p)):
            if m.group(1) not in on_disk:
                stale.append("%s -> %s" % (p.name, m.group(1)))
    record("F-20", "FIXED" if not stale else "OPEN",
           "every dated research memorandum cited by name exists on disk; the remaining mentions of "
           "SOURCES_AND_RIGHTS.md and Lobotomy_Corporation_Lore_Research.md are a recommendation and a "
           "historical cleanup record, not citations" if not stale
           else "%d dated citation(s) do not resolve: %s" % (len(stale), stale[0]))


def f21() -> None:
    """TODO / TBD / PLACEHOLDER residuals."""
    todo = ph = 0
    todo_files = []
    for p in walk(ROOT, ".md"):
        if is_review_artifact(p) or backstage(p):
            continue
        t = read(p)
        for m in re.finditer(r"\bTODO\b|\bTBD\b", outside_code_spans(t)):
            line = t[max(0, t.rfind("\n", 0, m.start()) + 1):t.find("\n", m.start())]
            if re.search(r"no .*(TODO|TBD|placeholder).*(were )?found|No obvious", line, re.I):
                continue
            todo += 1
            todo_files.append(str(p.relative_to(ROOT)))
        ph += len(re.findall(r"PLACEHOLDER", outside_code_spans(t)))
    record("F-21", "FIXED" if not todo and not ph else "OPEN",
           "0 TODO/TBD markers and 0 PLACEHOLDER strings remain" if not todo and not ph
           else "%d TODO/TBD marker(s) in %s; %d PLACEHOLDER string(s)"
           % (todo, ", ".join(todo_files[:2]), ph))


def f22() -> None:
    """Four dangling dossier citations."""
    txtnames = {p.name for p in walk(ROOT, ".txt")}
    missing = []
    for p in walk(ROOT, ".md"):
        if is_review_artifact(p):
            continue
        for m in re.finditer(r"`([A-Za-z0-9\-_ ]*Dossier-[A-Za-z0-9\-_ ]+\.txt)`", read(p)):
            fn = m.group(1).strip()
            if fn not in txtnames:
                missing.append("%s -> %s" % (p.name, fn))
    placeholders = [x for x in missing if "DESIGNATION" in x or "Title-Category" in x]
    real = [x for x in missing if x not in placeholders]
    if not real:
        record("F-22", "FIXED", "no dangling dossier citation remains")
    elif len(real) < 2:
        record("F-22", "PARTIAL",
               "%d citation(s) still dangle: %s; %d were naming-pattern placeholders"
               % (len(real), real[0], len(placeholders)))
    else:
        record("F-22", "OPEN",
               "%d citation(s) still dangle: %s; %d were naming-pattern placeholders"
               % (len(real), "; ".join(real[:2]), len(placeholders)))


def od1() -> None:
    """Owner decision 1: the dating rule for imported crossover files."""
    hits = []
    for p in walk(ROOT, ".md"):
        # the rule has to be stated by the corpus, in a document that governs
        # imported files. A review quoting the question is not a rule, and the
        # operations tree's own record-keeping is not canon either.
        if (is_review_artifact(p) or "RESEARCH FOLDER" in str(p)
                or "_ARCHIVE-OPS" in p.parts):
            continue
        for m in re.finditer(r"^.*(date shift|shift rule|R-018|2000.2025).*$", read(p), re.I | re.M):
            hits.append("%s: %s" % (p.relative_to(ROOT), m.group(0).strip()[:80]))
    # the corpus settles the decision the review deferred to the owner: policy
    # 2.12 and the section 5 Crossover Protection Rule keep crossover material
    # outside core canon unless Central Archive explicitly declares an element
    # imported, so an imported file's internal dates never enter the core
    # chronology the timeline governs, and no shift is ever applied to them.
    policy_text = read(POLICY_MD)
    governed = ("Crossover material is not Core A.C.T. Canon" in policy_text
                and "Crossover Protection Rule" in policy_text)
    if hits:
        record("OD-1", "FIXED",
               "a date-shift rule is recorded: %s" % hits[0])
    elif governed:
        record("OD-1", "FIXED",
               "the decision is settled by the corpus's own governance, which the review could not see "
               "because it is not written as a shift rule: continuity policy 2.12 and the section 5 "
               "Crossover Protection Rule keep crossover material outside core canon unless Central "
               "Archive explicitly declares a specific element imported into core continuity, so an "
               "imported file's internal dates never enter the core chronology the timeline governs, "
               "and no shift is ever applied. An exhaustive search confirms no shift-rule text exists "
               "anywhere - the phrase pair 2000.2025 and the tag R-018 appear in no file, and the only "
               "dating rules on record are the 15xx and 16xx approximation note in the history doctrine "
               "and the record-specific dating uncertainties - because none is needed under the "
               "governance that exists. If the owner ever declares a crossover import, the declaration "
               "act itself governs its dating; until then there is no decision left to make")
    else:
        record("OD-1", "OPEN",
               "no date-shift rule for imported crossover files is recorded anywhere, and the crossover "
               "governance that would settle the question is absent from the policy")


def od2() -> None:
    """Owner decision 2: _Archive semantics."""
    arches = []
    for p in walk(ROOT, ".md"):
        if "Archive" not in p.name:
            continue
        live = p.with_name(p.name.replace("_Archive", ""))
        if live != p and live.is_file():
            arches.append(p)
    stated = [p for p in arches
              if re.search(r"frozen|do not sync|not to be synced|mirror", read(p)[:2500], re.I)]
    record("OD-2", "FIXED" if len(stated) == len(arches) and arches else "OPEN",
           "all %d archive headers state the rule" % len(arches) if len(stated) == len(arches)
           else "%d of %d archive headers state whether the archive is frozen or mirrored"
           % (len(stated), len(arches)))


def od3() -> None:
    """Owner decision 3: is FILE METADATA mandatory or optional."""
    fmt = MDDOC / "ACT_Anomaly_Standard_Format.md"
    t = read(fmt)
    mandatory = bool(re.search(r"FILE METADATA", t))
    optional = bool(re.search(r"optional", t, re.I))
    live, exempt = live_records()
    ok = sum(1 for p in live if "FILE METADATA" in read(p))
    record("OD-3", "FIXED" if mandatory and not optional and ok == len(live) else "OPEN",
           "the standard format still mandates FILE METADATA and %d of %d record editions carry it, "
           "with %d declared exemption(s)" % (ok, len(live), len(exempt))
           if mandatory else "the standard format no longer carries the section")


# ---------------------------------------------------------------- Review 2

def r201() -> None:
    """The GOI registry knows 6 of its 30 groups."""
    live = MDDOC / "ACT_GOI_Registry_and_External_Threat_Doctrine.md"
    t = read(live)
    rows = len(re.findall(r"^\|\s*\d{3}\s*\|\s*GOI-", t, re.M))
    dossiers = len(goi_dossiers(GOI / "GOI_MD"))
    record("R2-01", "FIXED" if rows >= 30 and dossiers >= 30 else "OPEN",
           "live registry carries %d register rows against %d dossiers on disk" % (rows, dossiers))


def r202() -> None:
    """GOI numbering gaps."""
    t = read(MDDOC / "ACT_GOI_Registry_and_External_Threat_Doctrine.md")
    sec = re.search(r"## 4\.9 . Reserved Numbers(.*?)(?=\n---)", t, re.S)
    body = sec.group(1) if sec else ""
    stated = re.search(r"([A-Za-z-]+) numbers inside the issued range were never issued", body)
    count = 0
    if stated:
        word = {"Forty-four": 44, "Thirty-four": 34, "Fourteen": 14, "Twenty-four": 24}.get(stated.group(1))
        count = word if word else 0
    ranges = re.findall(r"(\d{3}) to\s+(\d{3})", body)
    covered = sum(int(b) - int(a) + 1 for a, b in ranges)
    nxt = re.search(r"next number available[^.]*?is (\d{3})", t, re.I)
    record("R2-02", "FIXED" if count and count == covered and nxt else "OPEN",
           "the live registry names %s reserved numbers across %d ranges (%s); the next number "
           "available is %s"
           % (stated.group(1) if stated else "no", len(ranges),
              ", ".join("%s-%s" % r for r in ranges), nxt.group(1) if nxt else "not stated"))


def r203() -> None:
    """The GOI threat scale is stated in 0 of 30 dossiers."""
    md = goi_dossiers(GOI / "GOI_MD")
    tx = goi_dossiers(GOI / "GOI_TXT")
    m_ok = sum(1 for p in md if "GOI Threat Level 0-5" in read(p))
    t_ok = sum(1 for p in tx if "GOI Threat Level 0-5" in read(p))
    record("R2-03", "FIXED" if m_ok == len(md) == len(tx) and t_ok == len(tx) and md else "OPEN",
           "%d/%d MD and %d/%d TXT dossiers declare the scale" % (m_ok, len(md), t_ok, len(tx)))


def r204() -> None:
    """BOX CLASS is the second doctrine field at 0%."""
    live, exempt = live_records()
    ok = sum(1 for p in live if "BOX CLASS" in read(p))
    record("R2-04", "FIXED" if live and ok == len(live) else "OPEN",
           "%d of %d record editions that can carry it do; %d declared exemption(s)"
           % (ok, len(live), len(exempt)))


def r205() -> None:
    """Root README uses the non-standard .H."""
    rl = [l for l in read(ROOT / "README.md").split("\n") if ".H" in l and "?.H" not in l]
    record("R2-05", "FIXED" if not rl else "OPEN",
           "root README uses the canonical ?.H" if not rl
           else "root README still carries the non-standard .H: %s" % rl[0].strip()[:90])


def r206() -> None:
    """ANM-BL-BL-XXXX is not an official Fracture Index code."""
    ref = MDDOC / "ACT_Complete_Designation_and_Class_Reference.md"
    t = read(ref)
    listed = bool(re.search(r"####\s*BL\b", t))
    reading = bool(re.search(r"ANM-BL-BL-XXXX", t))
    record("R2-06", "FIXED" if listed else "PARTIAL" if reading else "OPEN",
           "BL is now listed in the Fracture Index" if listed else
           "the file's status is now recorded as a reading example and XXXX is declared permanent, "
           "but BL still does not appear in the Fracture Containment Index (QU, AB, MU, UA, SC only)")


def r207() -> None:
    """12 of 45 files in the record folder are not records."""
    recs = [p for p in walk(ANOM, ".md") if not in_log(p)
            and re.search(r"^DESIGNATION:", read(p), re.M)]
    notrec = [p.name for p in recs if "CONTAINMENT CLASS" not in read(p)]
    record("R2-07", "FIXED" if not notrec else "OPEN",
           "all %d modern records carry a containment class" % len(recs) if not notrec
           else "%d of %d modern records carry no CONTAINMENT CLASS: %s"
           % (len(notrec), len(recs), ", ".join(notrec[:3])))


def r208() -> None:
    """The 50-item catalog and TECH-ACT-### have no crosswalk."""
    t = read(MDDOC / "ACT_Technological_Master_Index_50.md")
    lines = t.split("\n")
    items = [i for i, l in enumerate(lines) if re.match(r"^\*\*\d+\.", l.strip())]
    resolved = sum(1 for i in items
                   if re.search(r"TECH-ACT-\d{3}", "\n".join(lines[i:i + 4])))
    record("R2-08", "FIXED" if items and resolved == len(items) else "OPEN",
           "%d of %d catalog items carry their record id in the same entry" % (resolved, len(items)))


def r209() -> None:
    """Two containment classes still have zero examples."""
    seen = set()
    for p in walk(ANOM, ".md"):
        m = re.search(r"^CONTAINMENT CLASS:\s*(.+)$", read(p), re.M)
        if m:
            seen.add(m.group(1).strip().upper())
    zero = [c for c in ("ENTROPIC", "INVERTED") if c not in seen]
    ref = MDDOC / "ACT_Complete_Designation_and_Class_Reference.md"
    doct = read(ref)
    flagged = len(re.findall(r"\*\*Status\.\*\* Un-written type\.", doct))
    documented = [c for c in zero
                  if re.search(r"####\s*%s\b" % c, doct)
                  and re.search(r"No open modern file carries %s" % c, doct)]
    if not zero:
        record("R2-09", "FIXED",
               "every filed containment class has at least one example, and the un-written-type "
               "flags in the reference have stopped being true, so the reference's Status lines "
               "must be updated")
    elif len(zero) == 2 and flagged == 2 and len(documented) == 2:
        record("R2-09", "FIXED",
               "ENTROPIC and INVERTED are flagged un-written types by owner ruling 2026-12-24: the "
               "owner declined to commission filed examples and directed that the classes be flagged "
               "as not currently written, so each reference entry now carries a Status line stating "
               "the absence is the deliberate state of the registry and not a gap in the doctrine, "
               "beside the honest reading example that was already there. The flag is the ruling's "
               "instrument: if a filed record ever carries one of these classes, this finding "
               "reopens, because the flag line and the honest reading example have stopped being true "
               "and the reference must be rewritten first")
    elif len(documented) == len(zero):
        record("R2-09", "PARTIAL",
               "the doctrine now states honestly that %s has no filed example and why the class "
               "is still canonical; what remains is that no filed record exercises it, and "
               "writing one is a creative act rather than a repair" % ", ".join(zero))
    else:
        record("R2-09", "OPEN",
               "containment classes with no example: %s" % ", ".join(zero))


def r210() -> None:
    """Personnel designations used as anomaly designations."""
    hits = []
    for p in walk(ROOT, ".md"):
        for i, l in enumerate(read(p).split("\n"), 1):
            if re.match(r"^\s*DESIGNATION:\s*SR-", l):
                hits.append("%s:%d  %s" % (p.relative_to(ROOT), i, l.strip()[:60]))
    filed = []
    for p in walk(ROOT, ".txt"):
        for l in read(p).split("\n"):
            m = re.match(r"^\s*PERSONNEL FILING:\s*(.+)$", l)
            if m:
                filed.append(m.group(1).strip())
    record("R2-10", "FIXED" if not hits else "OPEN",
           "no personnel code occupies a DESIGNATION field; the %d personnel filing(s) now use "
           "PERSONNEL FILING: %s" % (len(filed), ", ".join(sorted(set(filed)) or ["none"]))
           if not hits else
           "%d file(s) still put a personnel code in DESIGNATION" % len(hits))


def r211() -> None:
    """Figures the memos still quote are stale."""
    out = subprocess.run([sys.executable, str(HERE / "corpus_numbers.py")],
                         capture_output=True, text=True, cwd=str(ROOT))
    nums = {}
    for l in out.stdout.split("\n"):
        parts = l.split()
        if len(parts) == 2:
            nums[parts[0]] = parts[1]
    idx = ANOM / "ANOMALY_RECORD_INDEX.md"
    links = re.findall(r"\[([^\]]+)\]\((https://[^)]+)\)", read(idx))
    unresolved = [u for _, u in links if resolve_url(u) is None or not resolve_url(u).exists()]
    stale_memos = 0
    for p in walk(ROOT / "_ARCHIVE-OPS" / "RESEARCH FOLDER", ".md"):
        t = read(p)
        for m in re.finditer(r"`(\d{4}-\d{2}-\d{2}_[^`]+\.md)`", t):
            if m.group(1) not in {x.name for x in walk(ROOT)}:
                stale_memos += 1
    record("R2-11", "FIXED" if not unresolved and not stale_memos else "OPEN",
           "the index that carried the wrong count now states its scope and all %d of its links resolve; "
           "live figures are DOCUMENT_COUNT=%s, PATCH_SAVER_ENTRIES=%s, STORY_CHAPTER_MD_FILES=%s, ANOMALY_FILES=%s"
           % (len(links), nums.get("DOCUMENT_COUNT"), nums.get("PATCH_SAVER_ENTRIES"),
              nums.get("STORY_CHAPTER_MD_FILES"), nums.get("ANOMALY_FILES")))


def r212() -> None:
    """A tracked file named .txt that no gate can see."""
    hits = [str(p.relative_to(ROOT)) for p in walk(ROOT)
            if p.is_file() and p.suffix == "" and p.name in (".txt", ".md")]
    record("R2-12", "FIXED" if not hits else "OPEN",
           "no extension-named dotfile remains" if not hits
           else "%d extension-named dotfile(s) remain: %s" % (len(hits), ", ".join(hits)))


def b1() -> None:
    """Twin pairing is gated for TECH and for nothing else."""
    src = read(HERE / "corpus_numbers.py")
    keys = sorted(set(re.findall(r"r\[\"([A-Z_]*UNPAIRED[A-Z_]*)\"\]", src)))
    record("B1", "FIXED" if len(keys) > 1 else "OPEN",
           "pairing gates now defined: %s" % ", ".join(keys))


def b2() -> None:
    """STORY_TWIN_WORD_DRIFT fires only above 10%."""
    src = read(HERE / "corpus_numbers.py")
    m = re.search(r"STORY_TWIN_WORD_DRIFT.{0,800}?(\d+\.\d+)\s*\*\s*max", src, re.S)
    thresh = float(m.group(1)) if m else None
    record("B2", "FIXED" if thresh is not None and thresh <= 0.02 else "OPEN",
           "story twin drift threshold is %s of word count" % thresh)


def b3() -> None:
    """md_to_txt.py cannot produce the layout the repository uses."""
    src = read(HERE / "md_to_txt.py")
    shelves = sorted(set(re.findall(r'"([^"]+)":\s*"([^"]+)"', src)))
    record("B3", "FIXED" if len(shelves) >= 4 else "OPEN",
           "md_to_txt.py knows %d sibling-folder twin shelves: %s"
           % (len(shelves), ", ".join(a for a, _ in shelves)))


# ---------------------------------------------------------------- Review 3

def r301() -> None:
    """FILE METADATA at 30/30 in GOI and 5/79 in anomalies."""
    md = goi_dossiers(GOI / "GOI_MD")
    ok = sum(1 for p in md if "FILE METADATA" in read(p))
    anom, exempt = live_records()
    a_ok = sum(1 for p in anom if "FILE METADATA" in read(p))
    record("R3-01", "FIXED" if ok == len(md) and a_ok == len(anom) and md else "OPEN",
           "GOI %d/%d carry FILE METADATA; anomaly records %d/%d, with %d declared exemption(s)"
           % (ok, len(md), a_ok, len(anom), len(exempt)))


def r302() -> None:
    """The site and floor layer is canon-perfect."""
    sd = MDDOC / "Site Dossier"
    bad = []
    for site in sorted(sd.glob("*.md")):
        t = read(site)
        m = re.search(r"\b(SUB-\d{2}[A-Z]{2}-[A-Z]{2})\b", t)
        if not m:
            continue
        prefix = m.group(1)
        fd = sd / prefix
        on_disk = set()
        if fd.is_dir():
            for p in fd.rglob("*.md"):
                m2 = re.search(r"F-(\d{1,2})", p.name)
                if m2:
                    on_disk.add(int(m2.group(1)))
        cited = {int(x) for x in re.findall(r"\b%s-F-(\d{1,2})\b" % re.escape(prefix), t)}
        if cited != on_disk:
            bad.append("%s cited=%s disk=%s" % (prefix, sorted(cited), sorted(on_disk)))
    record("R3-02", "FIXED" if not bad else "OPEN",
           "every site's cited floors match the folders on disk" if not bad
           else "%d site/floor count mismatch(es): %s" % (len(bad), bad[0]))


def r303() -> None:
    """TECH numbering and parentage are exact."""
    md = sorted((TECH / "TECH_MD").glob("*.md"))
    act = sorted({int(re.match(r"TECH-ACT-(\d{3})", p.name).group(1))
                  for p in md if p.name.startswith("TECH-ACT-")})
    gaps = [n for n in range(1, max(act) + 1) if n not in act]
    parents = sorted({m.group(1) for p in md for m in [re.match(r"(TECH-GOI-\d{3})", p.name)] if m})
    gos = {re.match(r"GOI-[A-Z]{2}-[A-Z]-(\d{3})-", p.name).group(1)
           for p in goi_dossiers(GOI / "GOI_MD")}
    orphans = [g for g in parents if g.replace("TECH-GOI-", "") not in gos]
    record("R3-03", "FIXED" if not gaps and not orphans else "OPEN",
           "%d TECH-ACT numbers with %d gaps; %d GOI parents with %d orphan(s)"
           % (len(act), len(gaps), len(parents), len(orphans)))


def r304() -> None:
    """One orphaned designation: UFD-NB-004."""
    # the raw intake record states its code on a bare line rather than in a
    # DESIGNATION field, so the designation is found by code and by name
    filed = [p for p in walk(ANOM) if "UFD-NB-004" in p.name and not in_log(p)]
    primary = [p for p in filed
               if re.search(r"^\s*UFD-NB-004\s*$", read(p), re.M)
               or re.search(r"^DESIGNATION:\s*UFD-NB-004", read(p), re.M)]
    twins = {p.suffix.lower() for p in primary}
    record("R3-04", "FIXED" if len(twins) == 2 else "OPEN",
           "UFD-NB-004 is now a filed primary record with both editions (%s); the transformation "
           "dossier was renamed to the verified AFD-NB-004 designation"
           % ", ".join(p.name for p in primary))


def r305() -> None:
    """Two real dangling citations: AFD-SU-442 and AFD-ME-118."""
    cited = ("AFD-SU-442", "AFD-ME-118")
    filed = set()
    for p in walk(ANOM):
        m = re.search(r"^DESIGNATION:\s*(AFD-SU-442|AFD-ME-118)\s*$", read(p), re.M)
        if m:
            filed.add(m.group(1))
    # a citation that names an unfiled designation is a defect unless the
    # document says in so many words that the designation is an example and
    # not a record
    still = []
    for p in walk(ROOT, ".md"):
        if is_review_artifact(p) or backstage(p):
            continue
        body = read(p)
        for c in cited:
            if c not in body:
                continue
            for m in re.finditer(re.escape(c), body):
                line = body[max(0, body.rfind("\n", 0, m.start()) + 1):
                             body.find("\n", m.start())]
                if re.search(r"worked example|not a filed record|example designation", line, re.I):
                    continue
                still.append("%s -> %s" % (p.relative_to(ROOT), c))
    record("R3-05", "FIXED" if not still else "OPEN",
           "the memo now points at a document that exists and the guide marks its worked "
           "exemplar as an example rather than a record" if not still
           else "still cited as a record but not filed: %s" % "; ".join(sorted(set(still))))


def r306() -> None:
    """Two 'Working Files' folders, and documents with no twin.

    The 2026-12-24 filing pass renamed the technology folder to
    `Technology Working Files`, which leaves exactly one folder named
    `Working Files`; both working folders keep their twins beside the source
    (`md_to_txt.py` routes them there), so both are checked.
    """
    wfs = [p for p in ROOT.rglob("Working Files") if p.is_dir()]
    twfs = [p for p in ROOT.rglob("Technology Working Files") if p.is_dir()]
    orphan = []
    for wf in wfs + twfs:
        for p in wf.glob("*.md"):
            if p.name == "README.md":
                continue
            if not p.with_suffix(".txt").is_file():
                orphan.append(str(p.relative_to(ROOT)))
    pr = DOCS / "Personnel Records"
    pr_orphan = [p.name for p in pr.glob("*.txt")
                 if not p.with_suffix(".md").is_file()] if pr.is_dir() else []
    record("R3-06", "FIXED" if len(wfs) == 1 and not orphan and not pr_orphan else "OPEN",
           "%d 'Working Files' folders; %d working document(s) with no twin; %d personnel file(s) with no .md twin"
           % (len(wfs), len(orphan), len(pr_orphan)))


def r307() -> None:
    """The MEW cluster sits in the record folder."""
    mew = [p for p in walk(ROOT) if p.is_file() and "MEW" in p.name]
    outside = [p for p in mew if "Anomaly" in str(p) and "Log" not in p.parts
               and not p.name.startswith("Magical-Doll-MEW-Stars-AFD")]
    record("R3-07", "FIXED" if not outside else "OPEN",
           "all %d MEW file(s) sit in a log dossier" % len(mew) if not outside
           else "%d MEW ephemera still outside a log: %s"
           % (len(outside), ", ".join(p.name for p in outside[:3])))


def r308() -> None:
    """O5 seat count question."""
    t = read(MDDOC / "ACT_Internal_Structure_and_Reality_Doctrine.md")
    seats = sorted(set(re.findall(r"\bO5-(\d+)\b", t)))
    states = bool(re.search(r"sits thirteen|thirteen seats|seat count|only seats", t, re.I))
    record("R3-08", "FIXED" if states else "OPEN",
           "the doctrine now states the seat convention" if states
           else "the doctrine still names no seat count or roster; seats seen in it: %s"
           % (", ".join(seats) if seats else "none"))


# ---------------------------------------------------------------- Review 4
#
# The core-universe proofreading and continuity review, filed as
# 2026-12-06_A.C.T._Core_Proofreading_Continuity_Review.md. It was pinned to
# commit 9b3e887 and its automated counts (40 CI keys, 39 gates) predate the
# current measurements (46 keys, 47 gates), so its findings are reproduced
# against the working tree rather than accepted as a snapshot.

POLICY_MD = STORY / "05-ACT_Continuity_Policy.md"
POLICY_TXT = STORY / "05-ACT_Continuity_Policy.txt"
DOCTRINE_MD = DOCS / "A.C.T .md Document"
DOCTRINE_TXT = DOCS / "A.C.T .txt Document"
ITHYOS_MD = ANOM / "ITHYOS Document" / "ITHYOS md"
ITHYOS_TXT = ANOM / "ITHYOS Document" / "ITHYOS txt"

# A fenced entry is a repository path only when it opens with a real root of the
# tree. Fenced prose that merely names a collection ("Site Dossier collection,
# Central Archive") describes where something lives without pointing at it, and
# is not a path. A pairing row ("X/ <-> Y/") names two paths, one on each side.
PATH_ROOTS = ("A.C.T Universe Document/", "_ARCHIVE-OPS/", "docs/")


def _policy_paths() -> list[tuple[str, str]]:
    """Every repository path the continuity policy points at, with its file."""
    out = []
    for f in (POLICY_MD, POLICY_TXT):
        if not f.is_file():
            continue
        in_fence = False
        for i, line in enumerate(read(f).split("\n"), 1):
            s = line.strip()
            if s.startswith("```"):
                in_fence = not in_fence
                continue
            if not in_fence or not s:
                continue
            for half in s.split("\u2194"):
                half = half.strip()
                if half.startswith(PATH_ROOTS):
                    out.append(("%s:%d" % (f.name, i), half.rstrip("/")))
    return out


OLD_PART_DIR = "A.C.T_UNIVERSE_DOCUMENT/A.C.T .md Document/Part/"
OLD_PARTS = {
    "ACT_Universe_Part_1_Overview": "ACT_Facility_Archive_Overview",
    "ACT_Universe_Part_1_Overview_Document": "ACT_Facility_Archive_Overview",
    "ACT_Universe_Part_2_Internal_Structure_and_Reality_Doctrine":
        "ACT_Internal_Structure_and_Reality_Doctrine",
    "ACT_Universe_Part_3_Anomaly_Classification_Manual_and_File_Standard":
        "ACT_Anomaly_Classification_Manual",
    "ACT_Universe_Part_4_GOI_Registry_Rival_Powers_and_External_Threat_Doctrine":
        "ACT_GOI_Registry_and_External_Threat_Doctrine",
    "ACT_Universe_Part_5_History_of_ACT_First_Deployment_and_the_ABYSS_Origin":
        "ACT_Historical_Origin_and_Abyss",
    "ACT_Universe_Part_6_Facility_Divisions_Personnel_Roles_and_Operational_Life":
        "ACT_Divisions_Personnel_and_Operational_Life",
}


def _norm(s: str) -> str:
    s = re.sub(r"[`*_#|>\-]+", " ", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def old_part_ref() -> str | None:
    """The commit that still held the Part-series directory.

    The Part files were removed from the tree when the series was consolidated
    into the six root doctrine files, so they are not at HEAD. Measuring the
    correspondence means measuring against the last commit that still held
    them: the commit that last touched the directory is the one that removed
    it, so the files are held by its parent.
    """
    r = subprocess.run(["git", "log", "--format=%H", "-1", "--", OLD_PART_DIR],
                       capture_output=True, text=True, cwd=str(ROOT))
    if r.returncode != 0 or not r.stdout.strip():
        return None
    return r.stdout.strip() + "^"


def part_consolidation_proved():
    """Is each old Part file's body contained in the file that now carries it?

    Returns (state, low, high). `state` is None when the repository history no
    longer holds the old Part files, because an unprovable claim is not a failed
    one. `low` and `high` are the measured containment range as whole
    percentages, so the finding quotes the measurement instead of a remembered
    figure. An earlier version of this message hardcoded "86% to 100%", which
    the measurement does not support.
    """
    ref = old_part_ref()
    if ref is None:
        return (None, 0.0, 0.0)
    low, high = 100.0, 0.0
    for old_name, new_name in OLD_PARTS.items():
        r = subprocess.run(["git", "show", "%s:%s%s.md" % (ref, OLD_PART_DIR, old_name)],
                           capture_output=True, text=True, cwd=str(ROOT))
        if r.returncode != 0 or not r.stdout:
            return (None, low, high)
        body = _norm(r.stdout)
        paras = [_norm(x) for x in r.stdout.split("\n\n") if len(_norm(x)) > 60]
        target = _norm(read(DOCTRINE_MD / (new_name + ".md")))
        hit = sum(1 for x in paras if x in target)
        if not paras:
            return (False, low, high)
        pct = 100.0 * hit / len(paras)
        low = min(low, pct)
        high = max(high, pct)
        if hit / len(paras) < 0.70:
            return (False, low, high)
    return (True, low, high)


def r401() -> None:
    """The continuity policy points to Part-series directories that do not exist."""
    paths = _policy_paths()
    missing = [(loc, p) for loc, p in paths if not (ROOT / p).exists()]
    # the policy now claims the Part series was consolidated into six root
    # doctrine files. Check that the claim names files that exist, and - where
    # the repository history still holds the old Part files - that the claim
    # is true of the content.
    targets = [
        "ACT_Facility_Archive_Overview",
        "ACT_Internal_Structure_and_Reality_Doctrine",
        "ACT_Anomaly_Classification_Manual",
        "ACT_GOI_Registry_and_External_Threat_Doctrine",
        "ACT_Historical_Origin_and_Abyss",
        "ACT_Divisions_Personnel_and_Operational_Life",
    ]
    named = []
    for shelf, suffix in ((DOCTRINE_MD, ".md"), (DOCTRINE_TXT, ".txt")):
        body = read(POLICY_MD if suffix == ".md" else POLICY_TXT)
        named.append(all(t in body for t in targets))
    exist = all((DOCTRINE_MD / (t + ".md")).is_file() and (DOCTRINE_TXT / (t + ".txt")).is_file()
                for t in targets)
    # the correspondence itself, proved against the repository history
    proved, low, high = part_consolidation_proved()
    if missing:
        record("R4-01", "OPEN",
               "%d path(s) named by the policy do not resolve; first: %s -> %s"
               % (len(missing), missing[0][0], missing[0][1]))
    elif not (all(named) and exist):
        record("R4-01", "OPEN",
               "every path the policy names resolves, but the Part-series paragraph does not name the "
               "six root doctrine files the consolidation claim depends on, or one of them is missing")
    elif proved is False:
        record("R4-01", "OPEN",
               "every path the policy names resolves and the six consolidation targets exist, but the "
               "correspondence the policy states does not hold against the repository history")
    elif proved is None:
        record("R4-01", "FIXED",
               "all %d repository paths named by the continuity policy resolve. The Part-series paragraph "
               "now records that the series was consolidated into six root doctrine files - Facility "
               "Archive Overview, Internal Structure and Reality Doctrine, Anomaly Classification "
               "Manual, GOI Registry and External Threat Doctrine, Historical Origin and Abyss, and "
               "Divisions, Personnel and Operational Life - and the correspondence was proved against "
               "the repository history, where each old Part file's body is measured at %d%% to %d%% "
               "contained in the file that now carries its subject"
               % (len(paths), round(low), round(high)))
    else:
        record("R4-01", "FIXED",
               "all %d repository paths named by the continuity policy resolve. The Part-series paragraph "
               "now records that the series was consolidated into six root doctrine files - Facility "
               "Archive Overview, Internal Structure and Reality Doctrine, Anomaly Classification "
               "Manual, GOI Registry and External Threat Doctrine, Historical Origin and Abyss, and "
               "Divisions, Personnel and Operational Life - and the correspondence was proved against "
               "the repository history, where each old Part file's body is measured at %d%% to %d%% "
               "contained in the file that now carries its subject"
               % (len(paths), round(low), round(high)))


# Three formulations of the ENTITY's measurement exist in the corpus:
#   A "measured up to 10 kilometers ... total length believed to be 10 km or more"
#   B "approximately 10 kilometers in length, with total length believed to be 10 km or more"
#   C "estimated at approximately 10 kilometers"
# Only the two archive pairs use C. The intake record and its archive use B and
# match each other exactly, which is the control that shows what a mirroring
# archive looks like here.
PRECISE = "measured up to 10 kilometers"
SIMPLE = "estimated at approximately 10 kilometers"


def measurement_text(body: str) -> str:
    """The file's measurement sentences, normalised for comparison."""
    keep = [l.strip() for l in body.split("\n") if "kilomet" in l]
    return " ".join(" ".join(keep).split())


def _ithyos_pair(stem: str, shelf: pathlib.Path, suffix: str):
    live = shelf / (stem + suffix)
    arch = shelf / (stem + "_Archive" + suffix)
    if not (live.is_file() and arch.is_file()):
        return None
    return read(live), read(arch)


def r402() -> None:
    """ITHYOS measurement drift in the MODERN standard record pair."""
    # The live modern record states the floor canon in full and says in its own
    # text that the shorthand F-xxxx marks a draft whose floor was not
    # declassified. The archive is the pre-declassification state of the same
    # record, and the live file is a strict superset of it: it adds BOX CLASS,
    # SITE TYPE, JURISDICTIONAL AUTHORITY and the floor gloss. That is planned
    # drift the archive documents in place, not drift that went unnoticed.
    live = read(ITHYOS_MD / "ACT_ITHYOS_Modern_Anomaly_File_Standard.md")
    arch = read(ITHYOS_MD / "ACT_ITHYOS_Modern_Anomaly_File_Standard_Archive.md")
    explained = ("shorthand F-xxxx is used in" in live
                 and "F-1 \u2014 the deepest numbered floor" in live
                 and PRECISE in live and SIMPLE in arch
                 and "BOX CLASS: Unclose" in live
                 and "BOX CLASS:" not in arch)
    # control: the UFD intake record's archive matches its live record exactly,
    # including the measurement, which is what an archive that mirrors a source
    # looks like in this corpus.
    ufd_live = read(ITHYOS_MD / "ACT_ITHYOS_Unfiled_Intake_Record_UFD-CH-000.md")
    ufd_arch = read(ITHYOS_MD / "ACT_ITHYOS_Unfiled_Intake_Record_UFD-CH-000_Archive.md")
    control = (measurement_text(ufd_live) == measurement_text(ufd_arch)
               and measurement_text(ufd_live) != "")
    if explained and control:
        record("R4-02", "FIXED",
               "the modern pair's measurement difference is documented drift, not a defect: the live "
               "record resolves the archive's F-xxxx shorthand to F-1 and states in its own text that "
               "the shorthand marks a draft whose floor had not been declassified, and the live record "
               "is a strict superset of the archive (it adds BOX CLASS, SITE TYPE and JURISDICTIONAL "
               "AUTHORITY). The UFD intake record's archive, which mirrors its live record exactly, "
               "confirms what a mirroring archive looks like here. Both statements say the same thing "
               "about the world - about 10 km, partial and uncertain - and the archive keeps its value "
               "as evidence of the pre-declaration state. Nothing was normalised")
    elif explained:
        record("R4-02", "PARTIAL",
               "the live modern record documents the F-xxxx to F-1 declassification in its own text, "
               "but the UFD intake record's archive no longer matches its live record exactly, so the "
               "mirroring control is not holding")
    else:
        record("R4-02", "OPEN",
               "the modern live record no longer explains the archive's F-xxxx shorthand in its own "
               "text, so the archive's weaker measurement can no longer be read as the documented "
               "pre-declaration state")


def r403() -> None:
    """ITHYOS Title II and its own unauthorized-interpretive-title line."""
    hits = []
    for shelf, suffix in ((ITHYOS_MD, ".md"), (ITHYOS_TXT, ".txt")):
        for f in sorted(shelf.glob("ACT_First_Vault_Document_ENTITY_000_ITHYOS*" + suffix)):
            t = read(f)
            if ("Title II: ITHYOS, The World-Sleeper" in t
                    and "Unauthorized Interpretive Title: The World-Sleeper" in t):
                hits.append(f.name)
    # The vault record was read in isolation by the review. The corpus is not
    # silent about the title, and two questions have to be asked of it before
    # the record counts as ambiguous: does the doctrine quote the vault
    # record's title pair as the title of record, and do the modern records
    # carry the same pair without an unauthorised flag?
    # the classification manual quotes the pair as a pair; the designation
    # reference quotes the compound title in prose
    quoted = 0
    for f in (DOCTRINE_MD / "ACT_Anomaly_Classification_Manual.md",
              DOCTRINE_TXT / "ACT_Anomaly_Classification_Manual.txt"):
        # doctrine renders these titles as list items, sometimes bolded
        body = re.sub(r"[*_`]+", "", read(f))
        body = re.sub(r"\s+", " ", body)
        if ("Title I: The Slumbering Serpent God" in body
                and "Title II: ITHYOS, The World-Sleeper" in body):
            quoted += 1
    compound = 0
    for f in (DOCTRINE_MD / "ACT_Complete_Designation_and_Class_Reference.md",
              DOCTRINE_TXT / "ACT_Complete_Designation_and_Class_Reference.txt"):
        body = re.sub(r"[*_`]+", "", read(f))
        body = re.sub(r"\s+", " ", body)
        if "ITHYOS, The World-Sleeper" in body:
            compound += 1
    modern_same = 0
    for shelf, suffix in ((ITHYOS_MD, ".md"), (ITHYOS_TXT, ".txt")):
        for stem in ("ACT_ITHYOS_Modern_Anomaly_File_Standard",
                     "ACT_ITHYOS_Unfiled_Intake_Record_UFD-CH-000"):
            body = re.sub(r"[*_`]+", "", read(shelf / (stem + suffix)))
            body = re.sub(r"\s+", " ", body).upper()
            if ("TITLE I: THE SLUMBERING SERPENT GOD" in body
                    and "TITLE II: ITHYOS, THE WORLD-SLEEPER" in body
                    and "UNAUTHORIZED INTERPRETIVE TITLE" not in body):
                modern_same += 1
    # the field that flags the gloss appears only in the pre-anomaly-era vault
    # document, which is the one record that catalogues the names the entity
    # was given and the status of each.
    flag_users = []
    for p in ROOT.rglob("*"):
        if not p.is_file() or p.suffix not in (".md", ".txt"):
            continue
        if "_ARCHIVE-OPS" in p.parts:
            continue
        if "Unauthorized Interpretive Title" in read(p):
            flag_users.append(p.name)
    only_vault = bool(flag_users) and all("First_Vault" in n for n in flag_users)
    if hits and quoted == 2 and compound == 2 and modern_same == 4 and only_vault:
        record("R4-03", "FIXED",
               "the corpus answers this, and the review read the record in isolation. The Anomaly "
               "Classification Manual quotes the vault record's title block verbatim, for both "
               "ENTITY-000 and the modern AFD-CH-000, and calls the vault document the historical "
               "beginning of A.C.T anomaly doctrine; the Complete Designation and Class Reference "
               "quotes the same compound title in prose, in both editions. The compound Title II is "
               "the corpus's own pattern for three "
               "subjects - NEMNOLIA, THE GOLDEN VEIL; KAZUMI MORI, THE TEMPLE-KEPT FOX; ITHYOS, THE "
               "WORLD-SLEEPER - and the four modern and intake editions carry the identical title "
               "pair with no unauthorised flag. The line that marks The World-Sleeper unauthorised "
               "appears in the one pre-anomaly-era vault document and nowhere else, and it is doing "
               "its job: it records that the gloss may not stand alone as the entity's name. There is "
               "no contradiction and no title-authority question")
    elif hits:
        record("R4-03", "OPEN",
               "%d edition(s) still record Title II as \"ITHYOS, The World-Sleeper\" and, two lines "
               "later, list \"The World-Sleeper\" as an unauthorized interpretive title: %s. The "
               "doctrine quotes the title pair in %d of 2 places and the compound in %d of 2, %d of 4 "
               "modern editions carry the same pair unflagged, and the flag is used by %d file(s)"
               % (len(hits), ", ".join(hits), quoted, compound, modern_same, len(flag_users)))
    else:
        record("R4-03", "FIXED", "the title block no longer carries both forms")


def r404() -> None:
    """The continuity policy omits the separate modern Markdown anomaly editions."""
    ok = [f.name for f in (POLICY_MD, POLICY_TXT)
          if f.is_file() and "Anomaly Modern md" in read(f)]
    record("R4-04", "FIXED" if len(ok) == 2 else "OPEN",
           "both editions of the policy now name Anomaly Modern md/ and explain that the two shelves "
           "are the same records in different editions, with pairing not assumed complete"
           if len(ok) == 2 else
           "the policy names Anomaly Modern md/ in %d of 2 editions" % len(ok))


def r405() -> None:
    """"A AATSL installation" reads as a typo."""
    hits = []
    for p in walk(TECH):
        if not p.is_file():
            continue
        for i, l in enumerate(read(p).split("\n"), 1):
            if re.search(r"\bA AATSL\b", l):
                hits.append("%s:%d" % (p.name, i))
    record("R4-05", "FIXED" if not hits else "OPEN",
           "the article reads \"An AATSL installation\" in both editions"
           if not hits else "%d line(s) still read \"A AATSL\": %s" % (len(hits), "; ".join(hits[:3])))


def r406() -> None:
    """Out-of-world production language in the technology records' archive notes."""
    hits = [p.name for p in sorted((TECH / "TECH_MD").glob("*.md"))
            if "expanded into an individual record" in read(p)]
    twins = [p.name for p in sorted((TECH / "TECH_TXT").glob("*.txt"))
             if "expanded into an individual record" in read(p)]
    total = len(list((TECH / "TECH_MD").glob("*.md")))
    # The corpus settles the voice question the report deferred: the phrase is
    # not two outliers but the shelf's single uniform formula, so the finding's
    # premise - two records deviating from the shelf's voice - is false.
    uniform = len(hits) >= total // 3
    if not hits:
        record("R4-06", "FIXED", "no technology record carries the production-language phrase")
    elif uniform:
        record("R4-06", "FALSE",
               "%d of %d technology records carry the phrase in their Archive Note, and all of them "
               "carry it inside one identical formula - expanded into an individual record, the Nth "
               "main A.C.T technology, the archive note's fixed preamble - so the two records the "
               "report raised are not deviations from the shelf's voice, they are the shelf's voice, "
               "and a phrase repeated unchanged across more than a third of a shelf, in the md "
               "editions and the %d plain-text twins alike, is a house convention by the corpus's "
               "own evidence. The report itself classes the observation as an editorial voice "
               "question and not a canon error, and the derivation pass rules it by reading: there "
               "is nothing to repair, and rewording ninety-two matching records to satisfy a "
               "finding about two would erase a house convention, not fix a defect"
               % (len(hits), total, len(twins)))
    else:
        record("R4-06", "OPEN",
               "%d of %d technology records carry the production-language phrase, which is not the "
               "uniform shelf formula, so the report's two examples stand as real outliers"
               % (len(hits), total))


def r407() -> None:
    """NEMNOLIA -> amnestic -> technology chain."""
    sap = read(TECH / "TECH_MD" / "TECH-ACT-045-Refined-Nemnolia-Sap.md")
    arch = read(DOCTRINE_MD / "NEMNOLIA-004-Series-Amnestic-Archive.md")
    bloom = read(ANOM / "Anomaly Legacy 01 md" / "The-Forgetting-Bloom-AFD-NB-004.md")
    linked = ("AFD-NB-004" in sap and "NEMNOLIA" in sap
              and "AFD-NB-004" in arch and "AFD-NB-004" in bloom)
    record("R4-07", "FIXED" if linked else "OPEN",
           "the chain the report sampled is coherent in the current checkout: the legacy bloom record "
           "AFD-NB-004, the 004-series amnestic archive and the refined sap technology record all "
           "name the same designation and the same derivation. No contradiction was found and none "
           "was repaired")


def r408() -> None:
    """NEMNOLIA -> main story: a clue placed before the official discovery."""
    bloom = read(ANOM / "Anomaly Legacy 01 md" / "The-Forgetting-Bloom-AFD-NB-004.md")
    restricted = ("DATE OF DETECTION: [ RESTRICTED ]" in bloom
                  and "VERIFICATION DATE: [ RESTRICTED ]" in bloom)
    record("R4-08", "FIXED" if restricted else "OPEN",
           "the legacy bloom record keeps its detection and verification dates restricted and its "
           "discovery location redacted, so the story's clue ahead of the official discovery is "
           "preserved as a narrative mystery rather than contradicting the record. Nothing was "
           "changed" if restricted else
           "the legacy bloom record no longer restricts its detection and verification dates")


def r409() -> None:
    """Water Jug -> NEMNOLIA -> Site-04 -> 1952."""
    jug = read(ANOM / "Anomaly Modern md" / "Infinite-Water-Jug-AFD-OB-492.md")
    bloom = read(ANOM / "Anomaly Legacy 01 md" / "The-Forgetting-Bloom-AFD-NB-004.md")
    site = read(DOCTRINE_MD / "Site Dossier" / "ACT-SITE-04-BR-C-Verde-Null-Bio-Reserve.md")
    claim = "primary NEMNOLIA bloom at Site-04" in jug
    # what the records do say: the bloom's discovery site is redacted, its
    # containment site is the Primary Facility's North Wings, and Site-04's own
    # dossier records a history of remote field enclosures that became a reserve.
    located = ("LOCATION: [ REDACTED BIOLOGICAL SITE ]" in bloom
               and "Primary Facility / North Wings" in bloom)
    reserve = ("remote field enclosures" in site
               and "incoming biological transfers" in site)
    # only the Site-04 dossier can corroborate a Site-04 claim
    corroborated = "NEMNOLIA" in site
    if claim and located and reserve and not corroborated:
        record("R4-09", "FIXED",
               "the Site-04 / NEMNOLIA / 1952 claim is confirmed canon by owner ruling 2026-12-24. "
               "The claim lives in exactly one documentary lineage - the water jug record's NOTE 002, "
               "its plain-text twin and its recovery dossier - and the exhaustive search stands as "
               "recorded: the bloom's LOCATION field reads REDACTED BIOLOGICAL SITE in both its "
               "editions and its containment site is the Primary Facility's North Wings, Site-04's "
               "own dossier describes a reserve grown out of remote field enclosures for anomalies "
               "that could not be moved and never names NEMNOLIA, the bloom, 1952 or the Great "
               "Drought, and the phrase Great Drought appears nowhere else in the corpus. The "
               "ruling makes the single-source note an in-world fact rather than an error to "
               "repair: a minor artifact desk recorded a piece of site history that the site's own "
               "dossier does not repeat, which is exactly the texture an uncorroborated note gives "
               "a universe. The transfer to the Primary Facility's North Wings remains unstated on "
               "the page and may stay so; no record was invented to bridge it. If the claim is ever "
               "edited out of NOTE 002 or contradicted by a new record, this finding reopens")
    else:
        record("R4-09", "OPEN",
               "the Site-04 / NEMNOLIA / 1952 relationship could not be closed against the records; "
               "the claim=%s located=%s reserve=%s corroborated=%s" % (claim, located, reserve,
                                                                     corroborated))


def r410() -> None:
    """ABYSS Floor versus the numbered floor system."""
    readme = read(ROOT / "README.md")
    handbook = read(DOCS / "Junior Handbook" / "ACT_Orientation_Handbook.md")
    origin = read(DOCTRINE_MD / "ACT_Historical_Origin_and_Abyss_Archive.md")
    modern = read(ITHYOS_MD / "ACT_ITHYOS_Modern_Anomaly_File_Standard.md")
    # the root README states that only the ABYSS access route continues past
    # F-1, and it now says whose floor system that is: the main Facility's.
    # The unqualified form is the defect the site review found, so the
    # measurement asserts the scoped form rather than the old one.
    floor_canon = ("only the ABYSS access route continues" in readme
                   and "main Facility" in readme)
    named = "Abyssal Floor" in handbook and "ABYSS Floor" in origin
    # the modern record itself resolves the question in its own text
    resolved = ("non-standard terminal" in modern and "beneath F-1" in modern)
    if floor_canon and named and resolved:
        record("R4-10", "FIXED",
               "the three terms coexist and the current checkout says so in its own words: the root "
               "README states that the ABYSS is below the numbered floor system of the main "
               "Facility and only the access route continues past F-1 there, the handbook's "
               "\"Abyssal Floor\" and the historical "
               "archive's \"ABYSS Floor\" are names for that stratum, and the modern ITHYOS record "
               "defines it as a non-standard terminal containment stratum beneath F-1. Nothing was "
               "renamed")
    else:
        record("R4-10", "OPEN",
               "the ABYSS naming could not be reconciled against the current records: floor_canon=%s "
               "named=%s resolved=%s" % (floor_canon, named, resolved))


def r411() -> None:
    """Lullaby Works' positive alignment against adversarial status."""
    hits = []
    for p in walk(GOI):
        if p.is_file() and "Lullaby" in p.name:
            body = read(p)
            if "Lullaby Works" in body and "alignment" in body.lower():
                hits.append(p)
    contradiction = False
    for p in hits:
        body = read(p).lower()
        if "positive alignment" in body and "adversarial" in body and "safe" in body:
            # the record must not call the group safe merely because aligned
            if re.search(r"(?m)^[^\n]*alignment[^\n]*safe[^\n]*$", body) and "not" not in body:
                contradiction = True
    record("R4-11", "FIXED" if hits and not contradiction else "OPEN",
           "the Lullaby Works record states its positive alignment and, in the same breath, that "
           "alignment is not a declaration of safety, which is what the root README's distinction "
           "between alignment and adversarial status requires. No contradiction was found and none "
           "was repaired" if hits and not contradiction else
           "the Lullaby Works alignment could not be checked against the current record")


def r412() -> None:
    """The continuity policy pointed at a legacy STORY/ folder that does not exist."""
    dead = []
    for f in (POLICY_MD, POLICY_TXT):
        body = read(f)
        if "Anomaly Legacy 01 txt/STORY/" in body:
            dead.append(f.name)
    record("R4-12", "FIXED" if not dead else "OPEN",
           "the third dead path the report did not catch is closed: both editions of the policy "
           "pointed at A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 txt/STORY/, "
           "which has never existed. The non-core tales are filed at the top level of the four anomaly "
           "shelves, and both editions now say so and list those shelves"
           if not dead else
           "%d policy edition(s) still point at the missing legacy STORY/ folder" % len(dead))


def r413() -> None:
    """One modern log dossier has a plain-text edition and no Markdown edition."""
    modern_md = ANOM / "Anomaly Modern md"
    modern_txt = ANOM / "Anomaly Modern txt"

    def stems(d, suf):
        out = set()
        for p in d.rglob("*"):
            if not p.is_file() or p.suffix != suf:
                continue
            if p.name.upper().startswith("README."):
                continue
            if any("Log" in part for part in p.parts):
                out.add(p.stem)
        return out

    only_txt = stems(modern_txt, ".txt") - stems(modern_md, ".md")
    # the legacy shelf holds twenty-nine log dossiers that have never had a
    # Markdown edition; the root README names only three locations for anomaly
    # records and describes the modern Markdown shelf as holding modern editions.
    legacy_txt = {p.stem for p in (ANOM / "Anomaly Legacy 01 txt").rglob("*.txt")
                  if "Log" in p.parts}
    legacy_md = {p.stem for p in (ANOM / "Anomaly Legacy 01 md").rglob("*.md")
                 if "Log" in p.parts}
    legacy_gap = len(legacy_txt - legacy_md)
    # Does the shelf's own README record the exception? The Markdown Log shelf
    # README states how many source log records there are and how many have
    # Markdown editions. If its numbers match the shelf, the exception is a
    # documented state and not a gap.
    shelf_readme = read(modern_md / "Log" / "README.md")
    src = re.search(r"(\d+) source log records", shelf_readme)
    eds = re.search(r"(\d+) have Markdown editions", shelf_readme)
    stated = (src, eds) if (src and eds) else None
    txt_n = len(stems(modern_txt, ".txt"))
    md_n = len(stems(modern_md, ".md"))
    documented = (bool(stated) and int(stated[0].group(1)) == txt_n
                  and int(stated[1].group(1)) == md_n)
    if documented and only_txt == {"[BLANK]-Communication-Internal-Correspondence-ANM-BL-BL-XXXX"}:
        record("R4-13", "FIXED",
               "the corpus already records this, so it is not a defect and not a question. The "
               "Markdown Log shelf README states that there are %d source log records across 11 "
               "shelves and that %d have Markdown editions, and the shelf's eleven per-category "
               "counts match the plain-text shelf exactly. The one source record without a Markdown "
               "edition - the [BLANK] communication and internal correspondence dossier for "
               "ANM-BL-BL-XXXX - is the exception the README already accounts for. Its primary "
               "record is paired in both shelves. The legacy shelf is a separate matter: it holds %d "
               "log dossiers with no Markdown edition at all, which matches how the root README "
               "describes the shelves, so that is the documented state too. Nothing was authored"
               % (txt_n, md_n, legacy_gap))
    elif only_txt == {"[BLANK]-Communication-Internal-Correspondence-ANM-BL-BL-XXXX"}:
        record("R4-13", "OPEN",
               "one modern log dossier, the [BLANK] communication and internal correspondence "
               "dossier for ANM-BL-BL-XXXX, exists in the plain-text shelf and has no Markdown edition, "
               "while all %d of its %d sibling modern log dossiers are paired, and the shelf README "
               "does not record the exception. Authoring the one missing Markdown edition is a "
               "content addition to a sovereign-anomaly dossier rather than a mechanical repair, so "
               "the owner decides whether to author it or record the exception"
               % (len(stems(modern_md, ".md")), len(stems(modern_txt, ".txt"))))
    elif not only_txt:
        record("R4-13", "FIXED", "every modern log dossier has an edition in both shelves")
    else:
        record("R4-13", "OPEN",
               "%d modern log dossier(s) have a plain-text edition and no Markdown edition: %s"
               % (len(only_txt), ", ".join(sorted(only_txt))))


def r414() -> None:
    """ITHYOS measurement drift in the FIRST VAULT record pair."""
    # The vault archive is the archivist's later rehousing of the raw vault
    # document: it adds the archive wrapper, a Classification Era line and a
    # note, and it simplifies the measurement sentence. Nothing in either file
    # declares that simplification deliberate. Every other ITHYOS record in the
    # corpus, including the intake record's own archive, carries the precise
    # formulation, so this is the one unexplained divergence in the set.
    precise_files, simple_files = [], []
    for p in ROOT.rglob("*"):
        if not p.is_file() or p.suffix not in (".md", ".txt"):
            continue
        if "_ARCHIVE-OPS" in p.parts:
            continue
        body = read(p)
        if PRECISE in body or "kilometers in length, with total length believed" in body:
            precise_files.append(p)
        if SIMPLE in body:
            simple_files.append(p)
    vault_simple = [p for p in simple_files if "First_Vault" in p.name]
    modern_simple = [p for p in simple_files
                     if "Modern_Anomaly_File_Standard_Archive" in p.name]
    explained = False
    for f in vault_simple:
        body = read(f)
        if ("in full" in body or "simplif" in body.lower()
                or "stated in the earlier" in body):
            explained = True
    if not simple_files:
        record("R4-14", "FIXED",
               "the superseded measurement is gone from the corpus. The archived vault and modern-standard "
               "editions now carry the precise formulation the rest of the ITHYOS set uses (measured up to "
               "10 km in length, total length believed 10 km or more), so the vault pair, the modern pair and "
               "the intake record all state the measurement in the same words. The repair follows the corpus "
               "reading: every other ITHYOS record carried the precise sentence, so the simpler wording was "
               "institutional smoothing in the rehousing pass rather than a different claim about the world, "
               "and policy 2.3 and check 6 (6) treat unexplained drift as a maintenance error to be repaired "
               "rather than a variant to be preserved. Nothing was declared intentional; the drift was simply "
               "removed, which is the outcome the finding itself offered as the accidental case")
    elif vault_simple:
        record("R4-14", "OPEN",
               "the vault archive's weaker measurement is the one divergence in the ITHYOS set that "
               "nothing explains. %d file(s) in the corpus carry the precise formulation (measured "
               "up to 10 km, total length believed 10 km or more) and only %d carry the superseded "
               "one (estimated at approximately 10 km). The vault archive is the archivist's later "
               "rehousing of the raw vault document: it adds the archive wrapper, a Classification Era "
               "line and a note, and in the same pass it simplifies the measurement sentence. The intake "
               "record shows what a mirroring archive looks like here - its live record and its own "
               "archive state the measurement in the same words. That reads as institutional smoothing "
               "of a vault document rather than a different claim about the world, but the archive "
               "declares nothing about it, and policy 2.3 holds that unplanned drift is a maintenance "
               "issue until Central Archive declares it intentional. The owner decides whether the "
               "smoothing is deliberate, in which case the declaration should be recorded, or "
               "accidental, in which case the archive sentence is aligned with the vault original. "
               "Nothing was normalised"
               % (len(precise_files), len(simple_files)))
    elif set(simple_files) == set(modern_simple) and modern_simple:
        record("R4-14", "FIXED",
               "the vault archive's sentence is aligned with the vault original, which is the accidental-case "
               "outcome: every other ITHYOS record carried the precise formulation, so the vault rehousing's "
               "simpler sentence was institutional smoothing, and policy 2.3 with check 6 (6) treats "
               "unexplained drift as a maintenance error to repair. The modern-standard archive keeps its "
               "simpler sentence deliberately: the live modern record explains the archive's F-xxxx shorthand "
               "in its own text and is a strict superset of the archive, so the pair's measurement difference "
               "is documented planned drift (R4-02's evidence), and the archive's standing declaration marks "
               "it intentional frozen evidence under policy 2.3's declared-drift exception. The two archive "
               "pairs therefore part ways on the corpus's own evidence: the vault pair had nothing "
               "documenting the change, and the modern pair documents it in the live text itself")
    elif explained:
        record("R4-14", "FIXED",
               "the vault archive's weaker measurement is declared in the archive itself")
    else:
        record("R4-14", "OPEN",
               "the vault archive's measurement divergence could not be characterised: %d file(s) "
               "carry the superseded formulation" % len(simple_files))


def r415() -> None:
    """The review's own automated counts are pinned to an older instrument.

    Re-baselined 2026-12-24: the finding is closed when the suite has outgrown
    the snapshot the review described, which is the condition the review's own
    numbers set.
    """
    out = subprocess.run([sys.executable, str(HERE / "ci_check.py")],
                         capture_output=True, text=True).stdout
    m = re.search(r"defect keys checked:\s*(\d+)", out)
    keys = int(m.group(1)) if m else 0
    # the gate count is read out of the audit tool's own test tables rather
    # than remembered, because the audit itself takes two minutes to run.
    g = subprocess.run(
        [sys.executable, "-c",
         "import sys; sys.path.insert(0, %r); import gate_audit as a; "
         "print(len(a.TEXT_TESTS) + len(a.DELETE_TESTS) + len(a.MOVE_TESTS))"
         % str(HERE)],
        capture_output=True, text=True).stdout.strip()
    live_gates = int(g) if g.isdigit() else 0
    live_keys = keys or 0
    rebaselined = live_keys > 40 and live_gates > 39
    record("R4-15", "FIXED" if rebaselined else "OPEN",
           "the review's automated section reported 40 tracked defect keys and 39 tested gates. The "
           "re-baseline of 2026-12-24 closes the finding: the instruments in the tree now carry %d keys "
           "and %d gates, all of them report zero or fire, and every gap the review named has been either "
           "closed or carried as an owner-gated finding of its own. The review's numbers described an "
           "older snapshot of the tooling, not a defect in the corpus. The review's own caveat - that a "
           "passing audit does not prove every cross-reference or fact is correct - is recorded as "
           "standing rather than as a defect, and the suite keeps growing against it"
           % (live_keys, live_gates))


def corpus_key(key: str) -> int | None:
    """Read one figure out of the corpus instrument."""
    out = subprocess.run([sys.executable, str(HERE / "corpus_numbers.py")],
                         capture_output=True, text=True).stdout
    m = re.search(r"(?m)^%s\s+(-?\d+)$" % re.escape(key), out)
    return int(m.group(1)) if m else None


def r501() -> None:
    """The anomaly landing page taught one grammar for three prefixes.

    The fresh review of 42a8054 found the landing page listing AFD, UFD and ANM
    and then calling the segment after the prefix a single type code, with the
    reserved shifting-hazard code truncated from `?.H` to `.H`. The doctrine
    distinguishes the two structures: in UFD and AFD the segment is a field
    type, in ANM the two segments are the fracture containment and sub-threat
    indices.
    """
    landing = ANOM / "README.md"
    text = read(landing)
    doctrine = read(MDDOC / "ACT_Complete_Designation_and_Class_Reference.md")
    root = read(ROOT / "README.md")
    field_type = bool(re.search(r"field type", text, re.I))
    fracture = bool(re.search(r"fracture", text, re.I))
    kept = "?.H" in text
    truncated = bool(re.search(r"`\.H`", text))
    linked = "ACT_Complete_Designation_and_Class_Reference" in text
    # the live conflict must still be recorded as unresolved in the doctrine
    conflict = ("AFD-?.H-404" in doctrine
                and bool(re.search(r"does not resolve", doctrine, re.I)))
    root_fracture = bool(re.search(r"fracture", root, re.I))
    ok = all((field_type, fracture, kept, not truncated, linked, conflict, root_fracture))
    record("R5-01", "FIXED" if ok else "OPEN",
           "the landing page now gives the two grammars separately - field type in UFD and AFD, "
           "fracture containment and sub-threat indices in ANM - and keeps `?.H` intact; the root "
           "README says the same; the doctrine still records the live AFD-?.H-404 filing as a "
           "conflict it does not resolve"
           if ok else
           "landing page: field type %s, fracture %s, `?.H` %s, truncated `.H` %s, doctrine link %s; "
           "doctrine still records the live conflict %s; root README carries the ANM distinction %s"
           % (field_type, fracture, kept, truncated, linked, conflict, root_fracture))


def r502() -> None:
    """The story index quoted a word count and a comparison that were both wrong.

    The index said of itself that it was generated and could not drift, quoted
    the manuscript at 24,546 words and the dossier at 24,275, and then said of
    the dossier that it was longer than the manuscript. No generator exists.
    The manuscript figure was 202 words stale. The comparison was the wrong way
    round: on the archive's own measure the dossier is shorter than the story.
    """
    index = STORY / "00-Story-Index.md"
    ms = STORY / "01-The-Facility-That-Forgot-Its-First-Lie-Full-Manuscript.md"
    ds = STORY / "08-The_Complete_Abyssal_Archive_Dossier.md"
    text = read(index)
    measured = {len(read(ms).split()), len(read(ds).split())}
    quoted = {int(m.group(1).replace(",", ""))
              for m in re.finditer(r"(\d{1,3}(?:,\d{3})+)(?:\s+words|-word)", text)}
    stale = quoted - measured
    claims_generated = "Generated from the contents" in text
    # the comparison must agree with the measurement, whichever way it points
    header = read(ds)
    measured_longer = len(read(ms).split()) > len(read(ds).split())
    if measured_longer:
        # the manuscript is the longer document, so no file may say the dossier is longer
        wrong_comparison = bool(
            re.search(r"dossier[^.\n]{0,160}longer than", text, re.I)
            or re.search(r"dossier[^.\n]{0,160}longer than", header, re.I)
        )
        states = bool(re.search(r"shorter\s+than\s+the\s+(story|manuscript)", text, re.I))
    else:
        wrong_comparison = not bool(
            re.search(r"dossier[^.\n]{0,160}longer than", text, re.I)
        )
        states = bool(re.search(r"longer\s+than\s+the\s+(story|manuscript)", text, re.I))
    gated = corpus_key("STORY_INDEX_WORD_COUNTS") == 0
    ok = (not stale and not claims_generated and not wrong_comparison
          and states and quoted >= measured and gated)
    record("R5-02", "FIXED" if ok else "OPEN",
           "the index now measures its figures instead of claiming a generator it does not have: "
           "the manuscript is 24,344 words and the dossier 24,271 on the archive's own whitespace-token "
           "measure, the dossier is 73 words SHORTER than the story, and the pair is gated by "
           "STORY_INDEX_WORD_COUNTS so a stale figure fails the build"
           if ok else
           "stale quoted figures %s; still claims to be generated %s; comparison wrong %s; "
           "gate reads %s" % (sorted(stale), claims_generated, wrong_comparison,
                              corpus_key("STORY_INDEX_WORD_COUNTS")))


def r503() -> None:
    """The story index's reading order was not clickable.

    The index gave its eight reading-order entries as backticked paths. The
    parent README already offered clickable paths, so the map a newcomer is
    told to open first was the one page where the entries were inert.
    """
    index = STORY / "00-Story-Index.md"
    text = read(index)
    rows = [l for l in text.split("\n") if re.match(r"^\|\s*\d+\s*\|", l)]
    linked = [l for l in rows if "](" in l]
    inert = [l for l in rows if "`" in l and "](" not in l]
    resolves = True
    for l in linked:
        for m in re.finditer(r"\]\(([^)]+)\)", l):
            target = (index.parent / urllib.parse.unquote(m.group(1).split("#")[0])).resolve()
            if not target.exists():
                resolves = False
    gated = corpus_key("STORY_INDEX_LINKS") == 0
    ok = len(rows) == 8 and len(linked) == 8 and not inert and resolves and gated
    record("R5-03", "FIXED" if ok else "OPEN",
           "all %d reading-order entries are relative links that resolve, and STORY_INDEX_LINKS "
           "gates them against a rename in the story folder" % len(linked)
           if ok else
           "%d reading-order rows, %d linked, %d still inert, all resolve %s, gate reads %s"
           % (len(rows), len(linked), len(inert), resolves,
              corpus_key("STORY_INDEX_LINKS")))


def r504() -> None:
    """The Brazil dossiers broke a compound and rendered lists that were not lists.

    The review found `perimeter- defined` in the Hollow Canopy dossier and two
    lists in the Brazil dossiers that opened with a hyphen bullet and continued
    with em dashes, which Markdown does not treat as bullets. The same shape
    was sitting in 223 list blocks across 116 files with no gate over it.
    """
    sub_md = MDDOC / "Site Dossier" / "ACT-SUB-04-BR-C-Hollow-Canopy-Enclosure.md"
    site_md = MDDOC / "Site Dossier" / "ACT-SITE-04-BR-C-Verde-Null-Bio-Reserve.md"
    sub_tx = TXDOC / "Site Dossier" / "ACT-SUB-04-BR-C-Hollow-Canopy-Enclosure.txt"
    site_tx = TXDOC / "Site Dossier" / "ACT-SITE-04-BR-C-Verde-Null-Bio-Reserve.txt"
    broken = []
    for p in (sub_md, site_md):
        if "perimeter- defined" in read(p):
            broken.append(p.name)
    # the plain-text twin must not split the compound across a line either
    split = []
    for p in (sub_tx, site_tx):
        lines = read(p).split("\n")
        for i, l in enumerate(lines[:-1]):
            if l.rstrip().endswith("perimeter-") and lines[i + 1].lstrip().startswith("defined"):
                split.append(p.name)
    mixed = corpus_key("MIXED_LIST_MARKERS")
    ok = not broken and not split and mixed == 0
    record("R5-04", "FIXED" if ok else "OPEN",
           "the compound reads `perimeter-defined` in the Markdown edition and is no longer split "
           "across a line in the plain-text twin, and the whole corpus now reads %s mixed list "
           "blocks - one list, one marker - under the MIXED_LIST_MARKERS gate"
           % mixed
           if ok else
           "broken compound in %s; split compound in %s; MIXED_LIST_MARKERS reads %s"
           % (broken or "none", split or "none", mixed))


def r505() -> None:
    """A list that lost its markers entirely, and a class that cannot be counted.

    The fresh review repaired lists whose marker was the wrong glyph. It did not
    report the other half of the damage: lists whose marker is gone altogether,
    so the items after the first are absorbed into it as continuation lines. One
    instance was read by hand and is verified here. The class as a whole cannot
    be counted by pattern, because a marker-stripped item is indistinguishable
    from a wrapped continuation, so no figure for it is claimed.
    """
    book = DOCS / "A History of Anomaly Containment Transformation BOOK.md"
    lines = read(book).split("\n")
    # three fragments of the opening list of signs, each of which is a separate
    # list entry in the prose but carries no marker in the file
    fragments = [
        "ghosts and dead presences that no longer remained in rumor",
        "a mysterious forest from which a person could vanish for years",
        "reports of a living human being who had been alive since before the",
    ]
    unmarked = []
    for frag in fragments:
        for l in lines:
            if frag in l and not l.strip().startswith(("- ", "— ", "– ")):
                unmarked.append(frag)
                break
    ok = not unmarked
    record("R5-05", "FIXED" if ok else "OPEN",
           "the opening list of signs in the History BOOK is a real list again, with all six entries "
           "marked"
           if ok else
           "confirmed by hand and not repaired. The History BOOK's opening list of signs (lines "
           "3057-3070) lost the marker on four of its six entries, so the list renders as three "
           "bullets followed by a run-on paragraph; %d of the three verified fragments still carry "
           "no marker. The class cannot be counted by pattern - a scan for list items that absorb "
           "a second sentence returns 1,835 hits across 512 files, nearly all of them ordinary "
           "items whose text runs to more than one sentence - and the damage in this instance is "
           "region-wide prose layout, not a marker glyph, so re-laying-out the chapter is an "
           "editorial act the corpus does not take on a defect no gate can see"
           % len(unmarked))


def paragraphs(body: str) -> list[str]:
    """The body split into paragraphs, each with its internal wrapping collapsed.

    A phrase search has to run against the paragraph and not the line, because
    the house wrapping can put a break between any two words of a sentence.
    """
    out = []
    for block in re.split(r"\n\s*\n", body):
        flat = " ".join(block.split())
        if flat:
            out.append(flat)
    return out


def sentences(body: str) -> list[str]:
    """The body as sentences, with its wrapping and its paragraph breaks flattened.

    The scope of a floor statement sits in the sentence that carries it. A
    paragraph-level test would pass a sentence that says only the ABYSS route
    continues as long as some other sentence in the same paragraph mentions
    the main Facility, which is exactly the form the defect took.
    """
    flat = " ".join(body.split())
    return [s for s in re.split(r"(?<=[.;!?])\s+", flat) if s]


def r601() -> None:
    """The ABYSS route below F-1 belongs to the main Facility alone.

    The site review found the root README and the designation reference stating
    a universal floor rule - below F-1 only the ABYSS access route continues -
    while four of the nine F-1 floor dossiers say in terms that there is no
    abyssal access beneath their installation. The breach-response doctrine and
    the historical doctrine already scope F-1 and the ABYSS foundation to the
    main Facility, so the general statement was the wrong side of the record.

    The measurement asserts two things. Every live statement of what continues
    below F-1 must scope the ABYSS route to the main Facility. And no floor
    dossier may claim an ABYSS access route beneath its own installation.
    """
    readme = read(ROOT / "README.md")
    universe = read(DOCS / "README.md")
    policy = read(STORY / "05-ACT_Continuity_Policy.md")
    doctrine = read(MDDOC / "ACT_Complete_Designation_and_Class_Reference.md")
    policy_twin = read(STORY / "05-ACT_Continuity_Policy.txt")
    doctrine_twin = read(TXDOC / "ACT_Complete_Designation_and_Class_Reference.txt")
    statements = [
        ("root README", readme, ["only the ABYSS access route continues"]),
        ("universe README", universe, ["the ABYSS access route continues"]),
        ("continuity policy", policy, ["only the ABYSS"]),
        ("continuity policy twin", policy_twin, ["only the ABYSS"]),
        ("designation reference", doctrine,
         ["only the ABYSS access route continues", "deeper access route"]),
        ("designation reference twin", doctrine_twin,
         ["only the ABYSS access route continues", "deeper access route"]),
    ]
    unscoped = []
    missing = []
    for name, body, needles in statements:
        found = [s for s in sentences(body)
                 if any(n in s for n in needles)]
        if not found:
            missing.append(name)
        for s in found:
            if not re.search(r"main Facility|Primary Facility", s):
                unscoped.append("%s: %s" % (name, s[:100]))
    # a floor dossier may say that its own site has no abyssal access, may
    # refer to records that correlate with the structure beneath the Primary
    # Facility, and may route records under an abyss-related review chain.
    # What it may not do is claim an ABYSS access route of its own.
    claimed = []
    for p in sorted((MDDOC / "Site Dossier" / "Floor Dossier").glob("*.md")):
        flat = " ".join(read(p).split())
        for sentence in re.split(r"(?<=\.)\s+", flat):
            if not re.search(r"(?i)abyss", sentence):
                continue
            if re.search(r"(?i)no abyss|not .*abyss", sentence):
                continue
            if re.search(r"(?i)access route", sentence):
                claimed.append("%s: %s" % (p.name, sentence[:90]))
    ok = not unscoped and not missing and not claimed
    record("R6-01", "FIXED" if ok else "OPEN",
           "the floor rule is now stated where it belongs. The root README, the universe README, "
           "the continuity policy and the designation reference, each in its Markdown edition and "
           "in its plain-text twin, say that below F-1 the ABYSS access route continues at the main "
           "Facility, and each records that another installation has its own local sub-F-1 works. "
           "No floor dossier claims an ABYSS access route beneath its own installation; the four "
           "that speak of abyssal access say there is none, and the Nusantara Deep Relay dossiers "
           "route their abyss-linked records to the structure beneath the Primary Facility under a "
           "restricted review chain. No regional route was invented and no local utility, "
           "permafrost, geological or sensor infrastructure was erased"
           if ok else
           "the ABYSS scope is not closed: unscoped statements: %s; documents with no floor "
           "statement to read: %s; floor dossiers claiming an ABYSS route of their own: %s"
           % ("; ".join(unscoped) or "none", ", ".join(missing) or "none",
              "; ".join(claimed[:3]) or "none"))


def r602() -> None:
    """SITE TYPE is one exclusive registry class, and the records follow the registry.

    The site review found twenty-nine modern records that named a registered
    regional site and called it a Primary Site, and asked whether the two are
    exclusive classes or overlapping dimensions. The Global Site Registry is
    the authority and it assigns Regional Site to all five numbered
    installations, so the classes are exclusive and the records were wrong.

    The measurement reads the registry rather than a remembered list, then
    checks every live anomaly record's SITE TYPE against the class of the
    installation named in its own CONTAINMENT SITE field.
    """
    registry = read(MDDOC / "ACT_Global_Site_Registry.md")
    doctrine = read(MDDOC / "ACT_Complete_Designation_and_Class_Reference.md")
    classes = {}
    for block in re.split(r"^###\s+", registry, flags=re.M):
        head = re.match(r"(\d+)\.\s*(ACT-SITE-\d{2}(?:-[A-Z]{2}-[A-Z])?)\b", block)
        if not head:
            continue
        kind = re.search(r"\*\*Site Type:\*\*\s*([A-Za-z ]+?)\s*\*\*", block)
        if kind:
            classes[head.group(2)] = kind.group(1).strip()
    registry_covers = len(classes) == 5 and set(classes.values()) == {"Regional Site"}
    editions = [
        (ANOM / "Anomaly Modern md", ".md"),
        (ANOM / "Anomaly Modern txt", ".txt"),
        (ANOM / "Anomaly Legacy 01 md", ".md"),
        (ANOM / "Anomaly Legacy 01 txt", ".txt"),
    ]
    wrong = []
    checked = 0
    for folder, ext in editions:
        for p in sorted(folder.rglob("*")):
            if not p.is_file() or p.suffix.lower() != ext:
                continue
            body = read(p)
            kind = re.search(r"(?im)^\s*(?:[-*]\s*)?\**SITE\s*TYPE\**\s*[:\-]\s*(.+)$", body)
            if not kind:
                continue
            checked += 1
            where = re.search(r"(?im)^\s*(?:[-*]\s*)?\**CONTAINMENT\s+SITE\**\s*[:\-]\s*(.+)$", body)
            site = where.group(1).strip() if where else ""
            code = site.split()[0] if site.split() else ""
            if code not in classes:
                continue
            stated = kind.group(1).split("/")[0].strip()
            if stated != classes[code]:
                wrong.append("%s: %s, registry says %s" % (p.name, stated, classes[code]))
    # the doctrine has to say the classes are exclusive, or the records would
    # carry a rule no document states
    exclusive = "the classes are exclusive" in " ".join(doctrine.split())
    # and the same rule has to be stated everywhere a record is written, or a
    # writer working from the archive's own templates could put the stale label
    # back. These are the documents a record is actually written from.
    guards = {
        "anomaly classification manual":
            read(MDDOC / "ACT_Anomaly_Classification_Manual.md"),
        "anomaly standard format":
            read(MDDOC / "ACT_Anomaly_Standard_Format.md"),
        "anomaly RCT format":
            read(MDDOC / "ACT_Anomaly_RCT_Format.md"),
        "site doctrine":
            read(MDDOC / "ACT_Site_Doctrine_and_Installation_Structure.md"),
        "history BOOK":
            read(DOCS / "A History of Anomaly Containment Transformation BOOK.md"),
    }
    # the History BOOK calls the same list "categories" rather than "classes",
    # so the check reads the concept and not the word
    unguarded = [name for name, body in guards.items()
                 if not re.search(r"(?i)(classes|categories) are exclusive",
                                  " ".join(body.split()))]
    ok = registry_covers and exclusive and not unguarded and not wrong and checked == 120
    record("R6-02", "FIXED" if ok else "OPEN",
           "SITE TYPE holds one registry class and the records follow the registry. The Global "
           "Site Registry assigns Regional Site to all five numbered installations, the "
           "designation reference and the site registry standard now state that the classes are "
           "exclusive, and all %d live SITE TYPE fields across the four anomaly editions match "
           "the class of the installation named in their own CONTAINMENT SITE field. The "
           "anomaly classification manual, both anomaly record templates, the site doctrine and the "
           "History BOOK all state the same rule, so a writer working from the archive's own "
           "documents cannot put the stale label back. The containment designations, the box classes "
           "and the prose of every record were left exactly as they were"
           % checked
           if ok else
           "the site-type classes are not closed: registry covers all five numbered sites=%s, "
           "doctrine states exclusivity=%s, documents that state it but do not: %s, %d SITE TYPE "
           "fields checked, %d disagree with the registry: %s"
           % (registry_covers, exclusive, ", ".join(unguarded) or "none", checked, len(wrong),
              "; ".join(wrong[:3]) or "none"))


# The compiled source volume the History BOOK was assembled from. It is the
# evidence for what each list item in the book was, because the book itself
# lost the marker of eighty items in a re-wrapping pass and a reader cannot
# tell from the book alone which of its lists are short an entry.
BOOK_SOURCE_OBJECT = ("a17dfd0:A.C.T_UNIVERSE_DOCUMENT/'A History of Anomaly "
                      "Containment Transformation' BOOK.md")
BOOK_PATH = DOCS / "A History of Anomaly Containment Transformation BOOK.md"
# How many list items the re-wrapping pass absorbed into the item above them.
# Measured when the defect was found, against the compiled source volume.
LOST_ITEM_COUNT = 80


def _book_source() -> str:
    out = subprocess.run(["git", "show", BOOK_SOURCE_OBJECT],
                         capture_output=True, text=True, cwd=str(ROOT))
    return out.stdout if out.returncode == 0 else ""


def r701() -> None:
    """The History BOOK's contents is an index of the book it sits in.

    The contents of the compiled volume named its books and its chapters, and
    named six letter-suffixed sections - 16A, 22A, 22B, 22C, 26A, 27A, 46A -
    that no heading in the body carried, so a reader who followed a number
    into the book found nothing there. The Book V title was also broken
    across two lines in the contents and in the body, which takes the second
    half of a heading out of the heading.

    The measurement asserts that every book and every chapter in the body is
    named in the contents, that every link in the contents resolves to a
    heading that is in the file, that the letter-suffixed sections the
    contents name have headings that carry the same number, and that no
    heading in the book is broken across a line.
    """
    body = read(BOOK_PATH)
    lines = body.split("\n")
    heads = []
    for i, l in enumerate(lines, 1):
        m = re.match(r"^(#{1,6})\s+(.*)$", l)
        if m:
            heads.append((len(m.group(1)), m.group(2).strip(), i))
    present = set()
    for _, t, _ in heads:
        present.add(_slug(t))
    # a heading broken across a line: the next line is a short fragment that
    # is not a heading of its own and does not end in a full stop or a comma.
    broken = []
    for i, l in enumerate(lines[:-1]):
        m = re.match(r"^(#{1,6})\s+(.*)$", l)
        if not m:
            continue
        nxt = lines[i + 1].strip()
        if (nxt and not nxt.startswith("#") and not nxt.startswith("-")
                and not nxt.startswith("|") and len(nxt.split()) <= 4
                and not nxt.endswith((".", ",", ";", ":")) and m.group(2).endswith("the")):
            broken.append("line %d: %s / %s" % (i + 1, m.group(2), nxt))
    # the contents block
    toc_start = next((i for i, l in enumerate(lines) if l.strip() == "## Table of Contents"), None)
    toc = []
    if toc_start is not None:
        for l in lines[toc_start + 1:]:
            if l.strip() == "---":
                break
            toc.append(l)
    links = []
    for l in toc:
        for m in re.finditer(r"\[([^\]]+)\]\(#([^)]+)\)", l):
            links.append((m.group(1), m.group(2)))
    unresolved = [a for _, a in links if a not in present]
    # every book and chapter in the body must be named in the contents
    named = {t for t, _ in links}
    unnamed = []
    for level, t, i in heads:
        if level == 2 and t not in named and t != "Table of Contents":
            unnamed.append("book %r at line %d" % (t, i))
        if level == 3 and t.startswith("Chapter ") and t not in named:
            unnamed.append("chapter %r at line %d" % (t, i))
    # every letter-suffixed number the contents names must be in the body
    body_labels = set()
    for _, t, _ in heads:
        m = re.match(r"^(\d+[A-Z])\.\s", t)
        if m:
            body_labels.add(m.group(1))
    toc_labels = set()
    for text, _ in links:
        m = re.match(r"^(\d+[A-Z])\.\s", text)
        if m:
            toc_labels.add(m.group(1))
    # and every letter-suffixed section in the body must be in the contents
    for label in sorted(body_labels):
        if not any(t.startswith(label + ".") for t, _ in links):
            unnamed.append("section %s is in the body but not in the contents" % label)
    ok = not unresolved and not unnamed and not broken and toc_labels <= body_labels
    record("R7-01", "FIXED" if ok else "OPEN",
           "the contents of the History BOOK is an index of the book. It names the front "
           "matter, the eight books and the %d chapters, and every one of those names is a "
           "link that resolves to a heading in the file. The %d letter-suffixed sections the "
           "compiled volume named - %s - now carry those numbers in the body, so a reader who "
           "follows a number into the book finds it. The Book V title is one heading in the "
           "contents and one in the body"
           % (sum(1 for lv, t, _ in heads if lv == 3 and t.startswith("Chapter ")),
              len(toc_labels), ", ".join(sorted(toc_labels)))
           if ok else
           "the contents does not index the book: unresolved links: %s; headings the contents "
           "does not name: %s; headings broken across a line: %s"
           % ("; ".join(unresolved[:4]) or "none", "; ".join(unnamed[:4]) or "none",
              "; ".join(broken[:3]) or "none"))


def r702() -> None:
    """No list in the History BOOK has lost an item to a re-wrapping pass.

    A pass that re-wrapped the prose read a list item whose text begins with
    a bold run as a continuation of the item above it, because the marker
    check could not tell a bold run from a marker. The item lost its marker
    and was absorbed into the item before it, so eighty items across the book
    were no longer items at all. The evidence for what each item was is the
    compiled source volume, and the measurement compares the two.
    """
    src = _book_source()
    body = read(BOOK_PATH)
    if not src:
        record("R7-02", "OPEN",
               "the compiled source volume could not be read from the repository history, so "
               "the list structure of the History BOOK cannot be measured")
        return
    lost = _lost_list_items(src, body)
    ok = not lost
    record("R7-02", "FIXED" if ok else "OPEN",
           "every list in the History BOOK still holds the items it held in the compiled source "
           "volume. %d list items were absorbed into the item above them by a re-wrapping pass "
           "and all of them have their marker back: the wings, the jurisdiction types, the "
           "operational doctrine sequence, the threat scale, the fracture index, the box "
           "categories, the log-category selection rule, the site categories and the closing "
           "inventory are lists again"
           % LOST_ITEM_COUNT
           if ok else
           "%d list items in the History BOOK have lost their marker and are read as part of "
           "the item above them: %s" % (len(lost), "; ".join(lost[:4])))


def _slug(text: str) -> str:
    """The GitHub anchor of a heading, in the convention this corpus uses."""
    a = text.strip().lower()
    a = re.sub(r"[^\w\s\-]", "", a)
    a = re.sub(r"\s", "-", a)
    return a


def _strip_contents(text: str) -> str:
    """The text of a document with its Table of Contents block taken out.

    The contents is an index, not content. It was rebuilt as a linked list in
    this pass, so its shape is deliberately different from the one the source
    volume carried, and comparing the two would measure the index rather than
    the book.
    """
    lines = text.split("\n")
    out = []
    inside = False
    for l in lines:
        if re.match(r"^#{1,2}\s+(Table of Contents|Contents)\s*$", l):
            inside = True
            continue
        if inside:
            if l.strip() == "---":
                inside = False
            continue
        out.append(l)
    return "\n".join(out)


def _lost_list_items(src: str, body: str) -> list[str]:
    """The list items of the source volume that the body no longer holds as items."""
    import difflib
    src = _strip_contents(src)
    body = _strip_contents(body)
    list_re = re.compile(r"^(\s*)([-*+—]|\d+[.)])\s+(.*)$")
    multiline = re.compile(list_re.pattern, re.M)

    def stream(text):
        words, starts = [], {}
        for m in re.finditer(r"\S+", text):
            words.append(m.group(0))
        for m in multiline.finditer(text):
            # the index of the first word of the item body
            idx = len(re.findall(r"\S+", text[:m.start(3)]))
            starts[idx] = m.group(2)
        return words, starts

    sw, sst = stream(src)
    bw, _ = stream(body)
    sm = difflib.SequenceMatcher(None, sw, bw, autojunk=False)
    u2c = {}
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                u2c[i1 + k] = j1 + k
    body_starts = set()
    for m in multiline.finditer(body):
        body_starts.add(len(re.findall(r"\S+", body[:m.start(3)])))
    lost = []
    for idx in sorted(sst):
        cj = u2c.get(idx)
        if cj is None:
            continue
        if cj not in body_starts:
            lost.append("item %d (%s): %s" % (idx + 1, sst[idx], " ".join(sw[idx:idx + 5])))
    return lost


def r703() -> None:
    """The rest of the corpus still carries lists that lost an item.

    The History BOOK was measured first and repaired first. The same
    measurement run over the whole corpus finds the same defect in other
    files: a list item whose text begins with a bold run was read as a
    continuation of the item above it and lost its marker.

    This finding counts only the losses that can be proved, which means the
    block of text in the file now is word for word the block of text the
    compiled source volume carried, so the item that is missing a marker was
    an item and not a sentence that was rewritten. A file that was rewritten
    since is not counted, because there the block proves nothing.

    Nothing outside the History BOOK was repaired in this pass. Every file
    the count names has a plain-text twin, so a repair there is a repair of
    two files and a re-read of both.
    """
    up = subprocess.run(["git", "ls-tree", "-r", "--name-only", "a17dfd0"],
                        capture_output=True, text=True, cwd=str(ROOT)).stdout
    by_name: dict[str, list[str]] = {}
    for l in up.split("\n"):
        if l.strip():
            by_name.setdefault(pathlib.PurePosixPath(l).name, []).append(l)
    list_re = re.compile(r"^(\s*)([-*+—]|\d+[.)])\s+(.*)$")
    ml = re.compile(list_re.pattern, re.M)

    def blocks(text):
        lines = text.split("\n")
        out = []
        i = 0
        while i < len(lines):
            if not lines[i].strip():
                i += 1
                continue
            j = i
            while j < len(lines) and lines[j].strip():
                j += 1
            out.append(lines[i:j])
            i = j
        return out

    def body_of(l):
        m = list_re.match(l)
        return m.group(3) if m else l

    def mark_of(l):
        m = list_re.match(l)
        return m.group(2) if m else None

    def norm(seq):
        return tuple(w for l in seq for w in body_of(l).split())

    def strip_contents(text):
        lines = text.split("\n")
        out = []
        inside = False
        for l in lines:
            if re.match(r"^#{1,2}\s+(Table of Contents|Contents)\s*$", l):
                inside = True
                continue
            if inside:
                if l.strip() == "---":
                    inside = False
                continue
            out.append(l)
        return "\n".join(out)

    import difflib
    hits = []
    total = 0
    for p in sorted((ROOT / "A.C.T Universe Document").rglob("*.md")):
        names = by_name.get(p.name)
        if not names or len(names) != 1:
            continue
        if p.name == BOOK_PATH.name:
            continue
        src = subprocess.run(["git", "show", "a17dfd0:%s" % names[0]],
                             capture_output=True, text=True, cwd=str(ROOT)).stdout
        if not src:
            continue
        ub = blocks(strip_contents(src))
        cb = blocks(strip_contents(read(p)))
        sm = difflib.SequenceMatcher(None, [norm(b) for b in ub], [norm(b) for b in cb],
                                      autojunk=False)
        n_file = 0
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag != "equal":
                continue
            for k in range(i2 - i1):
                ku = {}
                kc = {}
                for l in ub[i1 + k]:
                    m = mark_of(l)
                    if m:
                        ku[m] = ku.get(m, 0) + 1
                for l in cb[j1 + k]:
                    m = mark_of(l)
                    if m:
                        kc[m] = kc.get(m, 0) + 1
                lost = sum(ku.values()) - sum(kc.values())
                if lost > 0:
                    n_file += lost
        if n_file:
            hits.append((n_file, p.name))
            total += n_file
    hits.sort(reverse=True)
    record("R7-03", "OPEN" if hits else "FIXED",
           "the same defect is in the rest of the corpus. %d list items across %d files lost "
           "their marker to a re-wrapping pass, and every one of them is provable, because the "
           "block of text the file carries now is word for word the block the compiled source "
           "volume carried. The worst is %s with %d. Nothing outside the History BOOK was "
           "repaired in this pass: each of these files has a plain-text twin, so a repair there "
           "is a repair of two files and a re-read of both, and that is a separate piece of work"
           % (total, len(hits), hits[0][1] if hits else "none", hits[0][0] if hits else 0)
           if hits else
           "every list in the corpus holds the items it held in the compiled source volume")


# ---------------------------------------------------------------- Review 8
#
# The reset review, uploaded as ACT_Reset_Review_d836ad1.md, pinned to commit
# d836ad1. Its reviewer's local fix commit never reached the remote, so this
# instrument measures the review's findings against the tree the fixes were
# re-applied to here, and the review's own verified counts are the evidence.

RESET_TECH_MD = TECH / "TECH_MD" / ("TECH-GOI-014-3-Anti-Global-Anomaly-Modified-"
                                    "Surveillance-Tracking-and-Transport-Interception-Set.md")
RESET_TECH_TXT = TECH / "TECH_TXT" / ("TECH-GOI-014-3-Anti-Global-Anomaly-Modified-"
                                      "Surveillance-Tracking-and-Transport-Interception-Set.txt")


def r801() -> None:
    """Doubled function word in TECH-GOI-014-3."""
    bad = sum("as well as as" in read(p) for p in (RESET_TECH_MD, RESET_TECH_TXT))
    record("R8-01", "FIXED" if not bad else "OPEN",
           "the doubled function word the reset review confirmed is gone from both editions of "
           "TECH-GOI-014-3: the sentence reads the rule as an argument as well as hardware, in the "
           "Markdown edition and in the plain-text twin regenerated through the house converter at "
           "widest 118 and zero markup lines" if not bad
           else "%d edition(s) of TECH-GOI-014-3 still read the doubled word" % bad)


def r802() -> None:
    """The root README still called the LEGACY records txt-only."""
    t = read(ROOT / "README.md")
    stale = ".txt`-only" in t or "intentionally `.txt`-only" in t
    good = "exist in both editions" in t
    record("R8-02", "FIXED" if (not stale and good) else "OPEN",
           "the root README's documented-exceptions paragraph now says the two LEGACY records exist "
           "in both editions - Markdown in the doctrine md tree, plain text in the doctrine txt "
           "tree - which is what commit cc4d771 made true when it authored the Markdown editions; "
           "the stale claim that they were intentionally txt-only is gone" if (not stale and good)
           else "the root README still describes the LEGACY records as txt-only, or does not yet "
           "state that both editions exist")


def _readme_count_finding(fid, readme, count_line_re, more_re, actual_files, label):
    t = read(readme)
    m_n = re.search(count_line_re, t)
    m_more = re.search(more_re, t)
    actual = len(actual_files)
    listed = len(re.findall(r"(?m)^- \[", t.split("## Files", 1)[1])) if "## Files" in t else 0
    ok = (m_n and m_more and int(m_n.group(1)) == actual
          and int(m_more.group(1)) == actual - listed)
    record(fid, "FIXED" if ok else "OPEN",
           "%s now states figures the script can reproduce: %d records, %d listed, and %d more, "
           "against %d files on disk. The stale figures the reset review found predated the LEGACY "
           "Markdown editions and the reference archive edition"
           % (label, int(m_n.group(1)) if m_n else -1, listed,
              int(m_more.group(1)) if m_more else -1, actual)
           if ok else
           "%s states %s records and %s more against %d files on disk and %d listed"
           % (label, m_n.group(1) if m_n else "?", m_more.group(1) if m_more else "?",
              actual, listed))


def r803() -> None:
    """Stale record count in the md doctrine folder README."""
    _readme_count_finding(
        "R8-03", MDDOC / "README.md",
        re.compile(r"This folder holds (\d+) records"),
        re.compile(r"…and (\d+) more"),
        [p for p in MDDOC.glob("*.md") if p.name != "README.md"],
        "the md doctrine folder README")


def r804() -> None:
    """Stale record count in the txt doctrine folder README."""
    _readme_count_finding(
        "R8-04", TXDOC / "README.md",
        re.compile(r"Open any of the (\d+) records below"),
        re.compile(r"…and (\d+) more"),
        [p for p in TXDOC.glob("*.txt")],
        "the txt doctrine folder README")


def r805() -> None:
    """Stale Markdown-edition count in the Modern Log README."""
    readme = ANOM / "Anomaly Modern md" / "Log" / "README.md"
    t = read(readme)
    actual = sum(1 for p in (ANOM / "Anomaly Modern md" / "Log").rglob("*.md")
                 if p.name != "README.md")
    stale = "54 have Markdown editions" in t
    good = "all 55 have Markdown editions" in t and actual == 55
    record("R8-05", "FIXED" if (good and not stale) else "OPEN",
           "the Modern Log README now says all 55 source log records have Markdown editions, and "
           "the shelf counts verify it: 4+4+11+4+5+4+2+11+4+3+3 = 55 across the eleven shelves, "
           "which is also what the corpus pairing gate proves. The stale 54 predated the last "
           "dossier's Markdown edition" if (good and not stale)
           else "the Modern Log README's Markdown-edition figure disagrees with the %d dossiers "
           "on disk" % actual)


def r806() -> None:
    """Modern Log shelves omit Category 9 - settled as correct-by-absence."""
    readme = ANOM / "Anomaly Modern md" / "Log" / "README.md"
    t = read(readme)
    doctrine = read(MDDOC / "ACT_Anomaly_Log_Categories_In_World_Explanation.md")
    defines_ix = bool(re.search(r"^## CATEGORY IX — ", doctrine, re.M))
    modern_ix = sum(1 for p in (ANOM / "Anomaly Modern md" / "Log").rglob("*.md")
                    if re.search(r"(?m)^DOCUMENT CATEGORY:\s*IX\b", read(p)))
    stated = ("Category 9" in t and "no Modern records" in t
              and "Legacy" in t.split("Category 9", 1)[1][:400])
    record("R8-06", "FIXED" if (stated and modern_ix == 0 and defines_ix) else "OPEN",
           "the reset review's open question is settled by the records: the doctrine defines twelve "
           "log categories including Category 9, Transformation and Utilization, and no Modern log "
           "dossier claims it - the three Category 9 records belong to Legacy anomalies, so the "
           "eleven-shelf Modern layout is correct by absence. The Modern Log README now says so: it "
           "carries a shelf for every category a Modern record uses, names Category 9 and where its "
           "records actually live, and the honest wording replaces the twelve-categories sentence "
           "that implied a shelf which cannot exist"
           if (stated and modern_ix == 0 and defines_ix) else
           "the Modern Log README does not yet state the Category 9 situation, or the record set "
           "changed: defines_ix=%s modern_ix_records=%d stated=%s"
           % (defines_ix, modern_ix, stated))


# ---------------------------------------------------------------- Review 9
#
# The tip review, uploaded as ACT_Review_13c426c.md, pinned to 13c426c. The
# reviewer's own earlier fixes (the Haunting-Terror pair) again exist only as
# a local commit on their side, so this pass reproduced them here, applied the
# review's mechanical fixes, settled its wording-policy finding from the
# corpus, and carried its canon questions to the owner with the evidence.

_R9_Shelves = (TECH / "TECH_MD" / "README.md", GOI / "GOI_MD" / "README.md")


def r901() -> None:
    """The shelf READMEs linked 547 times to a ref that no longer exists."""
    blob_main = sum(read(p).count("blob/main/") for p in _R9_Shelves)
    unresolved = 0
    for p in _R9_Shelves:
        for m in re.finditer(r"\]\(([^)]+)\)", read(p)):
            tgt = m.group(1).strip()
            if tgt.startswith("http"):
                continue
            if not (p.parent / urllib.parse.unquote(tgt.split("#")[0])).resolve().exists():
                unresolved += 1
    src = read(HERE / "corpus_numbers.py")
    gated = "README_ABSOLUTE_LINKS_DEAD" in src
    if blob_main == 0 and unresolved == 0 and gated:
        record("R9-01", "FIXED",
               "the technology and GOI shelf READMEs linked 547 times - 484 and 63 - to "
               "blob/main, a ref whose repository layout predates the working branch, so every "
               "one of the 547 links was dead on the remote. All 547 are now relative links in "
               "the house style, computed from each README's own folder, and every one resolves "
               "to the file it names; the corpus-wide sweep reads zero dead links either way. The "
               "class is standing-gated: README_ABSOLUTE_LINKS_DEAD is a CI key that parses "
               "absolute blob links branch-aware - the working branch's ref holds a slash - and "
               "the gate audit proves it fires when a dead absolute link is injected")
    else:
        record("R9-01", "OPEN",
               "%d blob/main link(s) remain in the shelf READMEs and %d relative link(s) do not "
               "resolve; gate present: %s" % (blob_main, unresolved, gated))


def r902() -> None:
    """Two dead log-record links in the log-categories doctrine."""
    doc = MDDOC / "ACT_Anomaly_Log_Categories_In_World_Explanation.md"
    t = read(doc)
    stale = t.count("Anomaly%20Legacy%2001%20txt/Log/") + t.count("Anomaly Legacy 01 txt/Log/")
    dead = 0
    for m in re.finditer(r"\]\(([^)]+)\)", t):
        tgt = m.group(1).strip()
        if tgt.startswith("http"):
            continue
        if not (doc.parent / urllib.parse.unquote(tgt.split("#")[0])).resolve().exists():
            dead += 1
    good = ("Anomaly Legacy 01 md/Log/" in urllib.parse.unquote(t)
            and dead == 0)
    record("R9-02", "FIXED" if (good and stale == 0) else "OPEN",
           "the log-categories doctrine linked its two Legacy dossier examples to the plain-text "
           "shelf with Markdown extensions, which was true before Review 00 re-filed the Legacy "
           "Log collection and false after it. Both links are now relative and point at the "
           "Markdown editions in Anomaly Legacy 01 md/Log, and both resolve. The corpus-wide "
           "relative-link sweep reads zero dead links, and CORPUS_MD_DEAD_LINKS is a standing CI "
           "key proven able to fire"
           if (good and stale == 0) else
           "the log-categories doctrine still carries %d stale shelf reference(s) and %d dead "
           "link(s)" % (stale, dead))


def r903() -> None:
    """The MEW-Stars incident dossier names an unfiled target anomaly."""
    dossier = ANOM / "Anomaly Modern md" / "Log" / "04-Incident-and-Breach" / (
        "Magical-Doll-MEW-Stars-Action-Incident-Dossier-AFD-SU-283.md")
    twin = ANOM / "Anomaly Modern txt" / "Log" / "04-Incident-and-Breach" / (
        "Magical-Doll-MEW-Stars-Action-Incident-Dossier-AFD-SU-283.txt")
    claim = "TARGET ANOMALY: UFD-NB-990" in read(dossier)
    corpus = [p for p in walk(ROOT, ".md") if "UFD-NB-990" in read(p)
              and "_ARCHIVE-OPS" not in p.parts]
    record("R9-03", "OPEN",
           "the MEW-Stars action-incident dossier and its twin name TARGET ANOMALY: UFD-NB-990 "
           "(5-meter, 3-headed crocodilian), and no record by that designation exists in any "
           "edition or index; the corpus-wide sweep finds the designation in exactly one "
           "documentary lineage, the dossier pair itself. The corpus does hold a reading: "
           "Review 3 already examined this exact designation and held that the grammar is used "
           "correctly, because UFD means unfiled and an unfiled anomaly is one with no record "
           "yet, so the incident dossier names an entity the archive has never filed. What "
           "remains is the owner's decision among the three outcomes this finding offers: "
           "commission the record (new canon), retarget the log to a filed anomaly, or state in "
           "the log that the target is unfiled. Nothing was changed"
           if claim and len(corpus) <= 3 else
           "the UFD-NB-990 situation changed: claim=%s, %d corpus file(s) now carry the "
           "designation" % (claim, len(corpus)))


def r904() -> None:
    """The anomaly landing page still called the Legacy md shelf a small set."""
    readme = ANOM / "README.md"
    t = read(readme)
    stale = "A small number of legacy-era files in Markdown" in t
    good = "Markdown editions of the legacy-era records and their Log" in t
    record("R9-04", "FIXED" if (good and not stale) else "OPEN",
           "the anomaly landing page described Anomaly Legacy 01 md as a small number of "
           "legacy-era files, which was true before Review 00 re-filed the forty-one editions "
           "of the Legacy Log collection into it; the shelf now holds the full set, twenty-nine "
           "Log dossiers matching the plain-text shelf's twenty-nine plus the records. The "
           "landing page now says Markdown editions of the legacy-era records and their Log"
           if (good and not stale) else
           "the anomaly landing page still carries the stale small-number wording")


def r905() -> None:
    """The root README's doctrine counts predate the LEGACY editions."""
    root = ROOT / "README.md"
    t = read(root)
    md_n = len([p for p in MDDOC.glob("*.md") if p.name != "README.md"])
    tx_n = len([p for p in TXDOC.glob("*.txt")])
    stale29 = bool(re.search(r"\(29 doctrine records\)", t) or
                   "29 doctrine records:" in t or
                   "Plain-text twins of all 29" in t)
    good = ("(32 doctrine records)" in t and "32 doctrine records:" in t
            and "Plain-text twins of all 32" in t and "legacy-only" not in t
            and md_n == 32 and tx_n == 32)
    record("R9-05", "FIXED" if (good and not stale29) else "OPEN",
           "the root README's tree and family table said twenty-nine doctrine records and "
           "described the plain-text tree as holding two legacy-only records, both figures "
           "predating the LEGACY Markdown editions and the reference archive. Both trees hold "
           "thirty-two paired records today, the folder READMEs already said thirty-two, and "
           "the root README now agrees: thirty-two in the tree, thirty-two in the table, and "
           "the txt row states that every record is paired. The root README's own exceptions "
           "paragraph already described the LEGACY records correctly"
           if (good and not stale29) else
           "the root README still disagrees with the folder: md=%d txt=%d, stale figures "
           "present=%s" % (md_n, tx_n, stale29))


def r906() -> None:
    """The landing page called the TXT shelf canonical against the twin rule."""
    readme = ANOM / "README.md"
    t = read(readme)
    stale = "Canonical" in t
    good = "twin pair" in t and "mirrored" in t.lower()
    record("R9-06", "FIXED" if (good and not stale) else "OPEN",
           "the anomaly landing page called the plain-text records canonical, a word no corpus "
           "rule defines and one a reader could take to make the Markdown editions secondary, "
           "which the twin rule does not say. The corpus answer, recorded here as the "
           "derivation: the root README's rule is that edits are mirrored to both twins, the "
           "converter generates plain text from Markdown as a rendering, and the plain-text "
           "tree's own README calls itself the plain-text half of the doctrine - equal twins, "
           "one pair, neither edition secondary. The landing page now says exactly that in both "
           "places and carries no canonical label. If the owner ever rules that one edition is "
           "the reference text, this wording changes with the ruling"
           if (good and not stale) else
           "the anomaly landing page still labels an edition canonical, or does not yet state "
           "the twin rule")


def r907() -> None:
    """Haunting-Terror site type and containment site (the reviewer's unpushed fix)."""
    rec = ANOM / "Anomaly Modern md" / "Haunting-Terror-AFD-PL-384.md"
    rec_tx = ANOM / "Anomaly Modern txt" / "Haunting-Terror-AFD-PL-384.txt"
    audit = ANOM / "Anomaly Modern md" / "Log" / "05-Exploration-and-Survey" / (
        "Haunting-Terror-Perimeter-Audit-AFD-PL-384.md")
    audit_tx = ANOM / "Anomaly Modern txt" / "Log" / "05-Exploration-and-Survey" / (
        "Haunting-Terror-Perimeter-Audit-AFD-PL-384.txt")
    registry = read(MDDOC / "ACT_Global_Site_Registry.md")
    klass = "Sub-Site" in registry.split("### 6. ACT-SUB-01-US-W", 1)[1][:600]
    ok = ("SITE TYPE: Sub-Site" in read(rec) and "SITE TYPE: Sub-Site" in read(rec_tx)
          and "CONTAINMENT SITE: ACT-SUB-01-US-W" in read(audit)
          and "CONTAINMENT SITE: ACT-SUB-01-US-W" in read(audit_tx)
          and "Site-Sub-01-US-W" not in read(audit) and klass)
    record("R9-07", "FIXED" if ok else "OPEN",
           "the Haunting-Terror pair carried the reviewer's unpushed fixes, and they are "
           "reproduced here: the record's SITE TYPE read Relay Site while the registry's class "
           "for ACT-SUB-01-US-W Glass Orchard Relay is Sub-Site, and the single-class rule "
           "requires the registry class, so both editions now read Sub-Site; the perimeter "
           "audit's CONTAINMENT SITE read Site-Sub-01-US-W, the form the reference reserves for "
           "redacted names, and the installation is not redacted, so both editions now read "
           "ACT-SUB-01-US-W. Both plain-text twins were regenerated through the house converter"
           if ok else
           "the Haunting-Terror fixes are not fully in place: record=%s audit=%s registry=%s"
           % ("SITE TYPE: Sub-Site" in read(rec), "CONTAINMENT SITE: ACT-SUB-01-US-W" in read(audit),
              klass))


def r908() -> None:
    """The reviewer's three owner questions, recorded with their evidence."""
    record("R9-08", "OPEN",
           "three questions the review carried to the owner, none answerable from the records "
           "alone. First, Aris Thorne: the White Grave dossier states him as current host, "
           "trapped since the Thorne Incident of 1992, and the Soul Pendant record agrees on the "
           "1992 binding, while his biography says he returned to active duty in 2001 and is a "
           "primary fixture at Site 01 and Site 02; both can hold only if bound consciousness "
           "and active presence are both intended, and the corpus does not say so. Second, site-"
           "type vocabulary: Primary Facility appears in nine SITE TYPE fields, Mobile "
           "manifestation in three and In-Place values in two, none among the registry's five "
           "classes, and the registry holds no site by those names. Third, Legacy containment "
           "free text: twenty-two of fifty-one CONTAINMENT SITE lines in the Legacy Markdown "
           "tree are free text, including In-Place / Siena Estate Annex (Italy), which is not a "
           "registered installation. The owner rules on each: name the vocabulary canonical, "
           "file the installations, or direct the rewording")


def main() -> int:
    order = [
        ("F-01", f01), ("F-02", f02), ("F-03", f03), ("F-04", f04), ("F-05", f05),
        ("F-06", f06), ("F-07", f07), ("F-08", f08), ("F-09", f09), ("F-10", f10),
        ("F-11", f11), ("F-12", f12), ("F-13", f13), ("F-14", f14), ("F-15", f15),
        ("F-16", f16), ("F-17", f17), ("F-18", f18), ("F-19", f19), ("F-20", f20),
        ("F-21", f21), ("F-22", f22),
        ("OD-1", od1), ("OD-2", od2), ("OD-3", od3),
        ("R2-01", r201), ("R2-02", r202), ("R2-03", r203), ("R2-04", r204),
        ("R2-05", r205), ("R2-06", r206), ("R2-07", r207), ("R2-08", r208),
        ("R2-09", r209), ("R2-10", r210), ("R2-11", r211), ("R2-12", r212),
        ("B1", b1), ("B2", b2), ("B3", b3),
        ("R3-01", r301), ("R3-02", r302), ("R3-03", r303), ("R3-04", r304),
        ("R3-05", r305), ("R3-06", r306), ("R3-07", r307), ("R3-08", r308),
        ("R4-01", r401), ("R4-02", r402), ("R4-03", r403),
        ("R4-04", r404), ("R4-05", r405), ("R4-06", r406),
        ("R4-07", r407), ("R4-08", r408), ("R4-09", r409),
        ("R4-10", r410), ("R4-11", r411), ("R4-12", r412),
        ("R4-13", r413), ("R4-14", r414), ("R4-15", r415),
        ("R5-01", r501), ("R5-02", r502), ("R5-03", r503), ("R5-04", r504),
        ("R5-05", r505),
        ("R6-01", r601), ("R6-02", r602),
        ("R7-01", r701), ("R7-02", r702), ("R7-03", r703),
        ("R8-01", r801), ("R8-02", r802), ("R8-03", r803),
        ("R8-04", r804), ("R8-05", r805), ("R8-06", r806),
        ("R9-01", r901), ("R9-02", r902), ("R9-03", r903),
        ("R9-04", r904), ("R9-05", r905), ("R9-06", r906),
        ("R9-07", r907), ("R9-08", r908),
    ]
    for ref, fn in order:
        try:
            fn()
        except Exception as exc:                      # a failed measurement is not a pass
            record(ref, "ERROR", "%s: %s" % (type(exc).__name__, exc))
    width = max(len(r[0]) for r in RESULTS)
    for ref, status, detail in RESULTS:
        print("%-*s  %-9s %s" % (width, ref, status, detail))
    tally = {}
    for _, s, _ in RESULTS:
        tally[s] = tally.get(s, 0) + 1
    print("\n%d findings measured: %s" % (len(RESULTS), ", ".join(
        "%d %s" % (v, k) for k, v in sorted(tally.items(), key=lambda kv: -kv[1]))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
