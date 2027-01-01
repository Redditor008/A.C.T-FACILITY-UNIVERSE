#!/usr/bin/env python3
"""Prove every defect gate in corpus_numbers.py actually fires.

A gate that reads 0 proves nothing on its own: it may be blind. On 2026-10-23
TXT_NARROW_BAR_LINES read 0 while 5,870 narrow bars sat in the corpus, because
its width test used set(x) > set("═ "), which tests proper superset rather than
"is not made only of bar characters". The 0 was an artefact of the bug, and a
figure quoted from it in a report had to be withdrawn.

This tool copies the corpus to a scratch directory, injects the exact defect
each gate claims to catch, and confirms the number moves. It never writes to the
real corpus. Run it after editing corpus_numbers.py.

    python3 _ARCHIVE-OPS/tools/gate_audit.py

Exit code is the number of blind gates, so a batch can fail on it.
"""
from __future__ import annotations

import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[2]
DOC = "A.C.T Universe Document"
MD = f"{DOC}/A.C.T .md Document/ACT_Facility_Archive_Overview.md"
TX = f"{DOC}/A.C.T .txt Document/ACT_Facility_Archive_Overview.txt"
TWIN = f"{DOC}/A.C.T Technology Document/TECH_TXT/TECH-ACT-047-Phase-Stable-Silicone.txt"
README = f"{DOC}/README.md"
WIDE = "word " * 40  # 200 characters, past the 118 limit


def resolve_target(repo: pathlib.Path, rel: str) -> pathlib.Path:
    """Locate an injection target, tolerating a folder reorganisation.

    Owner ruling 2026-10-25: the anomaly Log folders were divided into
    per-category subfolders and every injection target written as a flat Log
    path broke with FileNotFoundError, which aborts the whole suite instead of
    reporting one stale path. Targets stay written as full paths so the intent
    remains readable, but a missing path now falls back to a unique basename
    search inside the copied repo. An ambiguous or absent basename is a hard
    error, never a silent skip, because a suite that quietly tests nothing is
    the failure this file exists to prevent.
    """
    direct = repo / rel
    if direct.is_file():
        return direct
    hits = [p for p in repo.rglob(pathlib.Path(rel).name) if p.is_file()]
    if len(hits) != 1:
        raise SystemExit(
            f"injection target not resolvable: {rel} "
            f"({len(hits)} candidates for that basename)"
        )
    return hits[0]


def measure(work: pathlib.Path) -> dict[str, str]:
    out = subprocess.run(
        [sys.executable, "_ARCHIVE-OPS/tools/corpus_numbers.py"],
        capture_output=True, text=True, cwd=work,
    ).stdout
    return dict(l.split(" ", 1) for l in out.split("\n") if " " in l)


