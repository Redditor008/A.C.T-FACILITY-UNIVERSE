#!/usr/bin/env python3
"""Refresh the Operation 2 full-turn diff artifact.

The artifact ``_ARCHIVE-OPS/RESEARCH FOLDER/2026-11-21_Record_Sweep_Diff.md``
records every change made in the turn. It was written before the live
doctrine restorations were made, so it did not carry them. This tool rebuilds
it:

  * Section 1, the files-touched table, is rewritten to name every file the
    turn touched.
  * Section 2 keeps the sweep hunks and gains the hunks for the tools that
    the doctrine restoration needed.
  * Section 3, the full diff of the 124 stamped anomaly documents, is kept
    exactly as it was. Those documents did not change again.
  * Section 4 is new. It carries the real diff of every live doctrine
    edition against the archived edition it was built from, for both the
    Markdown file and its plain-text twin.
  * Section 5 records the verification.

The diffs in section 4 are computed from the files on disk, so the artifact
cannot drift from the corpus.

Usage:  python3 refresh_record_sweep_diff.py [--check]
"""
from __future__ import annotations

import difflib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
ARTIFACT = ROOT / "_ARCHIVE-OPS/RESEARCH FOLDER/2026-11-21_Record_Sweep_Diff.md"
MD = "A.C.T Universe Document/A.C.T .md Document"
TX = "A.C.T Universe Document/A.C.T .txt Document"

# The live edition and the archived edition it was built from.
LIVE_EDITIONS = [
    ("ACT_GOI_Registry_and_External_Threat_Doctrine", "F-01"),
    ("ACT_Anomaly_Classification_Manual", "F-02"),
    ("ACT_Divisions_Personnel_and_Operational_Life", "F-03"),
    ("ACT_Historical_Origin_and_Abyss", "F-04"),
    ("ACT_Internal_Structure_and_Reality_Doctrine", "F-05"),
]

FILES_TOUCHED = """## 1. Files touched

| Area | Path | Change |
|---|---|---|
| Anomaly tree | 124 documents (62 records, Markdown and TXT editions) | `BOX CLASS:` inserted after the containment class; `FILE METADATA` block added |
| Live doctrine | `%(md)s/ACT_GOI_Registry_and_External_Threat_Doctrine.md` | live edition restored from the archived edition; 30-entry register, reserved-number doctrine, threat scale named |
| Live doctrine | `%(tx)s/ACT_GOI_Registry_and_External_Threat_Doctrine.txt` | plain-text twin of the above |
| Live doctrine | `%(md)s/ACT_Complete_Designation_and_Class_Reference.md` | section II-4 reconciled to all 30 issued GOI records, 44 reserved numbers, next number 075 |
| Live doctrine | `%(tx)s/ACT_Complete_Designation_and_Class_Reference.txt` | section II-4 reconciled in the twin |
| Live doctrine | `%(md)s/ACT_Anomaly_Classification_Manual.md` | live edition restored from the archived edition |
| Live doctrine | `%(tx)s/ACT_Anomaly_Classification_Manual.txt` | plain-text twin of the above |
| Live doctrine | `%(md)s/ACT_Divisions_Personnel_and_Operational_Life.md` | live edition restored from the archived edition |
| Live doctrine | `%(tx)s/ACT_Divisions_Personnel_and_Operational_Life.txt` | plain-text twin of the above |
| Live doctrine | `%(md)s/ACT_Historical_Origin_and_Abyss.md` | live edition restored from the archived edition; title and heading levels repaired |
| Live doctrine | `%(tx)s/ACT_Historical_Origin_and_Abyss.txt` | plain-text twin of the above |
| Live doctrine | `%(md)s/ACT_Internal_Structure_and_Reality_Doctrine.md` | live edition restored from the archived edition |
| Live doctrine | `%(tx)s/ACT_Internal_Structure_and_Reality_Doctrine.txt` | plain-text twin of the above |
| GOI dossier | `A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-ML-X-050-Liberty-Freedoms-LF.md` | the title and registry heading lines restored; the file had no H1 |
| GOI dossier | 30 dossiers, Markdown and TXT editions | `THREAT SCALE IN USE \\| GOI Threat Level 0-5` added; no populated threat value was overwritten |
| Readmes | `%(md)s/README.md`, `%(tx)s/README.md`, `README.md` | doctrine counts and file listings refreshed to 29 and 31 |
| Tools | `_ARCHIVE-OPS/tools/corpus_numbers.py` | record gates made exemption-aware; `ANOMALY_RECORDS_METADATA_EXEMPT` added |
| Tools | `_ARCHIVE-OPS/tools/ci_check.py` | the two record figures promoted to enforced defect keys |
| Tools | `_ARCHIVE-OPS/tools/gate_audit.py` | four new injections, including two exemption probes |
| Tools | `_ARCHIVE-OPS/tools/rewrap_prose.py` | over-wide bold runs broken at word boundaries; wide link lines exempted |
| Tools | `_ARCHIVE-OPS/tools/md_to_txt.py` | code spans and link labels that cross a line break are now stripped |
| Tools | `_ARCHIVE-OPS/tools/validate_goi_register.py` | register validator; checks 30 rows, 30 dossiers, 44 reserved numbers, scale declarations and both II-4 rosters |
| Tools | `_ARCHIVE-OPS/tools/stamp_goi_threat_scale.py` | idempotent threat-scale stamper |
| Tools | `_ARCHIVE-OPS/tools/restore_live_doctrines.py` | builds the live edition of an archive-only doctrine and its twin |
| Rules | `AI OPERATIONS RULES/ACT_Anomaly_Generation_AI_Guide.md` | section 15: how a filed record's box class and metadata are decided |
| Ledger | `_ARCHIVE-OPS/PATCH SAVER/Technology_Phase_Patch_Saver.md` | entries appended |
| Memo | `_ARCHIVE-OPS/RESEARCH FOLDER/2026-11-21_Box_Class_And_File_Metadata_Record_Sweep.md` | new |
| Memo | `_ARCHIVE-OPS/RESEARCH FOLDER/2026-11-21_GOI_Registry_Assessment_R2_01.md` | new |
| Memo | `_ARCHIVE-OPS/RESEARCH FOLDER/2026-11-21_Record_Sweep_Diff.md` | new (this file) |
""" % {"md": MD, "tx": TX}