# (gate, target, kind, payload). kind: append text, strip the H1, double the
# trailing newline, or delete the file outright.
TEXT_TESTS = [
    ("RECORDS_NOT_ONE_H1", MD, "append", "\n\n# Second Heading\n"),
    ("RECORDS_ZERO_H1", MD, "strip_h1", None),
    ("BAD_EOF", MD, "dbl_nl", None),
    ("ODD_FENCE", MD, "append", "\n\n```text\nunclosed\n"),
    ("TXT_BOLD_FILES", TX, "append", "\n**bolded**\n"),
    ("TXT_LINK_FILES", TX, "append", "\nsee [x](http://example)\n"),
    ("TXT_BACKTICK_FILES", TX, "append", "\n`code`\n"),
    ("TXT_MD_HEADING_FILES", TX, "append", "\n## Heading\n"),
    ("TXT_MD_RULE_LINES", TX, "append", "\n---\n"),
    ("TXT_MD_ITALIC_SPANS", TX, "append", "\n*emphasised*\n"),
    # Any .txt line over 118, box rows included. The payload must exceed the limit
    # itself, which is the mistake an earlier wide-line injection made at 80 chars.
    ("TXT_LINES_OVER_118", TX, "append", "\n" + ("x" * 140) + "\n"),
    # A story twin that drifts from its .md. Target must be a twin whose .md
    # exists, or the gate has nothing to compare against.
    ("STORY_TWIN_WORD_DRIFT",
     f"{DOC}/ACT MAIN STORY/Chapters/Epilogue-00-The-Archive-Still-Breathes.txt",
     "append", "\n" + ("drift padding words " * 90) + "\n"),
    # Target must be a record the gate currently passes. Pointing this at a record
    # already counted made the audit call it blind: deleting a field from an
    # already-off-shape registry changes nothing.
    ("TECH_RECORDS_REGISTRY_OFF_SHAPE",
     "A.C.T Universe Document/A.C.T Technology Document/TECH_MD/"
     "TECH-GOI-072-1-Iron-Meridian-Suppression-Collar-and-Restraint-Harness.md",
     "drop_line", "TECHNOLOGY DESIGNATION"),
    # An entry heading that carries no date and no title still counts as an entry
    # but cannot be ordered or cited. Appended to the Patch Saver itself, which
    # lives under _ARCHIVE-OPS and so is skipped by the document-shape gates.
    ("PATCH_SAVER_ENTRIES_OFF_SHAPE",
     "_ARCHIVE-OPS/PATCH SAVER/Technology_Phase_Patch_Saver.md",
     "append", "\n## Prompt End Update, no date and no title\n"),
    ("BOXDRAW_CHARACTERS", TX, "append", "\n\u2550" * 3 + "\n"),
    # A narrow rule must sit alone to count: flanked by pipe rows it belongs to a
    # box and has to match those cells instead.
    ("TXT_NARROW_BAR_LINES", TX, "append", "\n+" + "-" * 48 + "+\n" + "x" * 100 + "\n"),
    ("DOUBLED_RULE_LINES", TX, "append", "\n+" + "=" * 48 + "+\n+" + "=" * 48 + "+\n"),
    ("THIN_READMES", "A.C.T Universe Document/ACT MAIN STORY/Outlines/README.md", "thin", None),
    ("TECH_RECORDS_UNDER_1800", "A.C.T Universe Document/A.C.T Technology Document/TECH_MD/TECH-ACT-001-Reality-Stabilization-Anchor-System.md", "truncate", None),
    ("MD_BOLD_IN_HEADING_LINES", MD, "append", "\n\n## **Bold Heading**\n"),
    ("TITLE_STACK_DOCUMENTS", MD, "stack", None),
    # Target must be a chapter the gate currently passes. Chapter 02 was
    # hand-verified clean with a highest shared word run of two, well under the
    # threshold of five, so an injected reworded duplicate has to be what fires it.
    # Target must be a chapter the gate currently passes. Chapter 12 was
    # hand-verified clean, so the injected line is what has to fire it.
    ("STORY_LOWERCASE_SENTENCE_STARTS",
     "A.C.T Universe Document/ACT MAIN STORY/Chapters/Chapter-12-The-Second-Self-Erasure.md",
     "append", "Filters changed. seal grids recalibrated. pressure lines held."),
    # A README the link gates currently pass. The payload points at a file that
    # does not exist, which is the exact defect a reader hits first.
    # An Experiment and Testing dossier that currently reads CATEGORY III, which
    # is correct. Flipping it to IV is the defect the gate exists to catch.
    # A house-form dossier that currently passes. Stripping the numbered section
    # headers is the flat shape the owner corrected, so this must fire.
    # A dossier whose category title currently matches the doctrine exactly.
    # Truncating it is the defect the substring clause used to miss, so it must fire.
    # A dossier carrying all four house-form markers. Stripping the purpose block
    # is the regression, so this must fire.
    # A dossier that currently names its primary file. Dropping the line is the
    # defect, so this must fire.
    ("LOG_PRIMARY_FILE_GAPS",
     "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Log/"
     "04-Incident-and-Breach/Magical-Doll-MEW-Stars-Action-Incident-Dossier-AFD-SU-283.txt",
     "dropprimary", None),
    ("LOG_MARKER_GAPS",
     "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Log/"
     "02-Interview-and-Testimony/Helping-Hand-Interview-Testimony-Dossier-AFD-SU-019.txt",
     "stripmarker", None),
    ("LOG_CATEGORY_MISMATCHES",
     "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Log/"
     "Circus-Monster-Recovered-Diary-Dossier-AFD-SU-507.txt",
     "trunclabel", None),
    ("LOG_HOUSE_FORM_DEFECTS",
     "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 txt/Log/"
     "MACHINE-Heart-Transformation-Utilization-Dossier-AFD-OB-017.txt",
     "desect", None),
    ("LOG_CATEGORY_MISMATCHES",
     "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 txt/Log/"
     "MACHINE-Heart-Experiment-Testing-Dossier-AFD-OB-017.txt",
     "recat", None),
    ("README_BROKEN_LINKS",
     "A.C.T Universe Document/Junior Handbook/README.md",
     "append", "[Missing](This-File-Does-Not-Exist.md)"),
    ("README_DEAD_ENDS",
     "A.C.T Universe Document/ACT MAIN STORY/Outlines/README.md",
     "strip_links", None),
    ("STORY_OPENING_REPEATS",
     "A.C.T Universe Document/ACT MAIN STORY/Chapters/Chapter-02-Wounds-in-the-Archive.md",
     "reword_dup", None),
    ("TXT_WIDE_PROSE_LINES", TX, "append", "\n" + WIDE + "\n"),
    ("MD_WIDE_PROSE_LINES", MD, "append", "\n" + WIDE + "\n"),
    # A live anomaly file format template that drops its Box Class option list.
    # The target must be a template that currently passes, so the option list is
    # removed and the gate has to notice the field definition is gone. The
    # worked example inside the same document still carries a BOX CLASS line,
    # which is why the gate tests for the option list and not for any match.
    ("ANOMALY_TEMPLATE_BOX_CLASS_MISSING",
     "A.C.T Universe Document/A.C.T .md Document/ACT_Anomaly_Standard_Format.md",
     "drop_line", "BOX CLASS: [Small Box"),
    # A live anomaly file format template that drops its file metadata block.
    ("ANOMALY_TEMPLATE_FILE_METADATA_MISSING",
     "A.C.T Universe Document/A.C.T .md Document/ACT_Anomaly_Standard_Format.md",
     "drop_line", "FILE CREATED:"),
    # A filed anomaly record that loses its Box Class line. The target must be a
    # record the gate currently passes, so the removed line is the defect.
    ("ANOMALY_RECORD_BOX_CLASS_MISSING",
     "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/"
     "AFS-312-Anti-Force-Shock-AFD-OB-312.md",
     "drop_line", "BOX CLASS:"),
    # A filed anomaly record that loses its file metadata block.
    ("ANOMALY_RECORD_FILE_METADATA_MISSING",
     "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/"
     "AFS-312-Anti-Force-Shock-AFD-OB-312.md",
     "drop_line", "FILE CREATED:"),
    # The exemption probe. This record is exempt because its own body states
    # that its filed entries must be redacted. Removing that statement takes
    # away the ground for the exemption, so the gates must start counting the
    # record, which still carries no Box Class and no file metadata. A gate
    # that stayed at 0 here would be an exemption hiding a defect.
    ("ANOMALY_RECORD_BOX_CLASS_MISSING",
     "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/"
     "[BLANK]-ANM-BL-BL-XXXX.md",
     "drop_exemption", None),
    ("ANOMALY_RECORD_FILE_METADATA_MISSING",
     "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/"
     "[BLANK]-ANM-BL-BL-XXXX.md",
     "drop_exemption", None),
    # A file whose whole name is an extension. pathlib gives it no suffix, so
    # every suffix-matching gate in this suite skips it and no count sees it.
    # That is how `_ARCHIVE-OPS/STORY WRITING RULE/.txt` held the word
    # PLACEHOLDER for as long as it existed without a single gate noticing.
    # The injection creates exactly that shape, so the gate has to count it.
    ("EXTENSION_NAMED_FILES",
     "A.C.T Universe Document/A.C.T .md Document/ACT_Anomaly_Standard_Format.md",
     "create_dotfile", ".txt"),
    # A redacted value written in the unspaced form. The second fixed spelling
    # rule says a value is `[ REDACTED ]` and a name is `[REDACTED]`, so a
    # field whose whole value is the marker must carry the spaced form.
    ("REDACTED_VALUE_SPACING",
     "A.C.T Universe Document/ACT MAIN STORY/Chapters/Chapter-01-Correction-Order.md",
     "unspace_redaction", None),
    # A list that opens with a hyphen bullet and continues with an em dash. The
    # em dash is not a Markdown bullet, so the reader sees one list item and
    # then a paragraph where the rest of the list should be. The target must be
    # a document that currently carries no mixed block, so the injected pair is
    # the only thing the gate can be counting.
    ("MIXED_LIST_MARKERS", MD, "append", "\n- injected first item\n— injected second item\n"),
    # A word count quoted in the story index that no longer matches the file it
    # describes. The index claimed it was generated and could not drift, and
    # quoted a pair that was stale in one figure and wrong in one comparison.
    ("STORY_INDEX_WORD_COUNTS",
     "A.C.T Universe Document/ACT MAIN STORY/00-Story-Index.md",
     "append", "\nThe manuscript is 99,999 words.\n"),
    # A reading-order entry that points at a file which is not there. The story
    # index gave its reading order as backticked paths, so a rename in the story
    # folder would have broken the map with nothing to notice it.
    ("STORY_INDEX_LINKS",
     "A.C.T Universe Document/ACT MAIN STORY/00-Story-Index.md",
     "append", "\n[Ghost chapter](Chapters/Chapter-99-Not-Here.md)\n"),
    # R00-03 (Review 00): the Class Reference states its own word count in its
    # intro. One extra word in the reference must make the stated-count gate
    # fire, because the figure the intro states has stopped being the figure
    # the file holds.
    ("REFERENCE_STATED_WORD_COUNT",
     "A.C.T Universe Document/A.C.T .md Document/"
     "ACT_Complete_Designation_and_Class_Reference.md",
     "append", "\nExtra\n"),
    # R00-04 (Review 00 continuation): a declaration added to a Markdown
    # edition must reach its plain-text twin. Stamping the live Classification
    # Manual without regenerating its twin must make the declaration-drift
    # gate fire, because the twin would no longer say what the md says.
    ("CORPUS_TWIN_DECLARATION_DRIFT",
     "A.C.T Universe Document/A.C.T .md Document/"
     "ACT_Anomaly_Classification_Manual.md",
     "append", "\n### Archive Standing\n"),
    # Review 9 (F1): an absolute GitHub blob link whose path is not in the
    # tree is dead wherever it points. Injecting one into the technology
    # shelf's landing page must fire the absolute-link gate.
    ("README_ABSOLUTE_LINKS_DEAD",
     "A.C.T Universe Document/A.C.T Technology Document/TECH_MD/README.md",
     "append",
     "\n[Ghost](https://github.com/Redditor008/A.C.T-FACILITY-UNIVERSE/blob/main/nope-not-here.md)\n"),
    # Review 9 (F2): a relative link to a file that does not exist is dead.
    # Injecting one into the log-categories doctrine must fire the corpus
    # link gate.
    ("CORPUS_MD_DEAD_LINKS",
     "A.C.T Universe Document/A.C.T .md Document/"
     "ACT_Anomaly_Log_Categories_In_World_Explanation.md",
     "append", "\n[Ghost](nope-not-here.md)\n"),
    # Owner rule 2026-12-29: no link may embed the arena session branch ref.
    # Injecting one must fire the arena-link gate even though the target
    # exists, because the defect is the ref, not the path.
    ("ARENA_BRANCH_LINKS",
     "A.C.T Universe Document/A.C.T Anomaly Document/ANOMALY_RECORD_INDEX.md",
     "append",
     "\n[Ghost](https://github.com/Redditor008/A.C.T-FACILITY-UNIVERSE/"
     "blob/arena/01a0ab57-a-c-t-facility-universe/README.md)\n"),
    # Owner rule 2026-12-29, merge-proof links: an absolute link must point at
    # an immutable commit hash, never a branch ref. Injecting a blob/main link
    # into the handoff log must fire this key even though the target exists -
    # main moves, a commit hash does not.
    ("BRANCH_REF_LINKS",
     "_ARCHIVE-OPS/REVIEWER_HANDOFF.md",
     "append",
     "\n[Ghost](https://github.com/Redditor008/A.C.T-FACILITY-UNIVERSE/"
     "blob/main/README.md)\n"),
]
# A relocation rather than an edit. The Log folders are divided into
# per-category shelves, and the defect is a dossier standing in the wrong place,
# which no text injection can express.
MOVE_TESTS = [
    # A dossier correctly shelved under its category today. Lifting it back into
    # the flat Log root is the regression the shelf gate exists to catch.
    ("LOG_SHELF_MISMATCHES",
     "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Log/"
     "03-Experiment-and-Testing/Shadow-Shark-Experiment-Testing-Dossier-AFD-SU-010.txt",
     "up"),
]

DELETE_TESTS = [
    ("TECH_UNPAIRED_TWINS", TWIN),
    # A GOI plain-text twin removed is the corpus pairing gate's exact defect:
    # the Markdown edition stands, its twin does not, and the gate must name it.
    ("CORPUS_UNPAIRED_TWINS",
     f"{DOC}/A.C.T GOI Document/GOI_TXT/GOI-BS-T-027-Anstrall-Market.txt"),
    ("ROOT_FOLDERS_WITHOUT_README", README),
    ("FOLDERS_WITHOUT_README", "A.C.T Universe Document/ACT MAIN STORY/Characters/README.md"),
    # Modern anomaly navigation is paired by relative path across the TXT and MD
    # trees. Removing an MD landing page must flag its shelf and matching TXT shelf.
    ("FOLDERS_WITHOUT_README",
     "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/README.md"),
    ("FOLDERS_WITHOUT_README",
     "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Log/README.md"),
    ("FOLDERS_WITHOUT_README",
     "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Log/"
     "01-Recovery-and-Discovery/README.md"),
]


def main() -> int:
    work = pathlib.Path(tempfile.mkdtemp(prefix="gate_audit_"))
    try:
        shutil.copytree(ROOT, work / "repo", symlinks=True)
        repo = work / "repo"
        base = measure(repo)
        blind: list[str] = []
        print(f"{'GATE':34} {'BASE':>6} {'AFTER':>6}  VERDICT")
        print("-" * 62)
        for gate, rel, kind, payload in TEXT_TESTS:
            tgt = resolve_target(repo, rel)
            orig = tgt.read_text(encoding="utf-8")
            made: pathlib.Path | None = None
            try:
                if kind == "unspace_redaction":
                    # Write the unspaced marker where a spaced one stands, which
                    # is the exact confusion the rule exists to prevent.
                    tgt.write_text(
                        orig.replace("Reason for treatment: [ REDACTED ]",
                                     "Reason for treatment: [REDACTED]"),
                        encoding="utf-8",
                    )
                elif kind == "create_dotfile":
                    # Write a file whose entire name is an extension. It carries
                    # no suffix, so it is invisible to every suffix-matching gate
                    # in the suite; the extension-name gate is the one that has
                    # to see it, and it is counted on the file's name.
                    made = tgt.parent / payload
                    made.write_text("PLACEHOLDER", encoding="utf-8")
                elif kind == "truncate":
                    body = orig.split("\n")
                    tgt.write_text("\n".join(body[:40]), encoding="utf-8")
                elif kind == "thin":
                    tgt.write_text("# Outlines\n\nToo thin.\n", encoding="utf-8")
                elif kind == "repeat":
                    body = orig.split("\n\n")
                    tgt.write_text(
                        "\n\n".join(body[:2] + [body[1]] + body[2:]), encoding="utf-8"
                    )
                elif kind == "reword_dup":
                    # Insert a near-identical copy of the second paragraph with one
                    # word altered. An exact repeat would prove the gate fires; only
                    # a reworded copy proves it fires on paraphrase, which is the
                    # failure the previous exact-fragment version was blind to.
                    paras = orig.split("\n\n")
                    words = paras[1].split(" ")
                    words[len(words) // 2] = words[len(words) // 2] + "s"
                    tgt.write_text(
                        "\n\n".join(paras[:2] + [" ".join(words)] + paras[2:]),
                        encoding="utf-8",
                    )
                elif kind == "dropprimary":
                    # Remove the PRIMARY FILE line. This is the defect one dossier
                    # carried by hand: a supplementary dossier that names no anomaly
                    # to be filed against.
                    tgt.write_text(
                        re.sub(r"^PRIMARY FILE:.*\n", "", orig, flags=re.M),
                        encoding="utf-8",
                    )
                elif kind == "stripmarker":
                    # Remove a CATEGORY PURPOSE block. This is the regression the
                    # marker gate exists to catch: a dossier that has silently lost
                    # the statement of what it is for.
                    m = re.search(r"\n\nCATEGORY PURPOSE:\n(?:[^\n]+\n)+", orig)
                    tgt.write_text(orig.replace(m.group(0), "\n", 1), encoding="utf-8")
                elif kind == "trunclabel":
                    # Drop the trailing word Dossier from a DOCUMENT CATEGORY title.
                    # This is the exact defect 5 files carried by hand, which the
                    # substring comparison let through while reading 0.
                    tgt.write_text(
                        orig.replace(
                            "CATEGORY XII \u2014 Personal & Recovered Journal Dossier",
                            "CATEGORY XII \u2014 Personal & Recovered Journal",
                        ),
                        encoding="utf-8",
                    )
                elif kind == "desect":
                    # Remove the numbered SECTION headers, which is what turns a
                    # house-form dossier back into the flat generic shape the owner
                    # corrected. The body is left intact so only the structure goes.
                    tgt.write_text(
                        re.sub(r"SECTION\s+\d+\s*\u2014\s*", "SECTION \u2014 ", orig),
                        encoding="utf-8",
                    )
                elif kind == "recat":
                    # Swap the category number on the DOCUMENT CATEGORY line only.
                    # This is the exact defect the owner found by hand: an
                    # Experiment and Testing dossier claiming CATEGORY IV, which
                    # the doctrine reserves for Incident and Breach.
                    tgt.write_text(
                        re.sub(r"(DOCUMENT CATEGORY:\s*)CATEGORY\s+III",
                               r"\1CATEGORY IV", orig),
                        encoding="utf-8",
                    )
                elif kind == "strip_links":
                    # Remove every link and leave the words, which turns a README
                    # that points somewhere into one that describes and then stops.
                    tgt.write_text(
                        re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", orig), encoding="utf-8"
                    )
                elif kind == "stack":
                    body = orig.split("\n")
                    tgt.write_text(
                        body[0] + "\n\n## Stack A\n\n## Stack B\n\n" + "\n".join(body[1:]),
                        encoding="utf-8",
                    )
                elif kind == "append":
                    tgt.write_text(orig.rstrip("\n") + "\n" + payload, encoding="utf-8")
                elif kind == "drop_line":
                    # Remove every line containing the payload. Used to delete a
                    # registry field so the registry-shape gate has something to catch.
                    tgt.write_text(
                        "\n".join(l for l in orig.split("\n") if payload not in l),
                        encoding="utf-8",
                    )
                elif kind == "drop_exemption":
                    # Remove the sentence that grants a record its own redaction
                    # rule. The record then has no declared ground for
                    # exemption, so the record gates must start counting it.
                    tgt.write_text(
                        re.sub(
                            r"(?ms)^2\. ARCHIVAL REDACTION: All public-facing "
                            r"entries for this anomaly\n.*?\n\n",
                            "",
                            orig,
                        ),
                        encoding="utf-8",
                    )
                elif kind == "strip_h1":
                    tgt.write_text(
                        "\n".join(l for l in orig.split("\n") if not l.startswith("# ")),
                        encoding="utf-8",
                    )
                else:
                    tgt.write_text(orig.rstrip("\n") + "\n\n\n", encoding="utf-8")
                after = measure(repo).get(gate, "MISSING")
            finally:
                tgt.write_text(orig, encoding="utf-8")
                if made is not None and made.exists():
                    made.unlink()
            fired = after not in ("MISSING", base.get(gate))
            if not fired:
                blind.append(gate)
            print(f"{gate:34} {base.get(gate):>6} {after:>6}  {'FIRES' if fired else '*** BLIND ***'}")
        for gate, rel in DELETE_TESTS:
            tgt = resolve_target(repo, rel)
            bak = tgt.read_bytes()
            try:
                tgt.unlink()
                after = measure(repo).get(gate, "MISSING")
            finally:
                tgt.write_bytes(bak)
            fired = after not in ("MISSING", base.get(gate))
            if not fired:
                blind.append(gate)
            print(f"{gate:34} {base.get(gate):>6} {after:>6}  {'FIRES' if fired else '*** BLIND ***'}")
        for gate, rel, kind in MOVE_TESTS:
            tgt = resolve_target(repo, rel)
            dest = tgt.parent.parent / tgt.name
            tgt.rename(dest)
            try:
                after = measure(repo).get(gate, "MISSING")
            finally:
                dest.rename(tgt)
            fired = after not in ("MISSING", base.get(gate))
            if not fired:
                blind.append(gate)
            print(f"{gate:34} {base.get(gate):>6} {after:>6}  "
                  f"{'FIRES' if fired else '*** BLIND ***'}")
        total = len(TEXT_TESTS) + len(DELETE_TESTS) + len(MOVE_TESTS)
        print("-" * 62)
        print(f"gates tested {total} | fired {total - len(blind)} | blind {len(blind)}")
        if blind:
            print("blind gates: " + ", ".join(blind))
        return len(blind)
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    raise SystemExit(main())