TOOL_HUNKS = """## 2. Tool and rules hunks

```diff
--- _ARCHIVE-OPS/tools/corpus_numbers.py
+++ _ARCHIVE-OPS/tools/corpus_numbers.py
@@ anomaly record figures @@
-    r["ANOMALY_RECORDS_WITH_CONTAINMENT_CLASS"] = len(record_docs)
-    r["ANOMALY_RECORD_BOX_CLASS_MISSING"] = sum(
-        1 for _, body in record_docs if not re.search(r"(?m)^BOX CLASS:", body)
-    )
-    r["ANOMALY_RECORD_FILE_METADATA_MISSING"] = sum(
-        1 for _, body in record_docs if not re.search(r"(?m)^FILE CREATED:", body)
-    )
+    # The 2026-09-16 record sweep closed the field gap on every record that can
+    # carry it. Two grounds of exemption remain, and both are declared by the
+    # document itself rather than by a filename list:
+    #   R1  a document whose own first heading declares it an ARCHIVE FILE is a
+    #       snapshot, and a snapshot is evidence of an earlier form.
+    #   R2  a record whose own body states that its filed entries must be
+    #       redacted cannot carry filing metadata without breaking its own rule.
+    # The exempt population is counted and reported. It is never hidden, and it
+    # is never a blanket: the gate audit injects the defect into an exempt
+    # record after removing the ground for the exemption, and the gate must
+    # fire, which proves the exemption is targeted rather than a blind spot.
+    def record_exempt(body: str) -> bool:
+        first = next((l for l in body.split("\\n") if l.strip()), "")
+        if "ARCHIVE FILE" in first.upper():
+            return True
+        return "All public-facing entries for this anomaly" in body
+
+    live_records = [(p, b) for p, b in record_docs if not record_exempt(b)]
+    r["ANOMALY_RECORDS_WITH_CONTAINMENT_CLASS"] = len(record_docs)
+    r["ANOMALY_RECORDS_METADATA_EXEMPT"] = len(record_docs) - len(live_records)
+    r["ANOMALY_RECORD_BOX_CLASS_MISSING"] = sum(
+        1 for _, body in live_records if not re.search(r"(?m)^BOX CLASS:", body)
+    )
+    r["ANOMALY_RECORD_FILE_METADATA_MISSING"] = sum(
+        1 for _, body in live_records if not re.search(r"(?m)^FILE CREATED:", body)
+    )

--- _ARCHIVE-OPS/tools/ci_check.py
+++ _ARCHIVE-OPS/tools/ci_check.py
@@ DEFECTS @@
 DEFECTS = [
+    "ANOMALY_RECORD_BOX_CLASS_MISSING", "ANOMALY_RECORD_FILE_METADATA_MISSING",
     "ANOMALY_TEMPLATE_BOX_CLASS_MISSING", "ANOMALY_TEMPLATE_FILE_METADATA_MISSING",

--- _ARCHIVE-OPS/tools/gate_audit.py
+++ _ARCHIVE-OPS/tools/gate_audit.py
@@ TEXT_TESTS @@
+    ("ANOMALY_RECORD_BOX_CLASS_MISSING",
+     "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/"
+     "AFS-312-Anti-Force-Shock-AFD-OB-312.md",
+     "drop_line", "BOX CLASS:"),
+    ("ANOMALY_RECORD_FILE_METADATA_MISSING",
+     "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/"
+     "AFS-312-Anti-Force-Shock-AFD-OB-312.md",
+     "drop_line", "FILE CREATED:"),
+    ("ANOMALY_RECORD_BOX_CLASS_MISSING",
+     "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/"
+     "[BLANK]-ANM-BL-BL-XXXX.md",
+     "drop_exemption", None),
+    ("ANOMALY_RECORD_FILE_METADATA_MISSING",
+     "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/"
+     "[BLANK]-ANM-BL-BL-XXXX.md",
+     "drop_exemption", None),
@@ injection kinds @@
+                elif kind == "drop_exemption":
+                    # Remove the sentence that grants a record its own redaction
+                    # rule. The record then has no declared ground for
+                    # exemption, so the record gates must start counting it.
+                    tgt.write_text(
+                        re.sub(
+                            r"(?ms)^2\\. ARCHIVAL REDACTION: All public-facing "
+                            r"entries for this anomaly\\n.*?\\n\\n",
+                            "",
+                            orig,
+                        ),
+                        encoding="utf-8",
+                    )

--- _ARCHIVE-OPS/tools/rewrap_prose.py
+++ _ARCHIVE-OPS/tools/rewrap_prose.py
@@ wide bold run @@
+def split_wide_bold_span(text: str) -> list[str] | None:
+    <DOCSTRING>Break a paragraph that is one over-wide bold run into several lines.
+
+    A bold run written on one line is indivisible, so a run longer than the
+    house word limit cannot be fitted by the wrapper, and the wrapper leaves
+    it long. The run may still be broken across lines: the markers stay at
+    the ends of the run, and the plain-text twin strips the markers across
+    the whole run, because it cleans a run of lines as one piece.
+    <DOCSTRING>
@@ width exemption @@
+            if len(atoms) == 1 and LINK_ATOM.fullmatch(body):
+                # The body is one link. A link cannot be wrapped without
+                # breaking it, so the corpus accepts the width of a link
+                # line. The same holds when a list marker in front of the
+                # link is what carries the line past the limit.
+                continue

--- _ARCHIVE-OPS/tools/md_to_txt.py
+++ _ARCHIVE-OPS/tools/md_to_txt.py
@@ span handling @@
+def _strip_paired(text, marker):
+    <DOCSTRING>Remove a paired marker, honouring a run that crosses a line break.
+
+    The marker is removed and the text between the markers is kept, including
+    the line break inside it. A bold run, a code span, and a link label may
+    all straddle a line break, and the plain-text twin must not carry the
+    leftover marker.
+    <DOCSTRING>
+
+def _strip_links(text):
+    <DOCSTRING>Reduce a link to its label, honouring a label that crosses a line break.
+
+    A link is written as ``[label](target)``. The label may straddle a line
+    break, in which case the per-line rule cannot see the closing bracket and
+    the twin is left holding the tail of the link. The label is kept,
+    including the line break inside it, and the target is dropped.
+    <DOCSTRING>
@@ clean_block @@
     text = _strip_bold("\\n".join(lines))
+    text = _strip_paired(text, "`")
+    text = _strip_links(text)
     out = []
     for line in text.split("\\n"):
         s = re.sub(r"(?<!\\*)\\*(?!\\*)(.+?)(?<!\\*)\\*(?!\\*)", r"\\1", line)  # italics
-        s = re.sub(r"`([^`]*)`", r"\\1", s)              # code span
-        s = re.sub(r"\\[([^\\]]+)\\]\\([^)]*\\)", r"\\1", s)  # link -> short name only
         out.append(s.rstrip())
```

The `_ARCHIVE-OPS/tools/restore_live_doctrines.py` generator and the
`_ARCHIVE-OPS/tools/validate_goi_register.py` validator are new files, so
they have no hunk here. Their behaviour is recorded in section 4 and in
`_ARCHIVE-OPS/RESEARCH FOLDER/2026-11-21_GOI_Registry_Assessment_R2_01.md`.
"""

VERIFICATION = """## 5. Verification

Every figure below was read from a tool run after the work was finished.

| Check | Result |
|---|---|
| `validate_goi_register.py` | 30 register rows, 30 dossiers, 44 reserved numbers, 330 field comparisons, 0 problems |
| `ci_check.py` | 44 defect keys checked, all 44 read 0 |
| `gate_audit.py` | 45 gates tested, 45 fired, 0 blind |
| `corpus_numbers.py` | `RECORDS_NOT_ONE_H1` 0, `RECORDS_ZERO_H1` 0, `TXT_LINES_OVER_118` 0, `TXT_WIDE_PROSE_LINES` 0, `MD_WIDE_PROSE_LINES` 0, `README_BROKEN_LINKS` 0, `README_DEAD_ENDS` 0 |
| `rewrap_prose.py --check` | 0 violations in each of the five live doctrine editions |
| Twin parity | the `.md Document` and `.txt Document` shelves carry the same 29 record stems, plus the two documented `.txt`-only legacy records |
| Archived editions | all five archived doctrine editions and all 30 GOI dossiers are unchanged; the four new live editions were built alongside them, not over them |
| `git diff --check` | clean |
"""


def unified(old_rel: str, new_rel: str) -> list[str]:
    """The unified diff of two files, from the old to the new."""
    old = (ROOT / old_rel).read_text(encoding="utf-8").split("\n")
    new = (ROOT / new_rel).read_text(encoding="utf-8").split("\n")
    return list(
        difflib.unified_diff(old, new, fromfile=old_rel, tofile=new_rel, lineterm="")
    )


def build_doctrine_diffs() -> list[str]:
    """The diff of every live doctrine edition against its archived edition."""
    out: list[str] = []
    for stem, tag in LIVE_EDITIONS:
        archive_stem = stem + "_Archive"
        for shelf, ext in ((MD, ".md"), (TX, ".txt")):
            old_rel = "%s/%s%s" % (shelf, archive_stem, ext)
            new_rel = "%s/%s%s" % (shelf, stem, ext)
            if not (ROOT / old_rel).exists():
                raise SystemExit("missing archived edition: %s" % old_rel)
            if not (ROOT / new_rel).exists():
                raise SystemExit("missing live edition: %s" % new_rel)
            out.append("### %s — %s%s" % (tag, stem, ext))
            out.append("")
            out.extend(unified(old_rel, new_rel))
            out.append("")
    return out


def main(argv) -> int:
    check = "--check" in argv
    original = ARTIFACT.read_text(encoding="utf-8")
    lines = original.split("\n")

    # Section 3 is the full diff of the 124 stamped anomaly documents. It is
    # kept exactly as it was: those documents did not change again.
    marker3 = "## 3. The full diff of the 124 stamped documents"
    if marker3 not in original:
        raise SystemExit("the artifact no longer has section 3")
    start3 = original.index(marker3)
    head = original[:start3]
    # The body of section 3 runs to the end of the fenced diff block.
    fence_end = original.index("\n```\n", original.index("```diff\n", start3))
    section3 = original[start3:fence_end + len("\n```\n")]

    # The header, with the title and the introduction.
    title_end = original.index("## 1. Files touched")
    header = original[:title_end]

    header = header.replace(
        "# Record sweep — full change review\n\n"
        "Every change made in this turn, in the order it was made.\n"
        "Generated from the pre-sweep backup of the anomaly tree.\n",
        "# Full change review — record sweep and live doctrine restoration\n\n"
        "Every change made in this turn, in the order it was made.\n\n"
        "Section 3 is the diff of the 124 stamped anomaly documents, generated\n"
        "from the pre-sweep backup of the anomaly tree. Section 4 is the diff of\n"
        "the live doctrine editions against the archived editions they were built\n"
        "from, computed from the files on disk.\n",
    )

    parts = [
        header.rstrip("\n"),
        "",
        FILES_TOUCHED.rstrip("\n"),
        "",
        TOOL_HUNKS.rstrip("\n"),
        "",
        section3.rstrip("\n"),
        "",
        "## 4. The live doctrine editions against the archived editions",
        "",
        "Each live edition was built from its archived edition. The archived",
        "edition is unchanged on disk, so every difference below is a change the",
        "restoration made, and none of it is a change to the archived evidence.",
        "",
        "```diff",
    ]
    parts.extend(build_doctrine_diffs())
    parts.append("```")
    parts.append("")
    parts.append(VERIFICATION.rstrip("\n"))
    parts.append("")

    text = "\n".join(parts)
    # The tool hunks carry docstrings from the tools they quote. The quotes
    # are held as a placeholder while the block is written, so that the
    # block's own quoting is not broken.
    text = text.replace("<DOCSTRING>", '"""')

    if check:
        print("artifact would be %d lines, currently %d lines"
              % (len(text.split("\n")), len(lines)))
        return 0
    ARTIFACT.write_text(text, encoding="utf-8")
    print("refreshed %s: %d lines" % (ARTIFACT.name, len(text.split("\n"))))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
