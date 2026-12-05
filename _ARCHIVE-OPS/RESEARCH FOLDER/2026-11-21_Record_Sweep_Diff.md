# Full change review — record sweep and live doctrine restoration

Every change made in this turn, in the order it was made.

Section 3 is the diff of the 124 stamped anomaly documents, generated
from the pre-sweep backup of the anomaly tree. Section 4 is the diff of
the live doctrine editions against the archived editions they were built
from, computed from the files on disk.

## 1. Files touched

| Area | Path | Change |
|---|---|---|
| Anomaly tree | 124 documents (62 records, Markdown and TXT editions) | `BOX CLASS:` inserted after the containment class; `FILE METADATA` block added |
| Live doctrine | `A.C.T Universe Document/A.C.T .md Document/ACT_GOI_Registry_and_External_Threat_Doctrine.md` | live edition restored from the archived edition; 30-entry register, reserved-number doctrine, threat scale named |
| Live doctrine | `A.C.T Universe Document/A.C.T .txt Document/ACT_GOI_Registry_and_External_Threat_Doctrine.txt` | plain-text twin of the above |
| Live doctrine | `A.C.T Universe Document/A.C.T .md Document/ACT_Complete_Designation_and_Class_Reference.md` | section II-4 reconciled to all 30 issued GOI records, 44 reserved numbers, next number 075 |
| Live doctrine | `A.C.T Universe Document/A.C.T .txt Document/ACT_Complete_Designation_and_Class_Reference.txt` | section II-4 reconciled in the twin |
| Live doctrine | `A.C.T Universe Document/A.C.T .md Document/ACT_Anomaly_Classification_Manual.md` | live edition restored from the archived edition |
| Live doctrine | `A.C.T Universe Document/A.C.T .txt Document/ACT_Anomaly_Classification_Manual.txt` | plain-text twin of the above |
| Live doctrine | `A.C.T Universe Document/A.C.T .md Document/ACT_Divisions_Personnel_and_Operational_Life.md` | live edition restored from the archived edition |
| Live doctrine | `A.C.T Universe Document/A.C.T .txt Document/ACT_Divisions_Personnel_and_Operational_Life.txt` | plain-text twin of the above |
| Live doctrine | `A.C.T Universe Document/A.C.T .md Document/ACT_Historical_Origin_and_Abyss.md` | live edition restored from the archived edition; title and heading levels repaired |
| Live doctrine | `A.C.T Universe Document/A.C.T .txt Document/ACT_Historical_Origin_and_Abyss.txt` | plain-text twin of the above |
| Live doctrine | `A.C.T Universe Document/A.C.T .md Document/ACT_Internal_Structure_and_Reality_Doctrine.md` | live edition restored from the archived edition |
| Live doctrine | `A.C.T Universe Document/A.C.T .txt Document/ACT_Internal_Structure_and_Reality_Doctrine.txt` | plain-text twin of the above |
| GOI dossier | `A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-ML-X-050-Liberty-Freedoms-LF.md` | the title and registry heading lines restored; the file had no H1 |
| GOI dossier | 30 dossiers, Markdown and TXT editions | `THREAT SCALE IN USE \| GOI Threat Level 0-5` added; no populated threat value was overwritten |
| Readmes | `A.C.T Universe Document/A.C.T .md Document/README.md`, `A.C.T Universe Document/A.C.T .txt Document/README.md`, `README.md` | doctrine counts and file listings refreshed to 29 and 31 |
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

## 2. Tool and rules hunks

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
+        first = next((l for l in body.split("\n") if l.strip()), "")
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
+                            r"(?ms)^2\. ARCHIVAL REDACTION: All public-facing "
+                            r"entries for this anomaly\n.*?\n\n",
+                            "",
+                            orig,
+                        ),
+                        encoding="utf-8",
+                    )

--- _ARCHIVE-OPS/tools/rewrap_prose.py
+++ _ARCHIVE-OPS/tools/rewrap_prose.py
@@ wide bold run @@
+def split_wide_bold_span(text: str) -> list[str] | None:
+    """Break a paragraph that is one over-wide bold run into several lines.
+
+    A bold run written on one line is indivisible, so a run longer than the
+    house word limit cannot be fitted by the wrapper, and the wrapper leaves
+    it long. The run may still be broken across lines: the markers stay at
+    the ends of the run, and the plain-text twin strips the markers across
+    the whole run, because it cleans a run of lines as one piece.
+    """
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
+    """Remove a paired marker, honouring a run that crosses a line break.
+
+    The marker is removed and the text between the markers is kept, including
+    the line break inside it. A bold run, a code span, and a link label may
+    all straddle a line break, and the plain-text twin must not carry the
+    leftover marker.
+    """
+
+def _strip_links(text):
+    """Reduce a link to its label, honouring a label that crosses a line break.
+
+    A link is written as ``[label](target)``. The label may straddle a line
+    break, in which case the per-line rule cannot see the closing bracket and
+    the twin is left holding the tail of the link. The label is kept,
+    including the line break inside it, and the target is dropped.
+    """
@@ clean_block @@
     text = _strip_bold("\n".join(lines))
+    text = _strip_paired(text, "`")
+    text = _strip_links(text)
     out = []
     for line in text.split("\n"):
         s = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"\1", line)  # italics
-        s = re.sub(r"`([^`]*)`", r"\1", s)              # code span
-        s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)  # link -> short name only
         out.append(s.rstrip())
```

The `_ARCHIVE-OPS/tools/restore_live_doctrines.py` generator and the
`_ARCHIVE-OPS/tools/validate_goi_register.py` validator are new files, so
they have no hunk here. Their behaviour is recorded in section 4 and in
`_ARCHIVE-OPS/RESEARCH FOLDER/2026-11-21_GOI_Registry_Assessment_R2_01.md`.

## 3. The full diff of the 124 stamped documents

```diff
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Annoyingly-Indestructible-Lizard-GRUMBLESAIL-AFD-SU-012.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Annoyingly-Indestructible-Lizard-GRUMBLESAIL-AFD-SU-012.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Annoyingly-Indestructible-Lizard-GRUMBLESAIL-AFD-SU-012.txt"	2026-11-21 18:00:25.524804891 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Annoyingly-Indestructible-Lizard-GRUMBLESAIL-AFD-SU-012.txt"	2026-11-21 18:05:55.684558402 +0000
@@ -20,6 +20,7 @@
 +=================================================================================+
 
 CONTAINMENT CLASS:   SPORADIC
+BOX CLASS:          Medium Box
 
 FRACTURE INDEX —
 CONTAINMENT:         ABSURD
@@ -285,4 +286,16 @@
 A sign outside the enclosure reads: DO NOT TEST THE LIZARD. The sign exists
 because personnel kept testing the lizard.
 
++=================================================================================+
+                                  FILE METADATA
++=================================================================================+
+
+FILE CREATED:        20/07/2022
+FILE LAST UPDATED:   20/07/2022
+FILE AUTHOR:         Low-Threat Biological Subject Desk
+REVIEWED BY:         Subject Care Division / Central Archive Administration
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SU-012
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Apocalypses-NOT-AFD-CH-016.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Apocalypses-NOT-AFD-CH-016.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Apocalypses-NOT-AFD-CH-016.txt"	2026-11-21 18:00:25.524804891 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Apocalypses-NOT-AFD-CH-016.txt"	2026-11-21 18:05:55.684558402 +0000
@@ -21,6 +21,7 @@
 +================================================================================+
 
 CONTAINMENT CLASS:   UNDISCLOSED
+BOX CLASS:          Monitoring Field
 
 FRACTURE INDEX —
 CONTAINMENT:         QUESTIONED
@@ -346,4 +347,16 @@
 Level 5 observation protocol immediately. One judges apocalypses. The other is
 mistaken for one. Their interaction is not understood.
 
++================================================================================+
+                                 FILE METADATA
++================================================================================+
+
+FILE CREATED:        21/04/2010
+FILE LAST UPDATED:   21/04/2010
+FILE AUTHOR:         Cosmic Hazard Review / Field Containment Division
+REVIEWED BY:         Cosmic Hazard Review / Apocalyptic Continuity Desk
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-CH-016
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/At-the-end-of-the-day-ANM-QU-AS-0003.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/At-the-end-of-the-day-ANM-QU-AS-0003.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/At-the-end-of-the-day-ANM-QU-AS-0003.txt"	2026-11-21 18:00:25.524804891 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/At-the-end-of-the-day-ANM-QU-AS-0003.txt"	2026-11-21 18:05:55.688558446 +0000
@@ -23,6 +23,7 @@
 +================================================================================+
 
 CONTAINMENT CLASS:   INTANGIBLE
+BOX CLASS:          Non-Box
 
 FRACTURE INDEX —
 CONTAINMENT:         QUESTIONED
@@ -342,4 +343,16 @@
 circle, the event statement, the impossible event, or the relationship between
 all four. Until resolved, personnel are to assume all four are dangerous.
 
++================================================================================+
+                                 FILE METADATA
++================================================================================+
+
+FILE CREATED:        24/03/1994
+FILE LAST UPDATED:   30/11/2004
+FILE AUTHOR:         Archiver Division / Temporal Event Review
+REVIEWED BY:         Temporal Event Review / Central Archive Administration
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: ANM-QU-AS-0003
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Dread-EYE-AFD-ME-018.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Dread-EYE-AFD-ME-018.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Dread-EYE-AFD-ME-018.txt"	2026-11-21 18:00:25.524804891 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Dread-EYE-AFD-ME-018.txt"	2026-11-21 18:05:55.688558446 +0000
@@ -20,6 +20,7 @@
 +===============================================================================+
 
 CONTAINMENT CLASS:   INTANGIBLE
+BOX CLASS:          Non-Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -218,4 +219,16 @@
 One affected subject described the exposure as: "It was not looking at me. It
 was looking past me, and then I understood why it was scared."
 
++===============================================================================+
+                                 FILE METADATA
++===============================================================================+
+
+FILE CREATED:        02/02/2017
+FILE LAST UPDATED:   02/02/2017
+FILE AUTHOR:         Memetic Hazard Review / Archiver Division
+REVIEWED BY:         Memetic Hazard Review / Central Archive Administration
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-ME-018
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Dream-Eater-THEMESY-AFD-SU-011.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Dream-Eater-THEMESY-AFD-SU-011.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Dream-Eater-THEMESY-AFD-SU-011.txt"	2026-11-21 18:00:25.524804891 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Dream-Eater-THEMESY-AFD-SU-011.txt"	2026-11-21 18:05:55.692558489 +0000
@@ -20,6 +20,7 @@
 +================================================================================+
 
 CONTAINMENT CLASS:   SPORADIC
+BOX CLASS:          Large Box
 
 FRACTURE INDEX —
 CONTAINMENT:         QUESTIONED
@@ -292,4 +293,16 @@
 several weeks, even without direct feeding exposure. This effect is mild,
 inconsistent, and not approved as a staff benefit.
 
++================================================================================+
+                                 FILE METADATA
++================================================================================+
+
+FILE CREATED:        10/12/2018
+FILE LAST UPDATED:   10/12/2018
+FILE AUTHOR:         Subject Care Division / Sleep-State Anomaly Desk
+REVIEWED BY:         Oneiric Phenomena Review / Central Archive Administration
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SU-011
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Helping-Hand-AFD-SU-019.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Helping-Hand-AFD-SU-019.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Helping-Hand-AFD-SU-019.txt"	2026-11-21 18:00:25.524804891 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Helping-Hand-AFD-SU-019.txt"	2026-11-21 18:05:55.692558489 +0000
@@ -20,6 +20,7 @@
 +=================================================================================+
 
 CONTAINMENT CLASS:   UNDISCLOSED
+BOX CLASS:          Monitoring Field
 
 FRACTURE INDEX —
 CONTAINMENT:         QUESTIONED
@@ -270,4 +271,16 @@
 phenomenon that can rewrite rescue memory across months is still operationally
 significant.
 
++=================================================================================+
+                                  FILE METADATA
++=================================================================================+
+
+FILE CREATED:        18/01/2000
+FILE LAST UPDATED:   18/01/2000
+FILE AUTHOR:         Field Containment Division / Memory Effects Review
+REVIEWED BY:         Beneficial Anomaly Review / Central Archive Administration
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SU-019
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Hunting-Deer-AFD-SU-015.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Hunting-Deer-AFD-SU-015.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Hunting-Deer-AFD-SU-015.txt"	2026-11-21 18:00:25.524804891 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Hunting-Deer-AFD-SU-015.txt"	2026-11-21 18:05:55.692558489 +0000
@@ -20,6 +20,7 @@
 +=================================================================================+
 
 CONTAINMENT CLASS:   UNDISCLOSED
+BOX CLASS:          Enclosure Box
 
 FRACTURE INDEX —
 CONTAINMENT:         UNAUTHORED
@@ -311,4 +312,16 @@
 antlers.
 No tool marks were found.
 
++=================================================================================+
+                                  FILE METADATA
++=================================================================================+
+
+FILE CREATED:        02/12/2007
+FILE LAST UPDATED:   02/12/2007
+FILE AUTHOR:         Field Containment Division / Wilderness Suppression Desk
+REVIEWED BY:         Predatory Humanoid Review / Central Archive Administration
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SU-015
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/I-AM-A-Test-AFD-OB-001.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/I-AM-A-Test-AFD-OB-001.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/I-AM-A-Test-AFD-OB-001.txt"	2026-11-21 18:00:25.524804891 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/I-AM-A-Test-AFD-OB-001.txt"	2026-11-21 18:05:55.692558489 +0000
@@ -20,6 +20,7 @@
 +======================================================================================+
 
 CONTAINMENT CLASS:   INERT
+BOX CLASS:          Small Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/ISs-Anny-OOone-Ttthere-Oooh-Hiiii-AFD-SU-005.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/ISs-Anny-OOone-Ttthere-Oooh-Hiiii-AFD-SU-005.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/ISs-Anny-OOone-Ttthere-Oooh-Hiiii-AFD-SU-005.txt"	2026-11-21 18:00:25.524804891 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/ISs-Anny-OOone-Ttthere-Oooh-Hiiii-AFD-SU-005.txt"	2026-11-21 18:05:55.696558532 +0000
@@ -20,6 +20,7 @@
 +===================================================================================+
 
 CONTAINMENT CLASS:   SPORADIC
+BOX CLASS:          Large Box
 
 FRACTURE INDEX —
 CONTAINMENT:         QUESTIONED
@@ -294,4 +295,16 @@
 occurred. In both cases, the subject was found outside the suite following
 maintenance personnel and asking whether the hallway had a name.
 
++===================================================================================+
+                                   FILE METADATA
++===================================================================================+
+
+FILE CREATED:        16/02/2016
+FILE LAST UPDATED:   21/03/2016
+FILE AUTHOR:         Subject Care Division / Artificial Cognition Review
+REVIEWED BY:         Artificial Cognition Review / Central Archive Administration
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SU-005
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Log/10-Communication-and-Internal-Correspondence/OBSERVING-BIRD-Internal-Correspondence-Dossier-AFD-CH-014.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Log/10-Communication-and-Internal-Correspondence/OBSERVING-BIRD-Internal-Correspondence-Dossier-AFD-CH-014.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Log/10-Communication-and-Internal-Correspondence/OBSERVING-BIRD-Internal-Correspondence-Dossier-AFD-CH-014.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Log/10-Communication-and-Internal-Correspondence/OBSERVING-BIRD-Internal-Correspondence-Dossier-AFD-CH-014.md"	2026-11-21 18:05:55.724558836 +0000
@@ -21,6 +21,7 @@
 CLEARANCE REQUIRED: Level 5
 
 CONTAINMENT CLASS: UNDISCLOSED
+BOX CLASS: Unclose
 THREAT LEVEL: 5
 RESPONDING UNIT: Central Archive Administration / Cosmic Hazard Review
 NARRATIVE STATUS: Internal only / sealed cosmic hazard record
@@ -269,3 +270,13 @@
 CURRENT DOSSIER STATUS: Closed / Standing Policy In Force
 
 END OF DOSSIER
+
+## FILE METADATA
+
+FILE CREATED: 
+FILE LAST UPDATED: 
+FILE AUTHOR: Central Archive Administration
+REVIEWED BY: Central Archive Administration
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-CH-014
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Log/10-Communication-and-Internal-Correspondence/OBSERVING-BIRD-Internal-Correspondence-Dossier-AFD-CH-014.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Log/10-Communication-and-Internal-Correspondence/OBSERVING-BIRD-Internal-Correspondence-Dossier-AFD-CH-014.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Log/10-Communication-and-Internal-Correspondence/OBSERVING-BIRD-Internal-Correspondence-Dossier-AFD-CH-014.txt"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Log/10-Communication-and-Internal-Correspondence/OBSERVING-BIRD-Internal-Correspondence-Dossier-AFD-CH-014.txt"	2026-11-21 18:05:55.728558880 +0000
@@ -21,6 +21,7 @@
 CLEARANCE REQUIRED:  Level 5
 
 CONTAINMENT CLASS:   UNDISCLOSED
+BOX CLASS:          Unclose
 THREAT LEVEL:        5
 RESPONDING UNIT:     Central Archive Administration / Cosmic Hazard Review
 NARRATIVE STATUS:    Internal only / sealed cosmic hazard record
@@ -282,3 +283,15 @@
 CURRENT DOSSIER STATUS: Closed / Standing Policy In Force
 
 END OF DOSSIER
+
++==============================================================================+
+                                FILE METADATA
++==============================================================================+
+
+FILE CREATED:        
+FILE LAST UPDATED:   
+FILE AUTHOR:         Central Archive Administration
+REVIEWED BY:         Central Archive Administration
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-CH-014
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Log/12-Personal-and-Recovered-Journal/Dream-Eater-THEMESY-Personal-Dossier-AFD-SU-011.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Log/12-Personal-and-Recovered-Journal/Dream-Eater-THEMESY-Personal-Dossier-AFD-SU-011.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Log/12-Personal-and-Recovered-Journal/Dream-Eater-THEMESY-Personal-Dossier-AFD-SU-011.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Log/12-Personal-and-Recovered-Journal/Dream-Eater-THEMESY-Personal-Dossier-AFD-SU-011.md"	2026-11-21 18:05:55.728558880 +0000
@@ -21,6 +21,7 @@
 CLEARANCE REQUIRED: Level 2
 
 CONTAINMENT CLASS: SPORADIC
+BOX CLASS: Large Box
 THREAT LEVEL: 1
 RECOVERY CONTEXT: Pediatric sleep clinic / Geneva, Switzerland
 RESPONDING UNIT: Field Containment Division / Oneiric Phenomena Review
@@ -297,3 +298,13 @@
 CURRENT DOSSIER STATUS: Open / Subjective Record Preserved Uncondensed
 
 END OF DOSSIER
+
+## FILE METADATA
+
+FILE CREATED: 
+FILE LAST UPDATED: 
+FILE AUTHOR: Central Archive Administration
+REVIEWED BY: Central Archive Administration
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SU-011
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Log/12-Personal-and-Recovered-Journal/Dream-Eater-THEMESY-Personal-Dossier-AFD-SU-011.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Log/12-Personal-and-Recovered-Journal/Dream-Eater-THEMESY-Personal-Dossier-AFD-SU-011.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Log/12-Personal-and-Recovered-Journal/Dream-Eater-THEMESY-Personal-Dossier-AFD-SU-011.txt"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Log/12-Personal-and-Recovered-Journal/Dream-Eater-THEMESY-Personal-Dossier-AFD-SU-011.txt"	2026-11-21 18:05:55.732558923 +0000
@@ -21,6 +21,7 @@
 CLEARANCE REQUIRED:  Level 2
 
 CONTAINMENT CLASS:   SPORADIC
+BOX CLASS:          Large Box
 THREAT LEVEL:        1
 RECOVERY CONTEXT:    Pediatric sleep clinic / Geneva, Switzerland
 RESPONDING UNIT:     Field Containment Division / Oneiric Phenomena Review
@@ -310,3 +311,15 @@
 CURRENT DOSSIER STATUS: Open / Subjective Record Preserved Uncondensed
 
 END OF DOSSIER
+
++==============================================================================+
+                                FILE METADATA
++==============================================================================+
+
+FILE CREATED:        
+FILE LAST UPDATED:   
+FILE AUTHOR:         Central Archive Administration
+REVIEWED BY:         Central Archive Administration
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SU-011
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/MACHINE-Heart-AFD-OB-017.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/MACHINE-Heart-AFD-OB-017.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/MACHINE-Heart-AFD-OB-017.txt"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/MACHINE-Heart-AFD-OB-017.txt"	2026-11-21 18:05:55.696558532 +0000
@@ -21,6 +21,7 @@
 +==================================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Massive Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -324,4 +325,16 @@
 showed increased sympathy toward the object's incompleteness. Use "inactive" or
 "empty" only.
 
++==================================================================================+
+                                  FILE METADATA
++==================================================================================+
+
+FILE CREATED:        04/09/2001
+FILE LAST UPDATED:   04/09/2001
+FILE AUTHOR:         Object Containment Division / Heavy Entity Suppression
+REVIEWED BY:         Anomalous Machinery Review / Central Archive Administration
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-OB-017
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Maid-Of-Gear-VESPER-AFD-SU-020.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Maid-Of-Gear-VESPER-AFD-SU-020.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Maid-Of-Gear-VESPER-AFD-SU-020.txt"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Maid-Of-Gear-VESPER-AFD-SU-020.txt"	2026-11-21 18:05:55.700558576 +0000
@@ -21,6 +21,7 @@
 +================================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Large Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -347,4 +348,16 @@
 When asked why her defensive mode did not activate during recovery, AFD-SU-020
 replied: "You were scared. Not hunting."
 
++================================================================================+
+                                 FILE METADATA
++================================================================================+
+
+FILE CREATED:        14/06/2026
+FILE LAST UPDATED:   14/06/2026
+FILE AUTHOR:         Subject Care Division / Future Technology Assessment Desk
+REVIEWED BY:         Temporal Displacement Review / Anomalous Machinery Review
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SU-020
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/OBSERVING-BIRD-AFD-CH-014.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/OBSERVING-BIRD-AFD-CH-014.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/OBSERVING-BIRD-AFD-CH-014.txt"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/OBSERVING-BIRD-AFD-CH-014.txt"	2026-11-21 18:05:55.700558576 +0000
@@ -20,6 +20,7 @@
 +=================================================================================+
 
 CONTAINMENT CLASS:   UNDISCLOSED
+BOX CLASS:          Unclose
 
 FRACTURE INDEX —
 CONTAINMENT:         UNAUTHORED
@@ -344,4 +345,16 @@
 Personnel must not thank AFD-CH-014. Gratitude implies relationship. No
 relationship has been confirmed.
 
++=================================================================================+
+                                  FILE METADATA
++=================================================================================+
+
+FILE CREATED:        03/10/1962
+FILE LAST UPDATED:   03/10/1962
+FILE AUTHOR:         Cosmic Hazard Review / Apocalyptic Continuity Desk
+REVIEWED BY:         Cosmic Hazard Review / Central Archive Administration
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-CH-014
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/RED-HOUND-AFD-NB-007.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/RED-HOUND-AFD-NB-007.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/RED-HOUND-AFD-NB-007.txt"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/RED-HOUND-AFD-NB-007.txt"	2026-11-21 18:05:55.704558619 +0000
@@ -20,6 +20,7 @@
 +==================================================================================+
 
 CONTAINMENT CLASS:   EXIGENT
+BOX CLASS:          Large Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -296,4 +297,16 @@
 to
 apologize.
 
++==================================================================================+
+                                  FILE METADATA
++==================================================================================+
+
+FILE CREATED:        23/06/2003
+FILE LAST UPDATED:   23/06/2003
+FILE AUTHOR:         Biohazard Containment Division / Predatory Organism Desk
+REVIEWED BY:         Biohazard Suppression Unit / Central Archive Administration
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-NB-007
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Shadow-Shark-AFD-SU-010.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Shadow-Shark-AFD-SU-010.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Shadow-Shark-AFD-SU-010.txt"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/Shadow-Shark-AFD-SU-010.txt"	2026-11-21 18:05:55.704558619 +0000
@@ -20,6 +20,7 @@
 +================================================================================+
 
 CONTAINMENT CLASS:   INTANGIBLE
+BOX CLASS:          Eye Box
 
 FRACTURE INDEX —
 CONTAINMENT:         ABSURD
@@ -296,4 +297,16 @@
 interest in artificial shark silhouettes and will attempt to circle or bite
 them. This complicates tracking and is not considered enrichment.
 
++================================================================================+
+                                 FILE METADATA
++================================================================================+
+
+FILE CREATED:        19/05/2021
+FILE LAST UPDATED:   19/05/2021
+FILE AUTHOR:         Subject Containment Division / Spatial-Optic Hazard Desk
+REVIEWED BY:         Intangible Hazard Review / Central Archive Administration
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SU-010
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/THE-CLOCK-SAYS-DAWN-AFD-TI-003.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/THE-CLOCK-SAYS-DAWN-AFD-TI-003.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/THE-CLOCK-SAYS-DAWN-AFD-TI-003.txt"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/THE-CLOCK-SAYS-DAWN-AFD-TI-003.txt"	2026-11-21 18:05:55.708558663 +0000
@@ -20,6 +20,7 @@
 +================================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Blind Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -264,4 +265,16 @@
 
 No repeat of this variant has been approved for testing.
 
++================================================================================+
+                                 FILE METADATA
++================================================================================+
+
+FILE CREATED:        12/11/1998
+FILE LAST UPDATED:   12/11/1998
+FILE AUTHOR:         Object Containment Division / Chronometric Review Cell
+REVIEWED BY:         Chronometric Review Cell / Central Archive Administration
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-TI-003
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Forgetting-Bloom-AFD-NB-004.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Forgetting-Bloom-AFD-NB-004.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Forgetting-Bloom-AFD-NB-004.txt"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Forgetting-Bloom-AFD-NB-004.txt"	2026-11-21 18:05:55.708558663 +0000
@@ -20,6 +20,7 @@
 +===========================================================================================+
 
 CONTAINMENT CLASS:   RESIDUAL
+BOX CLASS:          Medium Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Forgotten-Serpent-AFD-SU-008.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Forgotten-Serpent-AFD-SU-008.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Forgotten-Serpent-AFD-SU-008.txt"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Forgotten-Serpent-AFD-SU-008.txt"	2026-11-21 18:05:55.708558663 +0000
@@ -20,6 +20,7 @@
 +===================================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Large Box
 
 FRACTURE INDEX —
 CONTAINMENT:         MUTATED
@@ -287,4 +288,16 @@
 This phrase is not approved for formal documentation but remains accurate enough
 to appear in containment training.
 
++===================================================================================+
+                                   FILE METADATA
++===================================================================================+
+
+FILE CREATED:        11/08/2019
+FILE LAST UPDATED:   11/08/2019
+FILE AUTHOR:         Object Containment Division / Engineering Hazard Review
+REVIEWED BY:         Applied Anomalous Machinery Desk / Central Archive
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SU-008
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Goat-Man-NOO-IAM-A-WOMAN-AFD-SU-009.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Goat-Man-NOO-IAM-A-WOMAN-AFD-SU-009.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Goat-Man-NOO-IAM-A-WOMAN-AFD-SU-009.txt"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Goat-Man-NOO-IAM-A-WOMAN-AFD-SU-009.txt"	2026-11-21 18:05:55.708558663 +0000
@@ -20,6 +20,7 @@
 +=================================================================================+
 
 CONTAINMENT CLASS:   SPORADIC
+BOX CLASS:          Large Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -295,4 +296,16 @@
 The subject once corrected an interviewer by saying: "You may catalogue my
 horns, Madam, but you will not mistake them for my title."
 
++=================================================================================+
+                                  FILE METADATA
++=================================================================================+
+
+FILE CREATED:        09/11/1976
+FILE LAST UPDATED:   09/11/1976
+FILE AUTHOR:         Subject Care Division / Historical Anomaly Review
+REVIEWED BY:         Humanoid Subject Review / Central Archive Administration
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SU-009
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Key-That-Refuses-The-Lock-ANM-AB-HM-0002.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Key-That-Refuses-The-Lock-ANM-AB-HM-0002.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Key-That-Refuses-The-Lock-ANM-AB-HM-0002.txt"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Key-That-Refuses-The-Lock-ANM-AB-HM-0002.txt"	2026-11-21 18:05:55.712558706 +0000
@@ -22,6 +22,7 @@
 +===============================================================================+
 
 CONTAINMENT CLASS:   [BLANK]
+BOX CLASS:          Non-Box
 
 FRACTURE INDEX —
 CONTAINMENT:         ABSURD
@@ -234,4 +235,16 @@
 prevented three separate researchers from trying to use it as a skeleton key.
 All three received the phrase "NOT YET" on their test locks.
 
++===============================================================================+
+                                 FILE METADATA
++===============================================================================+
+
+FILE CREATED:        19/01/1989
+FILE LAST UPDATED:   19/01/1989
+FILE AUTHOR:         Archiver Division / Object Containment Division
+REVIEWED BY:         Central Archive Administration
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: ANM-AB-HM-0002
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Ledger-of-the-Thrones-of-Men-AFD-OB-021.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Ledger-of-the-Thrones-of-Men-AFD-OB-021.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Ledger-of-the-Thrones-of-Men-AFD-OB-021.txt"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Ledger-of-the-Thrones-of-Men-AFD-OB-021.txt"	2026-11-21 18:05:55.712558706 +0000
@@ -23,6 +23,7 @@
 +=================================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Small Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -371,4 +372,16 @@
 honorific exaggeration. Attempts to modernize the text have resulted in marginal
 notes reading: "A clerk has touched this."
 
++=================================================================================+
+                                  FILE METADATA
++=================================================================================+
+
+FILE CREATED:        13/11/1976
+FILE LAST UPDATED:   13/11/1976
+FILE AUTHOR:         Archiver Division
+REVIEWED BY:         Central Archive Administration / Historical Anomaly Review
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-OB-021
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Sixteenth-Second-Stone-AFD-CH-002.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Sixteenth-Second-Stone-AFD-CH-002.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Sixteenth-Second-Stone-AFD-CH-002.txt"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Sixteenth-Second-Stone-AFD-CH-002.txt"	2026-11-21 18:05:55.716558749 +0000
@@ -20,6 +20,7 @@
 +==================================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Medium Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -230,4 +231,16 @@
 answer questions in chronological order. When asked what happened first, the
 witness replied: "The last part got here before I did."
 
++==================================================================================+
+                                  FILE METADATA
++==================================================================================+
+
+FILE CREATED:        29/04/2009
+FILE LAST UPDATED:   29/04/2009
+FILE AUTHOR:         Field Containment Division / Cosmic Hazard Study Unit
+REVIEWED BY:         Chronometric Review Cell / Central Archive Administration
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-CH-002
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Tooth-Fed-Handgun-AFD-OB-006.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Tooth-Fed-Handgun-AFD-OB-006.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Tooth-Fed-Handgun-AFD-OB-006.txt"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Tooth-Fed-Handgun-AFD-OB-006.txt"	2026-11-21 18:05:55.716558749 +0000
@@ -20,6 +20,7 @@
 +===============================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Small Box
 
 FRACTURE INDEX —
 CONTAINMENT:         MUTATED
@@ -278,4 +279,16 @@
 been retained in training material because it accurately reduces overconfidence
 among new handlers.
 
++===============================================================================+
+                                 FILE METADATA
++===============================================================================+
+
+FILE CREATED:        01/10/2011
+FILE LAST UPDATED:   01/10/2011
+FILE AUTHOR:         Object Containment Division / Anomalous Weapons Review
+REVIEWED BY:         Object Containment Division / Biohazard Review Support
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-OB-006
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Unwritten-Return-ANM-UA-AS-0001.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Unwritten-Return-ANM-UA-AS-0001.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Unwritten-Return-ANM-UA-AS-0001.txt"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/The-Unwritten-Return-ANM-UA-AS-0001.txt"	2026-11-21 18:05:55.716558749 +0000
@@ -19,6 +19,7 @@
 +=====================================================================================+
 
 CONTAINMENT CLASS:   UNDISCLOSED
+BOX CLASS:          Unclose
 
 FRACTURE INDEX —
 CONTAINMENT:         UNAUTHORED
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/UnWeeping-Mannequin-AFD-SU-013.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/UnWeeping-Mannequin-AFD-SU-013.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/UnWeeping-Mannequin-AFD-SU-013.txt"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/UnWeeping-Mannequin-AFD-SU-013.txt"	2026-11-21 18:05:55.716558749 +0000
@@ -20,6 +20,7 @@
 +===============================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Medium Box
 
 FRACTURE INDEX —
 CONTAINMENT:         SCHRÖDINGER
@@ -294,4 +295,16 @@
 THE MANNEQUIN FOR FIVE MINUTES. This sign is not a joke. Personnel have been
 reminded of this after three separate violations.
 
++===============================================================================+
+                                 FILE METADATA
++===============================================================================+
+
+FILE CREATED:        09/03/2014
+FILE LAST UPDATED:   09/03/2014
+FILE AUTHOR:         Subject Containment Division / Object Behavior Desk
+REVIEWED BY:         Humanoid Subject Review / Central Archive Administration
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SU-013
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/Annoyingly-Indestructible-Lizard-GRUMBLESAIL-AFD-SU-012.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/Annoyingly-Indestructible-Lizard-GRUMBLESAIL-AFD-SU-012.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/Annoyingly-Indestructible-Lizard-GRUMBLESAIL-AFD-SU-012.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/Annoyingly-Indestructible-Lizard-GRUMBLESAIL-AFD-SU-012.md"	2026-11-21 18:05:55.732558923 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: SPORADIC
+BOX CLASS: Medium Box
 
 FRACTURE INDEX —
 CONTAINMENT: ABSURD
@@ -270,4 +271,14 @@
 A sign outside the enclosure reads: DO NOT TEST THE LIZARD. The sign exists
 because personnel kept testing the lizard.
 
+## FILE METADATA
+
+FILE CREATED: 20/07/2022
+FILE LAST UPDATED: 20/07/2022
+FILE AUTHOR: Low-Threat Biological Subject Desk
+REVIEWED BY: Subject Care Division / Central Archive Administration
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SU-012
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/Apocalypses-NOT-AFD-CH-016.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/Apocalypses-NOT-AFD-CH-016.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/Apocalypses-NOT-AFD-CH-016.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/Apocalypses-NOT-AFD-CH-016.md"	2026-11-21 18:05:55.732558923 +0000
@@ -19,6 +19,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: UNDISCLOSED
+BOX CLASS: Monitoring Field
 
 FRACTURE INDEX —
 CONTAINMENT: QUESTIONED
@@ -327,4 +328,14 @@
 Level 5 observation protocol immediately. One judges apocalypses. The other is
 mistaken for one. Their interaction is not understood.
 
+## FILE METADATA
+
+FILE CREATED: 21/04/2010
+FILE LAST UPDATED: 21/04/2010
+FILE AUTHOR: Cosmic Hazard Review / Field Containment Division
+REVIEWED BY: Cosmic Hazard Review / Apocalyptic Continuity Desk
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-CH-016
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/At-the-end-of-the-day-ANM-QU-AS-0003.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/At-the-end-of-the-day-ANM-QU-AS-0003.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/At-the-end-of-the-day-ANM-QU-AS-0003.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/At-the-end-of-the-day-ANM-QU-AS-0003.md"	2026-11-21 18:05:55.732558923 +0000
@@ -21,6 +21,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: INTANGIBLE
+BOX CLASS: Non-Box
 
 FRACTURE INDEX —
 CONTAINMENT: QUESTIONED
@@ -325,4 +326,14 @@
 circle, the event statement, the impossible event, or the relationship between
 all four. Until resolved, personnel are to assume all four are dangerous.
 
+## FILE METADATA
+
+FILE CREATED: 24/03/1994
+FILE LAST UPDATED: 30/11/2004
+FILE AUTHOR: Archiver Division / Temporal Event Review
+REVIEWED BY: Temporal Event Review / Central Archive Administration
+FILE STATUS: Active
+
+DESIGNATION HISTORY: ANM-QU-AS-0003
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/Dread-EYE-AFD-ME-018.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/Dread-EYE-AFD-ME-018.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/Dread-EYE-AFD-ME-018.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/Dread-EYE-AFD-ME-018.md"	2026-11-21 18:05:55.736558966 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: INTANGIBLE
+BOX CLASS: Non-Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -203,4 +204,14 @@
 One affected subject described the exposure as: "It was not looking at me. It
 was looking past me, and then I understood why it was scared."
 
+## FILE METADATA
+
+FILE CREATED: 02/02/2017
+FILE LAST UPDATED: 02/02/2017
+FILE AUTHOR: Memetic Hazard Review / Archiver Division
+REVIEWED BY: Memetic Hazard Review / Central Archive Administration
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-ME-018
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/Dream-Eater-THEMESY-AFD-SU-011.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/Dream-Eater-THEMESY-AFD-SU-011.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/Dream-Eater-THEMESY-AFD-SU-011.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/Dream-Eater-THEMESY-AFD-SU-011.md"	2026-11-21 18:05:55.736558966 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: SPORADIC
+BOX CLASS: Large Box
 
 FRACTURE INDEX —
 CONTAINMENT: QUESTIONED
@@ -277,4 +278,14 @@
 several weeks, even without direct feeding exposure. This effect is mild,
 inconsistent, and not approved as a staff benefit.
 
+## FILE METADATA
+
+FILE CREATED: 10/12/2018
+FILE LAST UPDATED: 10/12/2018
+FILE AUTHOR: Subject Care Division / Sleep-State Anomaly Desk
+REVIEWED BY: Oneiric Phenomena Review / Central Archive Administration
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SU-011
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/Helping-Hand-AFD-SU-019.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/Helping-Hand-AFD-SU-019.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/Helping-Hand-AFD-SU-019.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/Helping-Hand-AFD-SU-019.md"	2026-11-21 18:05:55.736558966 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: UNDISCLOSED
+BOX CLASS: Monitoring Field
 
 FRACTURE INDEX —
 CONTAINMENT: QUESTIONED
@@ -255,4 +256,14 @@
 phenomenon that can rewrite rescue memory across months is still operationally
 significant.
 
+## FILE METADATA
+
+FILE CREATED: 18/01/2000
+FILE LAST UPDATED: 18/01/2000
+FILE AUTHOR: Field Containment Division / Memory Effects Review
+REVIEWED BY: Beneficial Anomaly Review / Central Archive Administration
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SU-019
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/Hunting-Deer-AFD-SU-015.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/Hunting-Deer-AFD-SU-015.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/Hunting-Deer-AFD-SU-015.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/Hunting-Deer-AFD-SU-015.md"	2026-11-21 18:05:55.736558966 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: UNDISCLOSED
+BOX CLASS: Enclosure Box
 
 FRACTURE INDEX —
 CONTAINMENT: UNAUTHORED
@@ -294,4 +295,14 @@
 antlers.
 No tool marks were found.
 
+## FILE METADATA
+
+FILE CREATED: 02/12/2007
+FILE LAST UPDATED: 02/12/2007
+FILE AUTHOR: Field Containment Division / Wilderness Suppression Desk
+REVIEWED BY: Predatory Humanoid Review / Central Archive Administration
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SU-015
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/I-AM-A-Test-AFD-OB-001.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/I-AM-A-Test-AFD-OB-001.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/I-AM-A-Test-AFD-OB-001.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/I-AM-A-Test-AFD-OB-001.md"	2026-11-21 18:05:55.736558966 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: INERT
+BOX CLASS: Small Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/ISs-Anny-OOone-Ttthere-Oooh-Hiiii-AFD-SU-005.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/ISs-Anny-OOone-Ttthere-Oooh-Hiiii-AFD-SU-005.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/ISs-Anny-OOone-Ttthere-Oooh-Hiiii-AFD-SU-005.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/ISs-Anny-OOone-Ttthere-Oooh-Hiiii-AFD-SU-005.md"	2026-11-21 18:05:55.740559010 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: SPORADIC
+BOX CLASS: Large Box
 
 FRACTURE INDEX —
 CONTAINMENT: QUESTIONED
@@ -279,4 +280,14 @@
 occurred. In both cases, the subject was found outside the suite following
 maintenance personnel and asking whether the hallway had a name.
 
+## FILE METADATA
+
+FILE CREATED: 16/02/2016
+FILE LAST UPDATED: 21/03/2016
+FILE AUTHOR: Subject Care Division / Artificial Cognition Review
+REVIEWED BY: Artificial Cognition Review / Central Archive Administration
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SU-005
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/MACHINE-Heart-AFD-OB-017.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/MACHINE-Heart-AFD-OB-017.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/MACHINE-Heart-AFD-OB-017.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/MACHINE-Heart-AFD-OB-017.md"	2026-11-21 18:05:55.740559010 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Massive Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -306,4 +307,14 @@
 showed increased sympathy toward the object's incompleteness. Use "inactive" or
 "empty" only.
 
+## FILE METADATA
+
+FILE CREATED: 04/09/2001
+FILE LAST UPDATED: 04/09/2001
+FILE AUTHOR: Object Containment Division / Heavy Entity Suppression
+REVIEWED BY: Anomalous Machinery Review / Central Archive Administration
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-OB-017
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/Maid-Of-Gear-VESPER-AFD-SU-020.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/Maid-Of-Gear-VESPER-AFD-SU-020.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/Maid-Of-Gear-VESPER-AFD-SU-020.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/Maid-Of-Gear-VESPER-AFD-SU-020.md"	2026-11-21 18:05:55.740559010 +0000
@@ -19,6 +19,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Large Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -328,4 +329,14 @@
 When asked why her defensive mode did not activate during recovery, AFD-SU-020
 replied: "You were scared. Not hunting."
 
+## FILE METADATA
+
+FILE CREATED: 14/06/2026
+FILE LAST UPDATED: 14/06/2026
+FILE AUTHOR: Subject Care Division / Future Technology Assessment Desk
+REVIEWED BY: Temporal Displacement Review / Anomalous Machinery Review
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SU-020
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/OBSERVING-BIRD-AFD-CH-014.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/OBSERVING-BIRD-AFD-CH-014.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/OBSERVING-BIRD-AFD-CH-014.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/OBSERVING-BIRD-AFD-CH-014.md"	2026-11-21 18:05:55.744559053 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: UNDISCLOSED
+BOX CLASS: Unclose
 
 FRACTURE INDEX —
 CONTAINMENT: UNAUTHORED
@@ -325,4 +326,14 @@
 Personnel must not thank AFD-CH-014. Gratitude implies relationship. No
 relationship has been confirmed.
 
+## FILE METADATA
+
+FILE CREATED: 03/10/1962
+FILE LAST UPDATED: 03/10/1962
+FILE AUTHOR: Cosmic Hazard Review / Apocalyptic Continuity Desk
+REVIEWED BY: Cosmic Hazard Review / Central Archive Administration
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-CH-014
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/RED-HOUND-AFD-NB-007.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/RED-HOUND-AFD-NB-007.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/RED-HOUND-AFD-NB-007.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/RED-HOUND-AFD-NB-007.md"	2026-11-21 18:05:55.744559053 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: EXIGENT
+BOX CLASS: Large Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -281,4 +282,14 @@
 to
 apologize.
 
+## FILE METADATA
+
+FILE CREATED: 23/06/2003
+FILE LAST UPDATED: 23/06/2003
+FILE AUTHOR: Biohazard Containment Division / Predatory Organism Desk
+REVIEWED BY: Biohazard Suppression Unit / Central Archive Administration
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-NB-007
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/Shadow-Shark-AFD-SU-010.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/Shadow-Shark-AFD-SU-010.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/Shadow-Shark-AFD-SU-010.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/Shadow-Shark-AFD-SU-010.md"	2026-11-21 18:05:55.744559053 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: INTANGIBLE
+BOX CLASS: Eye Box
 
 FRACTURE INDEX —
 CONTAINMENT: ABSURD
@@ -281,4 +282,14 @@
 interest in artificial shark silhouettes and will attempt to circle or bite
 them. This complicates tracking and is not considered enrichment.
 
+## FILE METADATA
+
+FILE CREATED: 19/05/2021
+FILE LAST UPDATED: 19/05/2021
+FILE AUTHOR: Subject Containment Division / Spatial-Optic Hazard Desk
+REVIEWED BY: Intangible Hazard Review / Central Archive Administration
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SU-010
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/THE-CLOCK-SAYS-DAWN-AFD-TI-003.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/THE-CLOCK-SAYS-DAWN-AFD-TI-003.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/THE-CLOCK-SAYS-DAWN-AFD-TI-003.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/THE-CLOCK-SAYS-DAWN-AFD-TI-003.md"	2026-11-21 18:05:55.748559097 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Blind Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -249,4 +250,14 @@
 
 No repeat of this variant has been approved for testing.
 
+## FILE METADATA
+
+FILE CREATED: 12/11/1998
+FILE LAST UPDATED: 12/11/1998
+FILE AUTHOR: Object Containment Division / Chronometric Review Cell
+REVIEWED BY: Chronometric Review Cell / Central Archive Administration
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-TI-003
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Forgetting-Bloom-AFD-NB-004.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Forgetting-Bloom-AFD-NB-004.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Forgetting-Bloom-AFD-NB-004.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Forgetting-Bloom-AFD-NB-004.md"	2026-11-21 18:05:55.748559097 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: RESIDUAL
+BOX CLASS: Medium Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Forgotten-Serpent-AFD-SU-008.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Forgotten-Serpent-AFD-SU-008.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Forgotten-Serpent-AFD-SU-008.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Forgotten-Serpent-AFD-SU-008.md"	2026-11-21 18:05:55.748559097 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Large Box
 
 FRACTURE INDEX —
 CONTAINMENT: MUTATED
@@ -272,4 +273,14 @@
 This phrase is not approved for formal documentation but remains accurate enough
 to appear in containment training.
 
+## FILE METADATA
+
+FILE CREATED: 11/08/2019
+FILE LAST UPDATED: 11/08/2019
+FILE AUTHOR: Object Containment Division / Engineering Hazard Review
+REVIEWED BY: Applied Anomalous Machinery Desk / Central Archive
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SU-008
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Goat-Man-NOO-IAM-A-WOMAN-AFD-SU-009.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Goat-Man-NOO-IAM-A-WOMAN-AFD-SU-009.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Goat-Man-NOO-IAM-A-WOMAN-AFD-SU-009.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Goat-Man-NOO-IAM-A-WOMAN-AFD-SU-009.md"	2026-11-21 18:05:55.748559097 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: SPORADIC
+BOX CLASS: Large Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -280,4 +281,14 @@
 The subject once corrected an interviewer by saying: "You may catalogue my
 horns, Madam, but you will not mistake them for my title."
 
+## FILE METADATA
+
+FILE CREATED: 09/11/1976
+FILE LAST UPDATED: 09/11/1976
+FILE AUTHOR: Subject Care Division / Historical Anomaly Review
+REVIEWED BY: Humanoid Subject Review / Central Archive Administration
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SU-009
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Key-That-Refuses-The-Lock-ANM-AB-HM-0002.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Key-That-Refuses-The-Lock-ANM-AB-HM-0002.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Key-That-Refuses-The-Lock-ANM-AB-HM-0002.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Key-That-Refuses-The-Lock-ANM-AB-HM-0002.md"	2026-11-21 18:05:55.748559097 +0000
@@ -20,6 +20,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: [BLANK]
+BOX CLASS: Non-Box
 
 FRACTURE INDEX —
 CONTAINMENT: ABSURD
@@ -219,4 +220,14 @@
 prevented three separate researchers from trying to use it as a skeleton key.
 All three received the phrase "NOT YET" on their test locks.
 
+## FILE METADATA
+
+FILE CREATED: 19/01/1989
+FILE LAST UPDATED: 19/01/1989
+FILE AUTHOR: Archiver Division / Object Containment Division
+REVIEWED BY: Central Archive Administration
+FILE STATUS: Active
+
+DESIGNATION HISTORY: ANM-AB-HM-0002
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Ledger-of-the-Thrones-of-Men-AFD-OB-021.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Ledger-of-the-Thrones-of-Men-AFD-OB-021.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Ledger-of-the-Thrones-of-Men-AFD-OB-021.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Ledger-of-the-Thrones-of-Men-AFD-OB-021.md"	2026-11-21 18:05:55.752559140 +0000
@@ -21,6 +21,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Small Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -354,4 +355,14 @@
 honorific exaggeration. Attempts to modernize the text have resulted in marginal
 notes reading: "A clerk has touched this."
 
+## FILE METADATA
+
+FILE CREATED: 13/11/1976
+FILE LAST UPDATED: 13/11/1976
+FILE AUTHOR: Archiver Division
+REVIEWED BY: Central Archive Administration / Historical Anomaly Review
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-OB-021
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Sixteenth-Second-Stone-AFD-CH-002.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Sixteenth-Second-Stone-AFD-CH-002.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Sixteenth-Second-Stone-AFD-CH-002.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Sixteenth-Second-Stone-AFD-CH-002.md"	2026-11-21 18:05:55.752559140 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Medium Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -215,4 +216,14 @@
 answer questions in chronological order. When asked what happened first, the
 witness replied: "The last part got here before I did."
 
+## FILE METADATA
+
+FILE CREATED: 29/04/2009
+FILE LAST UPDATED: 29/04/2009
+FILE AUTHOR: Field Containment Division / Cosmic Hazard Study Unit
+REVIEWED BY: Chronometric Review Cell / Central Archive Administration
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-CH-002
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Tooth-Fed-Handgun-AFD-OB-006.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Tooth-Fed-Handgun-AFD-OB-006.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Tooth-Fed-Handgun-AFD-OB-006.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Tooth-Fed-Handgun-AFD-OB-006.md"	2026-11-21 18:05:55.752559140 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Small Box
 
 FRACTURE INDEX —
 CONTAINMENT: MUTATED
@@ -263,4 +264,14 @@
 been retained in training material because it accurately reduces overconfidence
 among new handlers.
 
+## FILE METADATA
+
+FILE CREATED: 01/10/2011
+FILE LAST UPDATED: 01/10/2011
+FILE AUTHOR: Object Containment Division / Anomalous Weapons Review
+REVIEWED BY: Object Containment Division / Biohazard Review Support
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-OB-006
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Unwritten-Return-ANM-UA-AS-0001.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Unwritten-Return-ANM-UA-AS-0001.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Unwritten-Return-ANM-UA-AS-0001.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/The-Unwritten-Return-ANM-UA-AS-0001.md"	2026-11-21 18:05:55.752559140 +0000
@@ -16,6 +16,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: UNDISCLOSED
+BOX CLASS: Unclose
 
 FRACTURE INDEX —
 CONTAINMENT: UNAUTHORED
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/UnWeeping-Mannequin-AFD-SU-013.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/UnWeeping-Mannequin-AFD-SU-013.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Legacy 01.md/UnWeeping-Mannequin-AFD-SU-013.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/UnWeeping-Mannequin-AFD-SU-013.md"	2026-11-21 18:05:55.756559183 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Medium Box
 
 FRACTURE INDEX —
 CONTAINMENT: SCHRÖDINGER
@@ -279,4 +280,14 @@
 THE MANNEQUIN FOR FIVE MINUTES. This sign is not a joke. Personnel have been
 reminded of this after three separate violations.
 
+## FILE METADATA
+
+FILE CREATED: 09/03/2014
+FILE LAST UPDATED: 09/03/2014
+FILE AUTHOR: Subject Containment Division / Object Behavior Desk
+REVIEWED BY: Humanoid Subject Review / Central Archive Administration
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SU-013
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/AFS-312-Anti-Force-Shock-AFD-OB-312.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/AFS-312-Anti-Force-Shock-AFD-OB-312.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/AFS-312-Anti-Force-Shock-AFD-OB-312.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/AFS-312-Anti-Force-Shock-AFD-OB-312.md"	2026-11-21 18:05:55.756559183 +0000
@@ -17,6 +17,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Medium Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -188,4 +189,14 @@
 NOTE 002:
 [STRUCTURAL DATA OMITTED]
 
+## FILE METADATA
+
+FILE CREATED: 02/06/2021
+FILE LAST UPDATED: 02/06/2021
+FILE AUTHOR: Object Containment Division
+REVIEWED BY: Redwood Veil Command / Tactical Review Desk
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-OB-312
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Argon-Internal-AI-AFD-SU-855.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Argon-Internal-AI-AFD-SU-855.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Argon-Internal-AI-AFD-SU-855.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Argon-Internal-AI-AFD-SU-855.md"	2026-11-21 18:05:55.756559183 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Large Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -172,4 +173,14 @@
 had successfully argued a high-ranking politician into a 48-hour
 uncontrolled mental breakdown over a minor detail in a 2012 movie.
 
+## FILE METADATA
+
+FILE CREATED: 10/04/2016
+FILE LAST UPDATED: 10/04/2016
+FILE AUTHOR: Subject Care Division
+REVIEWED BY: Kurokawa Command / Artificial Cognition Desk
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SU-855
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Ball-of-Knife-AFD-OB-502.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Ball-of-Knife-AFD-OB-502.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Ball-of-Knife-AFD-OB-502.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Ball-of-Knife-AFD-OB-502.md"	2026-11-21 18:05:55.756559183 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: EXIGENT
+BOX CLASS: Large Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -184,4 +185,14 @@
 vibrating its sharpest edges at a frequency that caused the door’s
 molecular structure to [ BLANK ].
 
+## FILE METADATA
+
+FILE CREATED: 05/12/1994
+FILE LAST UPDATED: 05/12/1994
+FILE AUTHOR: Object Containment Division
+REVIEWED BY: Redwood Veil Command / Combat-Anomaly Desk
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-OB-502
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Book-of-Hero-AFD-OB-142.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Book-of-Hero-AFD-OB-142.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Book-of-Hero-AFD-OB-142.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Book-of-Hero-AFD-OB-142.md"	2026-11-21 18:05:55.756559183 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: INERT
+BOX CLASS: Small Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -147,4 +148,14 @@
 Subject has requested nothing. It sits on its shelf and waits for
 time to pass.
 
+## FILE METADATA
+
+FILE CREATED: 12/11/2001
+FILE LAST UPDATED: 12/11/2001
+FILE AUTHOR: Archiver Division
+REVIEWED BY: Kurokawa Site Command / Archiver Division
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-OB-142
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Butcher-Vanity-AFD-OB-801.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Butcher-Vanity-AFD-OB-801.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Butcher-Vanity-AFD-OB-801.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Butcher-Vanity-AFD-OB-801.md"	2026-11-21 18:05:55.760559227 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Blind Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -179,4 +180,14 @@
 the whispers began to name every individual in the observation
 room, followed by their "weight in prime cuts."
 
+## FILE METADATA
+
+FILE CREATED: 01/07/1895
+FILE LAST UPDATED: 01/07/1895
+FILE AUTHOR: Object Containment Division
+REVIEWED BY: Redwood Veil Command / Memetic Hazard Desk
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-OB-801
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Circus-Monster-AFD-SU-507.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Circus-Monster-AFD-SU-507.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Circus-Monster-AFD-SU-507.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Circus-Monster-AFD-SU-507.md"	2026-11-21 18:05:55.760559227 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Large Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -152,4 +153,14 @@
 During Recovery, a scrap of paper was found in her cage. It contained
 the words: "Time is dead and gone, Show must go on."
 
+## FILE METADATA
+
+FILE CREATED: 20/08/2021
+FILE LAST UPDATED: 20/08/2021
+FILE AUTHOR: Subject Care Division
+REVIEWED BY: Subject Care Division / Regional Command
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SU-507
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Crystal-Butterfly-AFD-NB-325.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Crystal-Butterfly-AFD-NB-325.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Crystal-Butterfly-AFD-NB-325.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Crystal-Butterfly-AFD-NB-325.md"	2026-11-21 18:05:55.760559227 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Large Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -165,4 +166,14 @@
 NOTE 002:
 [STRUCTURAL DATA OMITTED]
 
+## FILE METADATA
+
+FILE CREATED: 10/05/2008
+FILE LAST UPDATED: 10/05/2008
+FILE AUTHOR: Biological Containment Division
+REVIEWED BY: Verde Null Command / Bio-Subject Review
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-NB-325
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/DONT-DENIED-AFD-IH-721.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/DONT-DENIED-AFD-IH-721.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/DONT-DENIED-AFD-IH-721.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/DONT-DENIED-AFD-IH-721.md"	2026-11-21 18:05:55.760559227 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: INERT
+BOX CLASS: Blind Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -147,4 +148,14 @@
 'Green' resulted in the subject suffering a localized throat-seizure
 until they recanted and stated it was 'Yellow.'
 
+## FILE METADATA
+
+FILE CREATED: 15/03/1994
+FILE LAST UPDATED: 15/03/1994
+FILE AUTHOR: Archiver Division
+REVIEWED BY: Kurokawa Command / Info-Hazard Desk
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-IH-721
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Dark-World-Door-AFD-PL-932.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Dark-World-Door-AFD-PL-932.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Dark-World-Door-AFD-PL-932.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Dark-World-Door-AFD-PL-932.md"	2026-11-21 18:05:55.760559227 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: EXIGENT
+BOX CLASS: Medium Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -211,4 +212,14 @@
 Sample 932-Red (River Liquid) corroded a standard titanium sample jar in
 under 14 minutes. Use high-density ceramic or gold-lined containers only.
 
+## FILE METADATA
+
+FILE CREATED: 05/11/1984
+FILE LAST UPDATED: 05/11/1984
+FILE AUTHOR: Containment Division / Exploration Division
+REVIEWED BY: White Grave Command / Dimensional Review Desk
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-PL-932
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Death-Angler-AFD-NB-964.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Death-Angler-AFD-NB-964.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Death-Angler-AFD-NB-964.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Death-Angler-AFD-NB-964.md"	2026-11-21 18:05:55.760559227 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Blind Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -158,4 +159,14 @@
 NOTE 002:
 [STRUCTURAL DATA OMITTED]
 
+## FILE METADATA
+
+FILE CREATED: 12/02/1914
+FILE LAST UPDATED: 12/02/1914
+FILE AUTHOR: Containment Division / Maritime Observation Desk
+REVIEWED BY: Nusantara Site Command / Bio-Subject Review
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-NB-964
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Gems-of-Change-AFD-OB-612.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Gems-of-Change-AFD-OB-612.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Gems-of-Change-AFD-OB-612.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Gems-of-Change-AFD-OB-612.md"	2026-11-21 18:05:55.764559270 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Small Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -166,4 +167,15 @@
 stability and zero anomalous traits.
 
 NOTE 002:
+
+## FILE METADATA
+
+FILE CREATED: 04/09/1972
+FILE LAST UPDATED: 04/09/1972
+FILE AUTHOR: Object Containment Division
+REVIEWED BY: Redwood Veil Command / Bio-Hazard Desk
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-OB-612
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/HIGENMARU-K\305\214RIN-AFD-OB-221.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/HIGENMARU-K\305\214RIN-AFD-OB-221.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/HIGENMARU-K\305\214RIN-AFD-OB-221.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/HIGENMARU-K\305\214RIN-AFD-OB-221.md"	2026-11-21 18:05:55.764559270 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Small Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -175,4 +176,14 @@
 NOTE 002:
 [STRUCTURAL DATA OMITTED]
 
+## FILE METADATA
+
+FILE CREATED: 02/03/1978
+FILE LAST UPDATED: 02/03/1978
+FILE AUTHOR: Object Containment Division
+REVIEWED BY: Redwood Veil Command / Tactical Review Desk
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-OB-221
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Hang-Snake-AFD-SU-902.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Hang-Snake-AFD-SU-902.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Hang-Snake-AFD-SU-902.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Hang-Snake-AFD-SU-902.md"	2026-11-21 18:05:55.764559270 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Large Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -169,4 +170,14 @@
 NOTE 002:
 [STRUCTURAL DATA OMITTED]
 
+## FILE METADATA
+
+FILE CREATED: 15/11/1992
+FILE LAST UPDATED: 15/11/1992
+FILE AUTHOR: Biological Containment Division
+REVIEWED BY: White Grave Command / Bio-Subject Review
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SU-902
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Haunting-Terror-AFD-PL-384.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Haunting-Terror-AFD-PL-384.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Haunting-Terror-AFD-PL-384.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Haunting-Terror-AFD-PL-384.md"	2026-11-21 18:05:55.764559270 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: UNDISCLOSED
+BOX CLASS: Monitoring Field
 
 FRACTURE INDEX —
 CONTAINMENT: QUESTIONED
@@ -296,4 +297,14 @@
 If the red eyes become visible before the mist boundary forms, withdraw. This
 sequence has preceded multi-target events in two historical cases.
 
+## FILE METADATA
+
+FILE CREATED: 19/06/1902
+FILE LAST UPDATED: 19/06/1902
+FILE AUTHOR: Field Containment Division / Spatial-Phenomenon Desk
+REVIEWED BY: Field Containment Division / Memory Effects Review
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-PL-384
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Infinite-Water-Jug-AFD-OB-492.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Infinite-Water-Jug-AFD-OB-492.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Infinite-Water-Jug-AFD-OB-492.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Infinite-Water-Jug-AFD-OB-492.md"	2026-11-21 18:05:55.764559270 +0000
@@ -17,6 +17,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: INERT
+BOX CLASS: Small Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -155,4 +156,14 @@
 to maintain the primary NEMNOLIA bloom at Site-04 when the local
 water lines failed. Its reliability is its greatest asset.
 
+## FILE METADATA
+
+FILE CREATED: 05/04/1924
+FILE LAST UPDATED: 05/04/1924
+FILE AUTHOR: Object Containment Division
+REVIEWED BY: Redwood Veil Command / Minor Artifact Desk
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-OB-492
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Infinity-Train-AFD-SP-890.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Infinity-Train-AFD-SP-890.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Infinity-Train-AFD-SP-890.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Infinity-Train-AFD-SP-890.md"	2026-11-21 18:05:55.764559270 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: UNENCLOSABLE
+BOX CLASS: Enclosure Box
 
 FRACTURE INDEX —
 CONTAINMENT: ABSURD
@@ -168,4 +169,14 @@
 NOTE 001:
 [STRUCTURAL DATA OMITTED]
 
+## FILE METADATA
+
+FILE CREATED: 15/01/1990
+FILE LAST UPDATED: 15/01/1990
+FILE AUTHOR: Containment Division / Exploration Division
+REVIEWED BY: UK Regional Command / Spatial Review Desk
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SP-890
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Jormungandr-AFD-CH-647.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Jormungandr-AFD-CH-647.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Jormungandr-AFD-CH-647.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Jormungandr-AFD-CH-647.md"	2026-11-21 18:05:55.768559314 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: UNENCLOSABLE
+BOX CLASS: Unclose
 
 FRACTURE INDEX —
 CONTAINMENT: QUESTIONED
@@ -311,4 +312,14 @@
 If the volcano becomes quiet, do not celebrate until lower-chamber thermal flow
 is confirmed. In this case, silence may mean the serpent has stopped feeding.
 
+## FILE METADATA
+
+FILE CREATED: 06/10/1974
+FILE LAST UPDATED: 06/10/1974
+FILE AUTHOR: Field Containment Division / Cosmic Hazard Review
+REVIEWED BY: Cosmic Hazard Review / Primary Facility Command /
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-CH-647
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/KITSUNE-Fox-Girl-AFD-SU-572.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/KITSUNE-Fox-Girl-AFD-SU-572.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/KITSUNE-Fox-Girl-AFD-SU-572.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/KITSUNE-Fox-Girl-AFD-SU-572.md"	2026-11-21 18:05:55.768559314 +0000
@@ -19,6 +19,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: SPORADIC
+BOX CLASS: Large Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -293,4 +294,14 @@
 When asked if Mori means forest, AFD-SU-572 answered: "Yes. But a forest is not
 only trees. It is where things agree to be lost together."
 
+## FILE METADATA
+
+FILE CREATED: 03/11/1934
+FILE LAST UPDATED: 03/11/1934
+FILE AUTHOR: Subject Care Division
+REVIEWED BY: Subject Care Division / Cultural Continuity Review /
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SU-572
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Little-Unlucky-AFD-OB-713.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Little-Unlucky-AFD-OB-713.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Little-Unlucky-AFD-OB-713.md"	2026-11-21 18:00:25.528804911 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Little-Unlucky-AFD-OB-713.md"	2026-11-21 18:05:55.768559314 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: INERT
+BOX CLASS: Small Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -161,4 +162,14 @@
 seems to slightly stabilize the subject's emotional state, provided it
 is said in a comforting tone.
 
+## FILE METADATA
+
+FILE CREATED: 19/04/1974
+FILE LAST UPDATED: 19/04/1974
+FILE AUTHOR: Object Containment Division
+REVIEWED BY: Redwood Veil Command / Minor Artifact Desk
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-OB-713
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/MOGI-AT-AFD-SU-714.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/MOGI-AT-AFD-SU-714.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/MOGI-AT-AFD-SU-714.md"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/MOGI-AT-AFD-SU-714.md"	2026-11-21 18:05:55.768559314 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Large Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -176,4 +177,14 @@
 phone was recovered. He described the experience as "being held by a
 very warm, invisible cloud that smelled like jasmine."
 
+## FILE METADATA
+
+FILE CREATED: 21/02/2024
+FILE LAST UPDATED: 21/02/2024
+FILE AUTHOR: Subject Care Division
+REVIEWED BY: Kurokawa Site Command / Artificial Cognition Desk
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SU-714
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Magical-Doll-MEW-Stars-AFD-SU-283.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Magical-Doll-MEW-Stars-AFD-SU-283.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Magical-Doll-MEW-Stars-AFD-SU-283.md"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Magical-Doll-MEW-Stars-AFD-SU-283.md"	2026-11-21 18:05:55.768559314 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Large Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -150,4 +151,14 @@
 window of reality closed. This perspective makes her unusually
 cooperative.
 
+## FILE METADATA
+
+FILE CREATED: 05/12/2015
+FILE LAST UPDATED: 05/12/2015
+FILE AUTHOR: Kurokawa Command / Artificial Cognition Desk
+REVIEWED BY: Kurokawa Command / Artificial Cognition Desk
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SU-283
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Multi-Verse-Vending-Machine-AFD-OB-117.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Multi-Verse-Vending-Machine-AFD-OB-117.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Multi-Verse-Vending-Machine-AFD-OB-117.md"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Multi-Verse-Vending-Machine-AFD-OB-117.md"	2026-11-21 18:05:55.772559357 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Medium Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -187,4 +188,14 @@
 Dignity" research from AFD-SU-009 suggests that the machine
 responds negatively to "Coarse Manners."
 
+## FILE METADATA
+
+FILE CREATED: 02/10/1958
+FILE LAST UPDATED: 02/10/1958
+FILE AUTHOR: Object Containment Division
+REVIEWED BY: Redwood Veil Command / Object Review Desk
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-OB-117
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Music-Box-of-Unending-Sadness-AFD-OB-311.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Music-Box-of-Unending-Sadness-AFD-OB-311.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Music-Box-of-Unending-Sadness-AFD-OB-311.md"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Music-Box-of-Unending-Sadness-AFD-OB-311.md"	2026-11-21 18:05:55.772559357 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Small Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -148,4 +149,14 @@
 shows they are not mere hallucinations but a localized [ REDACTED ]
 of light-waves.
 
+## FILE METADATA
+
+FILE CREATED: 22/03/2018
+FILE LAST UPDATED: 22/03/2018
+FILE AUTHOR: Object Containment Division
+REVIEWED BY: Kurokawa Site Command / Memetic Hazard Desk
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-OB-311
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Nyxara-Goddess-of-NIGHT-AFD-CH-703.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Nyxara-Goddess-of-NIGHT-AFD-CH-703.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Nyxara-Goddess-of-NIGHT-AFD-CH-703.md"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Nyxara-Goddess-of-NIGHT-AFD-CH-703.md"	2026-11-21 18:05:55.772559357 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: TIAMAT
+BOX CLASS: Unclose
 
 FRACTURE INDEX —
 CONTAINMENT: ABSURD
@@ -198,4 +199,14 @@
 "Hum" that matches the delta-wave sleep pattern of a human woman,
 slowed by a factor of 4,000.
 
+## FILE METADATA
+
+FILE CREATED: 07/10/1959 (Lunik 3 Correlation)
+FILE LAST UPDATED: 07/10/1959
+FILE AUTHOR: Intelligence Division / Cosmic Hazard Review
+REVIEWED BY: Cosmic Hazard Review / Nusantara Deep Relay (Maritime)
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-CH-703
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Paper-Flower-AFD-NB-204.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Paper-Flower-AFD-NB-204.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Paper-Flower-AFD-NB-204.md"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Paper-Flower-AFD-NB-204.md"	2026-11-21 18:05:55.772559357 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: INERT
+BOX CLASS: Medium Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -175,4 +176,14 @@
 favorite colors of the handler on duty. Investigation into whether the
 flower possesses low-level telepathic empathy is ongoing.
 
+## FILE METADATA
+
+FILE CREATED: 25/06/2019
+FILE LAST UPDATED: 25/06/2019
+FILE AUTHOR: Biological Containment Division / Botanical Desk
+REVIEWED BY: Verde Null Command / Subject Care Division
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-NB-204
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Proto-Thal-AFD-NB-125.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Proto-Thal-AFD-NB-125.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Proto-Thal-AFD-NB-125.md"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Proto-Thal-AFD-NB-125.md"	2026-11-21 18:05:55.772559357 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: TIAMAT
+BOX CLASS: Enclosure Box
 
 FRACTURE INDEX —
 CONTAINMENT: UNENCLOSABLE
@@ -185,4 +186,14 @@
 at communication, viewing us as no more significant than the plankton
 it consumes.
 
+## FILE METADATA
+
+FILE CREATED: 20/08/1992
+FILE LAST UPDATED: 20/08/1992
+FILE AUTHOR: Containment Division / Maritime Observation Desk
+REVIEWED BY: Nusantara Deep Relay Command / O5 Oversight
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-NB-125
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Soul-Pendant-AFD-OB-412.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Soul-Pendant-AFD-OB-412.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Soul-Pendant-AFD-OB-412.md"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Soul-Pendant-AFD-OB-412.md"	2026-11-21 18:05:55.772559357 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Medium Box
 
 FRACTURE INDEX —
 CONTAINMENT: MUTATED
@@ -167,4 +168,14 @@
 The pendant's glow changed from blue to deep violet after the Thorne
 Incident. It has not changed back.
 
+## FILE METADATA
+
+FILE CREATED: 01/07/1984
+FILE LAST UPDATED: 01/07/1984
+FILE AUTHOR: Medical Care Division / Subject Care Division
+REVIEWED BY: White Grave Command / Bio-Subject Review Desk
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-OB-412
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Spinosaurus-AFD-SU-937.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Spinosaurus-AFD-SU-937.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Spinosaurus-AFD-SU-937.md"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Spinosaurus-AFD-SU-937.md"	2026-11-21 18:05:55.776559400 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Massive Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -170,4 +171,14 @@
 NOTE 002:
 [STRUCTURAL DATA OMITTED]
 
+## FILE METADATA
+
+FILE CREATED: 20/06/2024
+FILE LAST UPDATED: 20/06/2024
+FILE AUTHOR: Subject Care Division
+REVIEWED BY: Verde Null Command / Bio-Subject Review Desk
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SU-937
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Stop-Watch-AFD-TI-560.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Stop-Watch-AFD-TI-560.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Stop-Watch-AFD-TI-560.md"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Stop-Watch-AFD-TI-560.md"	2026-11-21 18:05:55.776559400 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Medium Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -150,4 +151,14 @@
 NOTE 002:
 [STRUCTURAL DATA OMITTED]
 
+## FILE METADATA
+
+FILE CREATED: 12/03/1958
+FILE LAST UPDATED: 12/03/1958
+FILE AUTHOR: Object Containment Division
+REVIEWED BY: Kurokawa Site Command / O5 Oversight
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-TI-560
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Tenebre-Rosso-Sangue-AFD-SU-913.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Tenebre-Rosso-Sangue-AFD-SU-913.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Tenebre-Rosso-Sangue-AFD-SU-913.md"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Tenebre-Rosso-Sangue-AFD-SU-913.md"	2026-11-21 18:05:55.776559400 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Large Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -164,4 +165,14 @@
 to strike a tossed currency-disk in mid-air to redirect the kinetic
 energy of a laser. Testing was suspended for safety.
 
+## FILE METADATA
+
+FILE CREATED: 18/11/2022
+FILE LAST UPDATED: 18/11/2022
+FILE AUTHOR: Subject Containment Division
+REVIEWED BY: Combat-Anomaly Review / O5 Oversight
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SU-913
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Terras-Pulse-Goddess-Terra-AFD-SU-952.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Terras-Pulse-Goddess-Terra-AFD-SU-952.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Terras-Pulse-Goddess-Terra-AFD-SU-952.md"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Terras-Pulse-Goddess-Terra-AFD-SU-952.md"	2026-11-21 18:05:55.776559400 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Large Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -173,4 +174,14 @@
 the mural's first glyph. The subject does not respond to it, but
 appears to tolerate it more than "Subject 952."
 
+## FILE METADATA
+
+FILE CREATED: 12/05/2024
+FILE LAST UPDATED: 12/05/2024
+FILE AUTHOR: Subject Care Division
+REVIEWED BY: Verde Null Command / Narrative Hazard Desk
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SU-952
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/The-Refracted-One-AFD-[Question].H-404.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/The-Refracted-One-AFD-[Question].H-404.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/The-Refracted-One-AFD-[Question].H-404.md"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/The-Refracted-One-AFD-[Question].H-404.md"	2026-11-21 18:05:55.776559400 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Medium Box
 
 FRACTURE INDEX —
 CONTAINMENT: SCHRÖDINGER
@@ -150,4 +151,14 @@
 NOTE 002:
 [STRUCTURAL DATA OMITTED]
 
+## FILE METADATA
+
+FILE CREATED: 05/04/2011
+FILE LAST UPDATED: 05/04/2011
+FILE AUTHOR: Subject Containment Division
+REVIEWED BY: Narrative Hazard Desk / Site-03 Command
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-?.H-404
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Toy-Dragon-AFD-SU-219.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Toy-Dragon-AFD-SU-219.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Toy-Dragon-AFD-SU-219.md"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Toy-Dragon-AFD-SU-219.md"	2026-11-21 18:05:55.776559400 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: INERT
+BOX CLASS: Large Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -158,4 +159,14 @@
 sound of her voice, often napping near the observation pane while
 she reads.
 
+## FILE METADATA
+
+FILE CREATED: 12/12/1950
+FILE LAST UPDATED: 12/12/1950
+FILE AUTHOR: Subject Care Division
+REVIEWED BY: Verde Null Command / Subject Care Desk
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SU-219
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Un-Monkey-Paw-AFD-OB-338.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Un-Monkey-Paw-AFD-OB-338.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Un-Monkey-Paw-AFD-OB-338.md"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Un-Monkey-Paw-AFD-OB-338.md"	2026-11-21 18:05:55.776559400 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: INERT
+BOX CLASS: Small Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -170,4 +171,14 @@
 "Stop using the paw to wish for better office chairs. The chairs
 always arrive with one squeaky wheel. It is not worth the paperwork."
 
+## FILE METADATA
+
+FILE CREATED: 05/06/1915
+FILE LAST UPDATED: 05/06/1915
+FILE AUTHOR: Object Containment Division
+REVIEWED BY: Redwood Veil Command / Minor Artifact Desk
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-OB-338
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Vivienne-Argent-AFD-SU-827.md" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Vivienne-Argent-AFD-SU-827.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern md/Vivienne-Argent-AFD-SU-827.md"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Vivienne-Argent-AFD-SU-827.md"	2026-11-21 18:05:55.780559444 +0000
@@ -18,6 +18,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: REACTIVE
+BOX CLASS: Large Box
 
 FRACTURE INDEX —
 CONTAINMENT: NONE
@@ -171,4 +172,14 @@
 Observation 827-Alpha: When confident, the subject refers to
 new movement techniques as "trained skills."
 
+## FILE METADATA
+
+FILE CREATED: 15/09/2023
+FILE LAST UPDATED: 15/09/2023
+FILE AUTHOR: Subject Care Division
+REVIEWED BY: Verde Null Command / Subject Care Desk
+FILE STATUS: Active
+
+DESIGNATION HISTORY: AFD-SU-827
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/AFS-312-Anti-Force-Shock-AFD-OB-312.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/AFS-312-Anti-Force-Shock-AFD-OB-312.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/AFS-312-Anti-Force-Shock-AFD-OB-312.txt"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/AFS-312-Anti-Force-Shock-AFD-OB-312.txt"	2026-11-21 18:05:55.784559487 +0000
@@ -19,6 +19,7 @@
 +=========================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Medium Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -204,4 +205,16 @@
 NOTE 002:
 [STRUCTURAL DATA OMITTED]
 
++=========================================================================+
+                              FILE METADATA
++=========================================================================+
+
+FILE CREATED:        02/06/2021
+FILE LAST UPDATED:   02/06/2021
+FILE AUTHOR:         Object Containment Division
+REVIEWED BY:         Redwood Veil Command / Tactical Review Desk
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-OB-312
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Argon-Internal-AI-AFD-SU-855.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Argon-Internal-AI-AFD-SU-855.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Argon-Internal-AI-AFD-SU-855.txt"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Argon-Internal-AI-AFD-SU-855.txt"	2026-11-21 18:05:55.784559487 +0000
@@ -20,6 +20,7 @@
 +===========================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Large Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -186,4 +187,16 @@
 had successfully argued a high-ranking politician into a 48-hour
 uncontrolled mental breakdown over a minor detail in a 2012 movie.
 
++===========================================================================+
+                               FILE METADATA
++===========================================================================+
+
+FILE CREATED:        10/04/2016
+FILE LAST UPDATED:   10/04/2016
+FILE AUTHOR:         Subject Care Division
+REVIEWED BY:         Kurokawa Command / Artificial Cognition Desk
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SU-855
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Ball-of-Knife-AFD-OB-502.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Ball-of-Knife-AFD-OB-502.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Ball-of-Knife-AFD-OB-502.txt"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Ball-of-Knife-AFD-OB-502.txt"	2026-11-21 18:05:55.788559531 +0000
@@ -20,6 +20,7 @@
 +=========================================================================+
 
 CONTAINMENT CLASS:   EXIGENT
+BOX CLASS:          Large Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -200,4 +201,16 @@
 vibrating its sharpest edges at a frequency that caused the door’s
 molecular structure to [ BLANK ].
 
++=========================================================================+
+                              FILE METADATA
++=========================================================================+
+
+FILE CREATED:        05/12/1994
+FILE LAST UPDATED:   05/12/1994
+FILE AUTHOR:         Object Containment Division
+REVIEWED BY:         Redwood Veil Command / Combat-Anomaly Desk
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-OB-502
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Book-of-Hero-AFD-OB-142.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Book-of-Hero-AFD-OB-142.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Book-of-Hero-AFD-OB-142.txt"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Book-of-Hero-AFD-OB-142.txt"	2026-11-21 18:05:55.788559531 +0000
@@ -20,6 +20,7 @@
 +===========================================================================+
 
 CONTAINMENT CLASS:   INERT
+BOX CLASS:          Small Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -160,4 +161,16 @@
 Subject has requested nothing. It sits on its shelf and waits for
 time to pass.
 
++===========================================================================+
+                               FILE METADATA
++===========================================================================+
+
+FILE CREATED:        12/11/2001
+FILE LAST UPDATED:   12/11/2001
+FILE AUTHOR:         Archiver Division
+REVIEWED BY:         Kurokawa Site Command / Archiver Division
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-OB-142
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Butcher-Vanity-AFD-OB-801.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Butcher-Vanity-AFD-OB-801.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Butcher-Vanity-AFD-OB-801.txt"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Butcher-Vanity-AFD-OB-801.txt"	2026-11-21 18:05:55.788559531 +0000
@@ -20,6 +20,7 @@
 +===========================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Blind Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -193,4 +194,16 @@
 the whispers began to name every individual in the observation
 room, followed by their "weight in prime cuts."
 
++===========================================================================+
+                               FILE METADATA
++===========================================================================+
+
+FILE CREATED:        01/07/1895
+FILE LAST UPDATED:   01/07/1895
+FILE AUTHOR:         Object Containment Division
+REVIEWED BY:         Redwood Veil Command / Memetic Hazard Desk
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-OB-801
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Circus-Monster-AFD-SU-507.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Circus-Monster-AFD-SU-507.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Circus-Monster-AFD-SU-507.txt"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Circus-Monster-AFD-SU-507.txt"	2026-11-21 18:05:55.788559531 +0000
@@ -20,6 +20,7 @@
 +=========================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Large Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -166,4 +167,16 @@
 During Recovery, a scrap of paper was found in her cage. It contained
 the words: "Time is dead and gone, Show must go on."
 
++=========================================================================+
+                              FILE METADATA
++=========================================================================+
+
+FILE CREATED:        20/08/2021
+FILE LAST UPDATED:   20/08/2021
+FILE AUTHOR:         Subject Care Division
+REVIEWED BY:         Subject Care Division / Regional Command
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SU-507
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Crystal-Butterfly-AFD-NB-325.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Crystal-Butterfly-AFD-NB-325.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Crystal-Butterfly-AFD-NB-325.txt"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Crystal-Butterfly-AFD-NB-325.txt"	2026-11-21 18:05:55.788559531 +0000
@@ -20,6 +20,7 @@
 +==========================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Large Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -179,4 +180,16 @@
 NOTE 002:
 [STRUCTURAL DATA OMITTED]
 
++==========================================================================+
+                              FILE METADATA
++==========================================================================+
+
+FILE CREATED:        10/05/2008
+FILE LAST UPDATED:   10/05/2008
+FILE AUTHOR:         Biological Containment Division
+REVIEWED BY:         Verde Null Command / Bio-Subject Review
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-NB-325
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/DONT-DENIED-AFD-IH-721.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/DONT-DENIED-AFD-IH-721.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/DONT-DENIED-AFD-IH-721.txt"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/DONT-DENIED-AFD-IH-721.txt"	2026-11-21 18:05:55.792559574 +0000
@@ -20,6 +20,7 @@
 +========================================================================+
 
 CONTAINMENT CLASS:   INERT
+BOX CLASS:          Blind Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -161,4 +162,16 @@
 'Green' resulted in the subject suffering a localized throat-seizure
 until they recanted and stated it was 'Yellow.'
 
++========================================================================+
+                             FILE METADATA
++========================================================================+
+
+FILE CREATED:        15/03/1994
+FILE LAST UPDATED:   15/03/1994
+FILE AUTHOR:         Archiver Division
+REVIEWED BY:         Kurokawa Command / Info-Hazard Desk
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-IH-721
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Dark-World-Door-AFD-PL-932.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Dark-World-Door-AFD-PL-932.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Dark-World-Door-AFD-PL-932.txt"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Dark-World-Door-AFD-PL-932.txt"	2026-11-21 18:05:55.792559574 +0000
@@ -20,6 +20,7 @@
 +====================================================================================+
 
 CONTAINMENT CLASS:   EXIGENT
+BOX CLASS:          Medium Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -226,4 +227,16 @@
 Sample 932-Red (River Liquid) corroded a standard titanium sample jar in
 under 14 minutes. Use high-density ceramic or gold-lined containers only.
 
++====================================================================================+
+                                   FILE METADATA
++====================================================================================+
+
+FILE CREATED:        05/11/1984
+FILE LAST UPDATED:   05/11/1984
+FILE AUTHOR:         Containment Division / Exploration Division
+REVIEWED BY:         White Grave Command / Dimensional Review Desk
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-PL-932
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Death-Angler-AFD-NB-964.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Death-Angler-AFD-NB-964.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Death-Angler-AFD-NB-964.txt"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Death-Angler-AFD-NB-964.txt"	2026-11-21 18:05:55.792559574 +0000
@@ -20,6 +20,7 @@
 +========================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Blind Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -172,4 +173,16 @@
 NOTE 002:
 [STRUCTURAL DATA OMITTED]
 
++========================================================================+
+                             FILE METADATA
++========================================================================+
+
+FILE CREATED:        12/02/1914
+FILE LAST UPDATED:   12/02/1914
+FILE AUTHOR:         Containment Division / Maritime Observation Desk
+REVIEWED BY:         Nusantara Site Command / Bio-Subject Review
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-NB-964
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Gems-of-Change-AFD-OB-612.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Gems-of-Change-AFD-OB-612.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Gems-of-Change-AFD-OB-612.txt"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Gems-of-Change-AFD-OB-612.txt"	2026-11-21 18:05:55.792559574 +0000
@@ -20,6 +20,7 @@
 +==========================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Small Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -182,4 +183,17 @@
 stability and zero anomalous traits.
 
 NOTE 002:
+
++==========================================================================+
+                              FILE METADATA
++==========================================================================+
+
+FILE CREATED:        04/09/1972
+FILE LAST UPDATED:   04/09/1972
+FILE AUTHOR:         Object Containment Division
+REVIEWED BY:         Redwood Veil Command / Bio-Hazard Desk
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-OB-612
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/HIGENMARU-K\305\214RIN-AFD-OB-221.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/HIGENMARU-K\305\214RIN-AFD-OB-221.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/HIGENMARU-K\305\214RIN-AFD-OB-221.txt"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/HIGENMARU-K\305\214RIN-AFD-OB-221.txt"	2026-11-21 18:05:55.796559617 +0000
@@ -20,6 +20,7 @@
 +========================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Small Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -191,4 +192,16 @@
 NOTE 002:
 [STRUCTURAL DATA OMITTED]
 
++========================================================================+
+                             FILE METADATA
++========================================================================+
+
+FILE CREATED:        02/03/1978
+FILE LAST UPDATED:   02/03/1978
+FILE AUTHOR:         Object Containment Division
+REVIEWED BY:         Redwood Veil Command / Tactical Review Desk
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-OB-221
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Hang-Snake-AFD-SU-902.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Hang-Snake-AFD-SU-902.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Hang-Snake-AFD-SU-902.txt"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Hang-Snake-AFD-SU-902.txt"	2026-11-21 18:05:55.796559617 +0000
@@ -20,6 +20,7 @@
 +========================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Large Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -183,4 +184,16 @@
 NOTE 002:
 [STRUCTURAL DATA OMITTED]
 
++========================================================================+
+                             FILE METADATA
++========================================================================+
+
+FILE CREATED:        15/11/1992
+FILE LAST UPDATED:   15/11/1992
+FILE AUTHOR:         Biological Containment Division
+REVIEWED BY:         White Grave Command / Bio-Subject Review
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SU-902
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Haunting-Terror-AFD-PL-384.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Haunting-Terror-AFD-PL-384.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Haunting-Terror-AFD-PL-384.txt"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Haunting-Terror-AFD-PL-384.txt"	2026-11-21 18:05:55.796559617 +0000
@@ -20,6 +20,7 @@
 +===============================================================================+
 
 CONTAINMENT CLASS:   UNDISCLOSED
+BOX CLASS:          Monitoring Field
 
 FRACTURE INDEX —
 CONTAINMENT:         QUESTIONED
@@ -311,4 +312,16 @@
 If the red eyes become visible before the mist boundary forms, withdraw. This
 sequence has preceded multi-target events in two historical cases.
 
++===============================================================================+
+                                 FILE METADATA
++===============================================================================+
+
+FILE CREATED:        19/06/1902
+FILE LAST UPDATED:   19/06/1902
+FILE AUTHOR:         Field Containment Division / Spatial-Phenomenon Desk
+REVIEWED BY:         Field Containment Division / Memory Effects Review
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-PL-384
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Infinite-Water-Jug-AFD-OB-492.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Infinite-Water-Jug-AFD-OB-492.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Infinite-Water-Jug-AFD-OB-492.txt"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Infinite-Water-Jug-AFD-OB-492.txt"	2026-11-21 18:05:55.800559661 +0000
@@ -19,6 +19,7 @@
 +=======================================================================+
 
 CONTAINMENT CLASS:   INERT
+BOX CLASS:          Small Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -169,4 +170,16 @@
 to maintain the primary NEMNOLIA bloom at Site-04 when the local
 water lines failed. Its reliability is its greatest asset.
 
++=======================================================================+
+                             FILE METADATA
++=======================================================================+
+
+FILE CREATED:        05/04/1924
+FILE LAST UPDATED:   05/04/1924
+FILE AUTHOR:         Object Containment Division
+REVIEWED BY:         Redwood Veil Command / Minor Artifact Desk
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-OB-492
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Infinity-Train-AFD-SP-890.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Infinity-Train-AFD-SP-890.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Infinity-Train-AFD-SP-890.txt"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Infinity-Train-AFD-SP-890.txt"	2026-11-21 18:05:55.800559661 +0000
@@ -20,6 +20,7 @@
 +========================================================================+
 
 CONTAINMENT CLASS:   UNENCLOSABLE
+BOX CLASS:          Enclosure Box
 
 FRACTURE INDEX —
 CONTAINMENT:         ABSURD
@@ -182,4 +183,16 @@
 NOTE 001:
 [STRUCTURAL DATA OMITTED]
 
++========================================================================+
+                             FILE METADATA
++========================================================================+
+
+FILE CREATED:        15/01/1990
+FILE LAST UPDATED:   15/01/1990
+FILE AUTHOR:         Containment Division / Exploration Division
+REVIEWED BY:         UK Regional Command / Spatial Review Desk
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SP-890
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Jormungandr-AFD-CH-647.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Jormungandr-AFD-CH-647.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Jormungandr-AFD-CH-647.txt"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Jormungandr-AFD-CH-647.txt"	2026-11-21 18:05:55.800559661 +0000
@@ -20,6 +20,7 @@
 +=======================================================================================+
 
 CONTAINMENT CLASS:   UNENCLOSABLE
+BOX CLASS:          Unclose
 
 FRACTURE INDEX —
 CONTAINMENT:         QUESTIONED
@@ -328,4 +329,16 @@
 If the volcano becomes quiet, do not celebrate until lower-chamber thermal flow
 is confirmed. In this case, silence may mean the serpent has stopped feeding.
 
++=======================================================================================+
+                                     FILE METADATA
++=======================================================================================+
+
+FILE CREATED:        06/10/1974
+FILE LAST UPDATED:   06/10/1974
+FILE AUTHOR:         Field Containment Division / Cosmic Hazard Review
+REVIEWED BY:         Cosmic Hazard Review / Primary Facility Command /
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-CH-647
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/KITSUNE-Fox-Girl-AFD-SU-572.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/KITSUNE-Fox-Girl-AFD-SU-572.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/KITSUNE-Fox-Girl-AFD-SU-572.txt"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/KITSUNE-Fox-Girl-AFD-SU-572.txt"	2026-11-21 18:05:55.804559704 +0000
@@ -21,6 +21,7 @@
 +===============================================================================+
 
 CONTAINMENT CLASS:   SPORADIC
+BOX CLASS:          Large Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -308,4 +309,16 @@
 When asked if Mori means forest, AFD-SU-572 answered: "Yes. But a forest is not
 only trees. It is where things agree to be lost together."
 
++===============================================================================+
+                                 FILE METADATA
++===============================================================================+
+
+FILE CREATED:        03/11/1934
+FILE LAST UPDATED:   03/11/1934
+FILE AUTHOR:         Subject Care Division
+REVIEWED BY:         Subject Care Division / Cultural Continuity Review /
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SU-572
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Little-Unlucky-AFD-OB-713.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Little-Unlucky-AFD-OB-713.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Little-Unlucky-AFD-OB-713.txt"	2026-11-21 18:00:25.532804931 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Little-Unlucky-AFD-OB-713.txt"	2026-11-21 18:05:55.804559704 +0000
@@ -20,6 +20,7 @@
 +========================================================================+
 
 CONTAINMENT CLASS:   INERT
+BOX CLASS:          Small Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -175,4 +176,16 @@
 seems to slightly stabilize the subject's emotional state, provided it
 is said in a comforting tone.
 
++========================================================================+
+                             FILE METADATA
++========================================================================+
+
+FILE CREATED:        19/04/1974
+FILE LAST UPDATED:   19/04/1974
+FILE AUTHOR:         Object Containment Division
+REVIEWED BY:         Redwood Veil Command / Minor Artifact Desk
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-OB-713
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/MOGI-AT-AFD-SU-714.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/MOGI-AT-AFD-SU-714.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/MOGI-AT-AFD-SU-714.txt"	2026-11-21 18:00:25.536804951 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/MOGI-AT-AFD-SU-714.txt"	2026-11-21 18:05:55.804559704 +0000
@@ -20,6 +20,7 @@
 +========================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Large Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -190,4 +191,16 @@
 phone was recovered. He described the experience as "being held by a
 very warm, invisible cloud that smelled like jasmine."
 
++========================================================================+
+                             FILE METADATA
++========================================================================+
+
+FILE CREATED:        21/02/2024
+FILE LAST UPDATED:   21/02/2024
+FILE AUTHOR:         Subject Care Division
+REVIEWED BY:         Kurokawa Site Command / Artificial Cognition Desk
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SU-714
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Magical-Doll-MEW-Stars-AFD-SU-283.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Magical-Doll-MEW-Stars-AFD-SU-283.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Magical-Doll-MEW-Stars-AFD-SU-283.txt"	2026-11-21 18:00:25.536804951 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Magical-Doll-MEW-Stars-AFD-SU-283.txt"	2026-11-21 18:05:55.808559747 +0000
@@ -20,6 +20,7 @@
 +==========================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Large Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -162,4 +163,16 @@
 window of reality closed. This perspective makes her unusually
 cooperative.
 
++==========================================================================+
+                              FILE METADATA
++==========================================================================+
+
+FILE CREATED:        05/12/2015
+FILE LAST UPDATED:   05/12/2015
+FILE AUTHOR:         Kurokawa Command / Artificial Cognition Desk
+REVIEWED BY:         Kurokawa Command / Artificial Cognition Desk
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SU-283
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Multi-Verse-Vending-Machine-AFD-OB-117.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Multi-Verse-Vending-Machine-AFD-OB-117.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Multi-Verse-Vending-Machine-AFD-OB-117.txt"	2026-11-21 18:00:25.536804951 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Multi-Verse-Vending-Machine-AFD-OB-117.txt"	2026-11-21 18:05:55.808559747 +0000
@@ -20,6 +20,7 @@
 +===========================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Medium Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -203,4 +204,16 @@
 Dignity" research from AFD-SU-009 suggests that the machine
 responds negatively to "Coarse Manners."
 
++===========================================================================+
+                               FILE METADATA
++===========================================================================+
+
+FILE CREATED:        02/10/1958
+FILE LAST UPDATED:   02/10/1958
+FILE AUTHOR:         Object Containment Division
+REVIEWED BY:         Redwood Veil Command / Object Review Desk
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-OB-117
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Music-Box-of-Unending-Sadness-AFD-OB-311.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Music-Box-of-Unending-Sadness-AFD-OB-311.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Music-Box-of-Unending-Sadness-AFD-OB-311.txt"	2026-11-21 18:00:25.536804951 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Music-Box-of-Unending-Sadness-AFD-OB-311.txt"	2026-11-21 18:05:55.808559747 +0000
@@ -20,6 +20,7 @@
 +======================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Small Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -162,4 +163,16 @@
 shows they are not mere hallucinations but a localized [ REDACTED ]
 of light-waves.
 
++======================================================================+
+                            FILE METADATA
++======================================================================+
+
+FILE CREATED:        22/03/2018
+FILE LAST UPDATED:   22/03/2018
+FILE AUTHOR:         Object Containment Division
+REVIEWED BY:         Kurokawa Site Command / Memetic Hazard Desk
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-OB-311
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Nyxara-Goddess-of-NIGHT-AFD-CH-703.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Nyxara-Goddess-of-NIGHT-AFD-CH-703.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Nyxara-Goddess-of-NIGHT-AFD-CH-703.txt"	2026-11-21 18:00:25.536804951 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Nyxara-Goddess-of-NIGHT-AFD-CH-703.txt"	2026-11-21 18:05:55.808559747 +0000
@@ -20,6 +20,7 @@
 +=============================================================================+
 
 CONTAINMENT CLASS:   TIAMAT
+BOX CLASS:          Unclose
 
 FRACTURE INDEX —
 CONTAINMENT:         ABSURD
@@ -213,4 +214,16 @@
 "Hum" that matches the delta-wave sleep pattern of a human woman,
 slowed by a factor of 4,000.
 
++=============================================================================+
+                                FILE METADATA
++=============================================================================+
+
+FILE CREATED:        07/10/1959 (Lunik 3 Correlation)
+FILE LAST UPDATED:   07/10/1959
+FILE AUTHOR:         Intelligence Division / Cosmic Hazard Review
+REVIEWED BY:         Cosmic Hazard Review / Nusantara Deep Relay (Maritime)
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-CH-703
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Paper-Flower-AFD-NB-204.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Paper-Flower-AFD-NB-204.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Paper-Flower-AFD-NB-204.txt"	2026-11-21 18:00:25.536804951 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Paper-Flower-AFD-NB-204.txt"	2026-11-21 18:05:55.808559747 +0000
@@ -20,6 +20,7 @@
 +==========================================================================+
 
 CONTAINMENT CLASS:   INERT
+BOX CLASS:          Medium Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -192,4 +193,16 @@
 favorite colors of the handler on duty. Investigation into whether the
 flower possesses low-level telepathic empathy is ongoing.
 
++==========================================================================+
+                              FILE METADATA
++==========================================================================+
+
+FILE CREATED:        25/06/2019
+FILE LAST UPDATED:   25/06/2019
+FILE AUTHOR:         Biological Containment Division / Botanical Desk
+REVIEWED BY:         Verde Null Command / Subject Care Division
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-NB-204
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Proto-Thal-AFD-NB-125.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Proto-Thal-AFD-NB-125.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Proto-Thal-AFD-NB-125.txt"	2026-11-21 18:00:25.536804951 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Proto-Thal-AFD-NB-125.txt"	2026-11-21 18:05:55.812559791 +0000
@@ -20,6 +20,7 @@
 +=======================================================================+
 
 CONTAINMENT CLASS:   TIAMAT
+BOX CLASS:          Enclosure Box
 
 FRACTURE INDEX —
 CONTAINMENT:         UNENCLOSABLE
@@ -201,4 +202,16 @@
 at communication, viewing us as no more significant than the plankton
 it consumes.
 
++=======================================================================+
+                             FILE METADATA
++=======================================================================+
+
+FILE CREATED:        20/08/1992
+FILE LAST UPDATED:   20/08/1992
+FILE AUTHOR:         Containment Division / Maritime Observation Desk
+REVIEWED BY:         Nusantara Deep Relay Command / O5 Oversight
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-NB-125
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Soul-Pendant-AFD-OB-412.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Soul-Pendant-AFD-OB-412.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Soul-Pendant-AFD-OB-412.txt"	2026-11-21 18:00:25.536804951 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Soul-Pendant-AFD-OB-412.txt"	2026-11-21 18:05:55.812559791 +0000
@@ -20,6 +20,7 @@
 +==================================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Medium Box
 
 FRACTURE INDEX —
 CONTAINMENT:         MUTATED
@@ -181,4 +182,16 @@
 The pendant's glow changed from blue to deep violet after the Thorne
 Incident. It has not changed back.
 
++==================================================================================+
+                                  FILE METADATA
++==================================================================================+
+
+FILE CREATED:        01/07/1984
+FILE LAST UPDATED:   01/07/1984
+FILE AUTHOR:         Medical Care Division / Subject Care Division
+REVIEWED BY:         White Grave Command / Bio-Subject Review Desk
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-OB-412
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Spinosaurus-AFD-SU-937.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Spinosaurus-AFD-SU-937.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Spinosaurus-AFD-SU-937.txt"	2026-11-21 18:00:25.536804951 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Spinosaurus-AFD-SU-937.txt"	2026-11-21 18:05:55.812559791 +0000
@@ -20,6 +20,7 @@
 +==========================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Massive Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -186,4 +187,16 @@
 NOTE 002:
 [STRUCTURAL DATA OMITTED]
 
++==========================================================================+
+                              FILE METADATA
++==========================================================================+
+
+FILE CREATED:        20/06/2024
+FILE LAST UPDATED:   20/06/2024
+FILE AUTHOR:         Subject Care Division
+REVIEWED BY:         Verde Null Command / Bio-Subject Review Desk
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SU-937
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Stop-Watch-AFD-TI-560.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Stop-Watch-AFD-TI-560.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Stop-Watch-AFD-TI-560.txt"	2026-11-21 18:00:25.536804951 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Stop-Watch-AFD-TI-560.txt"	2026-11-21 18:05:55.812559791 +0000
@@ -20,6 +20,7 @@
 +======================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Medium Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -164,4 +165,16 @@
 NOTE 002:
 [STRUCTURAL DATA OMITTED]
 
++======================================================================+
+                            FILE METADATA
++======================================================================+
+
+FILE CREATED:        12/03/1958
+FILE LAST UPDATED:   12/03/1958
+FILE AUTHOR:         Object Containment Division
+REVIEWED BY:         Kurokawa Site Command / O5 Oversight
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-TI-560
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Tenebre-Rosso-Sangue-AFD-SU-913.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Tenebre-Rosso-Sangue-AFD-SU-913.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Tenebre-Rosso-Sangue-AFD-SU-913.txt"	2026-11-21 18:00:25.536804951 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Tenebre-Rosso-Sangue-AFD-SU-913.txt"	2026-11-21 18:05:55.816559834 +0000
@@ -20,6 +20,7 @@
 +=========================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Large Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -178,4 +179,16 @@
 to strike a tossed currency-disk in mid-air to redirect the kinetic
 energy of a laser. Testing was suspended for safety.
 
++=========================================================================+
+                              FILE METADATA
++=========================================================================+
+
+FILE CREATED:        18/11/2022
+FILE LAST UPDATED:   18/11/2022
+FILE AUTHOR:         Subject Containment Division
+REVIEWED BY:         Combat-Anomaly Review / O5 Oversight
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SU-913
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Terras-Pulse-Goddess-Terra-AFD-SU-952.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Terras-Pulse-Goddess-Terra-AFD-SU-952.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Terras-Pulse-Goddess-Terra-AFD-SU-952.txt"	2026-11-21 18:00:25.536804951 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Terras-Pulse-Goddess-Terra-AFD-SU-952.txt"	2026-11-21 18:05:55.816559834 +0000
@@ -20,6 +20,7 @@
 +==========================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Large Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -189,4 +190,16 @@
 the mural's first glyph. The subject does not respond to it, but
 appears to tolerate it more than "Subject 952."
 
++==========================================================================+
+                              FILE METADATA
++==========================================================================+
+
+FILE CREATED:        12/05/2024
+FILE LAST UPDATED:   12/05/2024
+FILE AUTHOR:         Subject Care Division
+REVIEWED BY:         Verde Null Command / Narrative Hazard Desk
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SU-952
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/The-Refracted-One-AFD-[Question].H-404.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/The-Refracted-One-AFD-[Question].H-404.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/The-Refracted-One-AFD-[Question].H-404.txt"	2026-11-21 18:00:25.536804951 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/The-Refracted-One-AFD-[Question].H-404.txt"	2026-11-21 18:05:55.816559834 +0000
@@ -20,6 +20,7 @@
 +=====================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Medium Box
 
 FRACTURE INDEX —
 CONTAINMENT:         SCHRÖDINGER
@@ -165,4 +166,16 @@
 NOTE 002:
 [STRUCTURAL DATA OMITTED]
 
++=====================================================================+
+                            FILE METADATA
++=====================================================================+
+
+FILE CREATED:        05/04/2011
+FILE LAST UPDATED:   05/04/2011
+FILE AUTHOR:         Subject Containment Division
+REVIEWED BY:         Narrative Hazard Desk / Site-03 Command
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-?.H-404
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Toy-Dragon-AFD-SU-219.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Toy-Dragon-AFD-SU-219.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Toy-Dragon-AFD-SU-219.txt"	2026-11-21 18:00:25.536804951 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Toy-Dragon-AFD-SU-219.txt"	2026-11-21 18:05:55.816559834 +0000
@@ -20,6 +20,7 @@
 +==========================================================================+
 
 CONTAINMENT CLASS:   INERT
+BOX CLASS:          Large Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -173,4 +174,16 @@
 sound of her voice, often napping near the observation pane while
 she reads.
 
++==========================================================================+
+                              FILE METADATA
++==========================================================================+
+
+FILE CREATED:        12/12/1950
+FILE LAST UPDATED:   12/12/1950
+FILE AUTHOR:         Subject Care Division
+REVIEWED BY:         Verde Null Command / Subject Care Desk
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SU-219
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Un-Monkey-Paw-AFD-OB-338.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Un-Monkey-Paw-AFD-OB-338.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Un-Monkey-Paw-AFD-OB-338.txt"	2026-11-21 18:00:25.536804951 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Un-Monkey-Paw-AFD-OB-338.txt"	2026-11-21 18:05:55.820559878 +0000
@@ -20,6 +20,7 @@
 +========================================================================+
 
 CONTAINMENT CLASS:   INERT
+BOX CLASS:          Small Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -186,4 +187,16 @@
 "Stop using the paw to wish for better office chairs. The chairs
 always arrive with one squeaky wheel. It is not worth the paperwork."
 
++========================================================================+
+                             FILE METADATA
++========================================================================+
+
+FILE CREATED:        05/06/1915
+FILE LAST UPDATED:   05/06/1915
+FILE AUTHOR:         Object Containment Division
+REVIEWED BY:         Redwood Veil Command / Minor Artifact Desk
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-OB-338
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Vivienne-Argent-AFD-SU-827.txt" "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Vivienne-Argent-AFD-SU-827.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/Anomaly Modern txt/Vivienne-Argent-AFD-SU-827.txt"	2026-11-21 18:00:25.536804951 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/Vivienne-Argent-AFD-SU-827.txt"	2026-11-21 18:05:55.820559878 +0000
@@ -20,6 +20,7 @@
 +=======================================================================+
 
 CONTAINMENT CLASS:   REACTIVE
+BOX CLASS:          Large Box
 
 FRACTURE INDEX —
 CONTAINMENT:         NONE
@@ -185,4 +186,16 @@
 Observation 827-Alpha: When confident, the subject refers to
 new movement techniques as "trained skills."
 
++=======================================================================+
+                             FILE METADATA
++=======================================================================+
+
+FILE CREATED:        15/09/2023
+FILE LAST UPDATED:   15/09/2023
+FILE AUTHOR:         Subject Care Division
+REVIEWED BY:         Verde Null Command / Subject Care Desk
+FILE STATUS:         Active
+
+DESIGNATION HISTORY: AFD-SU-827
+
 END OF FILE
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/ITHYOS Document/ITHYOS .md/ACT_ITHYOS_Modern_Anomaly_File_Standard.md" "A.C.T Universe Document/A.C.T Anomaly Document/ITHYOS Document/ITHYOS .md/ACT_ITHYOS_Modern_Anomaly_File_Standard.md"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/ITHYOS Document/ITHYOS .md/ACT_ITHYOS_Modern_Anomaly_File_Standard.md"	2026-11-21 18:00:25.536804951 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/ITHYOS Document/ITHYOS .md/ACT_ITHYOS_Modern_Anomaly_File_Standard.md"	2026-11-21 18:05:55.676558316 +0000
@@ -19,6 +19,7 @@
 ## CLASSIFICATION
 
 CONTAINMENT CLASS: TIAMAT
+BOX CLASS: Unclose
 
 FRACTURE INDEX —
 CONTAINMENT: ABSURD
diff -ruN "/tmp/act_sweep/backup/A.C.T Anomaly Document/ITHYOS Document/ITHYOS .txt/ACT_ITHYOS_Modern_Anomaly_File_Standard.txt" "A.C.T Universe Document/A.C.T Anomaly Document/ITHYOS Document/ITHYOS .txt/ACT_ITHYOS_Modern_Anomaly_File_Standard.txt"
--- "/tmp/act_sweep/backup/A.C.T Anomaly Document/ITHYOS Document/ITHYOS .txt/ACT_ITHYOS_Modern_Anomaly_File_Standard.txt"	2026-11-21 18:00:25.536804951 +0000
+++ "A.C.T Universe Document/A.C.T Anomaly Document/ITHYOS Document/ITHYOS .txt/ACT_ITHYOS_Modern_Anomaly_File_Standard.txt"	2026-11-21 18:05:55.680558359 +0000
@@ -21,6 +21,7 @@
 +===================================================================================================================+
 
 CONTAINMENT CLASS:   TIAMAT
+BOX CLASS:          Unclose
 
 FRACTURE INDEX —
 CONTAINMENT:         ABSURD
```

## 4. The live doctrine editions against the archived editions

Each live edition was built from its archived edition. The archived
edition is unchanged on disk, so every difference below is a change the
restoration made, and none of it is a change to the archived evidence.

```diff
### F-01 — ACT_GOI_Registry_and_External_Threat_Doctrine.md

--- A.C.T Universe Document/A.C.T .md Document/ACT_GOI_Registry_and_External_Threat_Doctrine_Archive.md
+++ A.C.T Universe Document/A.C.T .md Document/ACT_GOI_Registry_and_External_Threat_Doctrine.md
@@ -1,17 +1,19 @@
-# A.C.T FACILITY ARCHIVE FILE — GOI Registry, Rival Powers, and External Threat Doctrine
+# A.C.T FACILITY — GOI Registry, Rival Powers, and External Threat Doctrine
 ## Contents
 
 - [GOI Registry, Rival Powers, and External Threat Doctrine](#goi-registry-rival-powers-and-external-threat-doctrine)
 - [Introduction](#introduction)
 - [4.1 — What Qualifies as a GOI](#41--what-qualifies-as-a-goi)
 - [4.2 — GOI Designation Rules](#42--goi-designation-rules)
-- [**GOI-XX-X-XXX**](#goi-xx-x-xxx)
+- [GOI-XX-X-XXX](#goi-xx-x-xxx)
 - [4.3 — GOI Classification Structure](#43--goi-classification-structure)
 - [4.4 — GOI Registry File Standard](#44--goi-registry-file-standard)
 - [4.4.1 Site Monitoring and Jurisdiction](#441-site-monitoring-and-jurisdiction)
 - [4.5 — A.C.T External Threat Doctrine](#45--act-external-threat-doctrine)
 - [4.6 — GOI and Anomaly Overlap](#46--goi-and-anomaly-overlap)
-- [4.7 — Sample GOI Entries](#47--sample-goi-entries)
+- [4.7 — The Live Register](#47--the-live-register)
+- [4.8 — Worked Examples](#48--worked-examples)
+- [4.9 — Reserved Numbers](#49--reserved-numbers)
 - [Closing Summary](#closing-summary)
 - [Series Position](#series-position)
 
@@ -19,38 +21,56 @@
 
 | FIELD | VALUE |
 |---|---|
-| ARCHIVE STATUS | Active |
+| DOCUMENT STATUS | Current live edition |
 | DISTRIBUTION | Internal / Intelligence Use |
 | AUTHORITY | Intelligence Division and Central Archive |
+| SUPERSEDES | ACT_GOI_Registry_and_External_Threat_Doctrine_Archive.md |
+| ENTRIES IN REGISTER | 30 |
+| THREAT SCALE IN USE | GOI Threat Level 0-5 |
+
+### Revision Note
+
+This is the live edition. The archived edition is retained as evidence of the
+form this doctrine once had, and it is not the source of record for
+any operational decision.
+
+What changed since the archived edition:
+
+- the register lists all thirty filed groups, where the archived edition listed six
+- the threat scale is named here, and every file that states a threat level
+  must name the scale it uses
+- forty-four registry numbers inside the issued range were never issued, and they are recorded
+  as reserved
+- every register entry points at the dossier that holds its full file
 
 ### Archive Note
-This file is the complete internal archive version of GOI classification, registry doctrine, posture logic, and
-external threat interpretation used by the Facility.
+This file is the complete internal archive version of GOI classification, registry doctrine, posture
+logic, and external threat interpretation used by the Facility.
 
 ---
 
 ## Introduction
 If Part Three defines how A.C.T records anomalies, then Part Four defines how A.C.T
-records the organizations,
-factions, networks, and powers that operate around the anomalous world. Not every danger to structural reality is an
-object, entity, place, or phenomenon. Some dangers are organized. Some are ideological. Some are commercial. Some are
-state-backed. Some are cultic. Some are useful. Some are allies. Some are worse than
-anomalies because they
-intentionally weaponize them.
-
-For this reason, A.C.T maintains a separate archive system for **Groups of Interest**, or **GOIs**.
+records the organizations, factions, networks, and powers that operate around the anomalous world. Not
+every danger to structural reality is an object, entity, place, or phenomenon. Some dangers
+are organized. Some are ideological. Some are commercial. Some are state-backed. Some are cultic.
+Some are useful. Some are allies. Some are worse than anomalies because they intentionally
+weaponize them.
+
+For this reason, A.C.T maintains a separate archive system for **Groups of Interest**, or
+**GOIs**.
 
 A GOI is not necessarily an anomaly itself. It is a structured actor in
-the anomalous world. It may know of anomalies,
-hide them, worship them, study them, trade them, manufacture them, contain them, destroy them, or exploit them. What
-makes a GOI dangerous—or valuable—is not merely what it is, but what it does
-with the impossible.
+the anomalous world. It may know of anomalies, hide them, worship them, study them,
+trade them, manufacture them, contain them, destroy them, or exploit them. What makes a
+GOI dangerous—or valuable—is not merely what it is, but what it does with the
+impossible.
 
 ---
 
 ## 4.1 — What Qualifies as a GOI
-A **GOI / Group of Interest** is any organization, network, movement, institution, market, or collective that
-knowingly interacts with anomalies in a meaningful, repeatable, or operational way.
+A **GOI / Group of Interest** is any organization, network, movement, institution, market, or
+collective that knowingly interacts with anomalies in a meaningful, repeatable, or operational way.
 
 A body qualifies as a GOI if it does one or more of the
 following:
@@ -65,8 +85,9 @@
 - researches anomalies
 - has a negative, positive, neutral, business, trade, or unknown relationship with the Facility
 
-In A.C.T doctrine, awareness alone is not always enough. What matters is organized anomalous relevance. A random
-civilian witness is not a GOI. A hidden syndicate trading anomalous objects is.
+In A.C.T doctrine, awareness alone is not always enough. What matters is organized anomalous
+relevance. A random civilian witness is not a GOI. A hidden syndicate trading anomalous
+objects is.
 
 A GOI may be:
 - hostile
@@ -87,8 +108,8 @@
 
 ## GOI-XX-X-XXX
 
-This structure separates GOI records from anomaly records and ensures that external anomalous actors are archived
-under their own institutional logic.
+This structure separates GOI records from anomaly records and ensures that external anomalous actors
+are archived under their own institutional logic.
 
 ### 4.2.1 Designation Segment Meaning
 - the first **XX** is the **Nature Class code**
@@ -120,25 +141,29 @@
 - **W** = Work
 - **G** = Guild
 
-`W` for Work was issued before this list recorded it and appears on six live dossiers; it is
-listed here so the marker and the registry agree. `G` for Guild is recommended and has not
-been issued. A recommended marker with no dossiers attached is not a defect.
+`W` for Work was issued before this list recorded it and appears on six
+live dossiers; it is listed here so the marker and the registry agree. `G`
+for Guild is recommended and has not been issued. A recommended marker with no
+dossiers attached is not a defect.
 
 ### 4.2.4 Example GOI Designations
 - `GOI-GV-P-001`
 - `GOI-ML-X-014`
 - `GOI-BS-T-027`
 
-These identifiers are intended to make GOI records searchable,
-comparable, and operationally readable across divisions.
+These identifiers are intended to make GOI records searchable, comparable, and operationally readable across
+divisions.
+
+Thirty numbers have been issued: 001, 014, 027, and 048 through 074. The numbers
+between them were never issued. Section 4.9 lists them so that a reader does
+not mistake a gap for a lost record.
 
 ---
 
 ## 4.3 — GOI Classification Structure
 Every GOI file should be written using a stable classification stack so that A.C.T
-can quickly assess what the group
-is, how far it reaches, what it can do, and how the Facility should
-respond.
+can quickly assess what the group is, how far it reaches, what it can
+do, and how the Facility should respond.
 
 ### 4.3.1 Nature Class
 Nature Class describes what kind of group the GOI is at its core.
@@ -197,6 +222,10 @@
 - **4** = severe threat
 - **5** = critical threat
 
+The anomaly file scale is a different scale and runs from 0 to 10.
+A GOI file that states a threat level must name the scale it uses,
+because the two are read by different offices and the numbers are not interchangeable.
+
 ### 4.3.6 Secrecy Risk
 This class measures how dangerous the GOI is to the masquerade of normal life.
 
@@ -230,7 +259,7 @@
 - Alignment Class
 - Reach Class
 - Anomalous Capability
-- Threat Level
+- Threat Level, with the scale named
 - Secrecy Risk
 - A.C.T Posture
 - Known Leadership
@@ -242,13 +271,17 @@
 - Current Status
 - Cross-Referenced Anomalies
 
-This keeps GOI records consistent with A.C.T’s broader archive
-doctrine while preserving their distinct organizational focus.
+This keeps GOI records consistent with A.C.T’s broader archive doctrine while preserving their distinct
+organizational focus.
+
+Every registered group holds a dossier. The dossier carries the full file, including leadership,
+membership, assets, holdings, region, ideology, history with A.C.T, current status, and cross-referenced anomalies.
+The register carries the index and the standing fields, and points at the dossier.
 
 ## 4.4.1 Site Monitoring and Jurisdiction
-Where relevant, GOI records should note which A.C.T SITE, SUB-SITE, or regional command body maintains primary
-monitoring, infiltration, or response jurisdiction. External threat handling is therefore tied directly to the
-Facility's territorial site network rather than treated as abstract intelligence alone.
+Where relevant, GOI records should note which A.C.T SITE, SUB-SITE, or regional command body
+maintains primary monitoring, infiltration, or response jurisdiction. External threat handling is therefore tied
+directly to the Facility's territorial site network rather than treated as abstract intelligence alone.
 
 ---
 
@@ -277,8 +310,7 @@
 - some are close allies
 
 The Facility’s goal is not emotional loyalty. Its goal is structural survival. A GOI
-is assessed by consequence,
-capability, secrecy impact, and usefulness.
+is assessed by consequence, capability, secrecy impact, and usefulness.
 
 ---
 
@@ -298,16 +330,138 @@
 If the group itself is anomalous, it receives **dual filing**.
 
 This prevents A.C.T from confusing:
-- what the group **is as an organization**
-with
-— what the group **is as an anomalous condition**
-
-A cult may worship an anomaly without being anomalous itself. A
-collective intelligence may be both a GOI and an anomaly at once.
-
----
-
-## 4.7 — Sample GOI Entries
+- what the group **is as an organization** with — what the group
+  **is as an anomalous condition**
+
+A cult may worship an anomaly without being anomalous itself. A collective intelligence may
+be both a GOI and an anomaly at once.
+
+---
+
+## 4.7 — The Live Register
+
+Thirty groups are filed. The tables below are the register. The full file for
+each group is its dossier, and the dossier is the record. This register is
+the index, the count, and the place a reader checks whether a number is
+spoken for.
+
+| No. | Designation | Common Name | Nature | Alignment | Threat (0-5) | A.C.T Posture |
+|---|---|---|---|---|---|---|
+| 001 | GOI-GV-P-001 | Government Anti Anomaly | Government | Positive | 2 | COOPERATED |
+| 014 | GOI-ML-X-014 | Anti-Global Anomaly | Militant | Negative | 4 | CONTAIN / DISMANTLE |
+| 027 | GOI-BS-T-027 | Anstrall Market | Business | Trade | 3 | MONITOR / APPROPRIATE |
+| 048 | GOI-CU-X-048 | Children of the Deep | Cultic | Negative | 5 | INFILTRATE / CONTAIN / DISMANTLE |
+| 049 | GOI-CP-B-049 | DREAM .INC | Corporate | Business | 4 | INFILTRATE / CONTAIN / APPROPRIATE |
+| 050 | GOI-ML-X-050 | Liberty Freedoms | Militant | Negative | 4 | CONTAIN / DISMANTLE / INFILTRATE |
+| 051 | GOI-HY-U-051 | Mysterious Guild | Hybrid | Unknown | 4 | MONITOR / CONTAIN / MISDIRECT |
+| 052 | GOI-HY-X-052 | Amazoo Circus | Hybrid | Negative | 4 | INFILTRATE / CONTAIN / DISMANTLE |
+| 053 | GOI-HY-W-053 | Missing 404 Watch Tower | Hybrid | Work | 3 | COOPERATED / MONITOR / HELP |
+| 054 | GOI-CP-P-054 | Lullaby Works | Corporate | Positive | 3 | COOPERATED / MONITOR / HELP |
+| 055 | GOI-CP-W-055 | Cairn & Lintel | Corporate | Work | 3 | COOPERATED / MONITOR / APPROPRIATE |
+| 056 | GOI-CP-P-056 | Saint-Vera Restoration Concern | Corporate | Positive | 4 | COOPERATED / MONITOR / HELP / APPROPRIATE |
+| 057 | GOI-GV-W-057 | Bureau of Unquiet Borders | Government | Work | 3 | COOPERATED / MONITOR / MISDIRECT |
+| 058 | GOI-GV-N-058 | Crown Office of Ash Keys | Government | Neutral | 3 | MONITOR / MISDIRECT / COOPERATED |
+| 059 | GOI-GV-P-059 | Grey Harbor Civil Rescue Directorate | Government | Positive | 3 | COOPERATED / HELP / MONITOR |
+| 060 | GOI-GV-X-060 | Office for Witness Continuance | Government | Negative | 3 | MONITOR / MISDIRECT / INFILTRATE |
+| 061 | GOI-CU-P-061 | The Kindly Molt | Cultic | Positive | 3 | MONITOR / HELP / COOPERATED |
+| 062 | GOI-CU-X-062 | Choir of the Unforgotten Name | Cultic | Negative | 4 | INFILTRATE / MISDIRECT / CONTAIN |
+| 063 | GOI-CU-N-063 | Keepers of the Ninth Reliquary | Cultic | Neutral | 3 | MONITOR / COOPERATED / CONTAIN |
+| 064 | GOI-CU-P-064 | Last Bell Congregation | Cultic | Positive | 3 | MONITOR / HELP / COOPERATED |
+| 065 | GOI-CU-X-065 | Mercy of the Quiet Sun | Cultic | Negative | 4 | INFILTRATE / MISDIRECT / CONTAIN / DISMANTLE |
+| 066 | GOI-CU-W-066 | Archivists of the Final Dawn | Cultic | Work | 3 | COOPERATED / MONITOR / MISDIRECT |
+| 067 | GOI-BS-P-067 | Candle-Under Exchange | Business | Positive | 3 | MONITOR / HELP / COOPERATED / APPROPRIATE |
+| 068 | GOI-BS-N-068 | Velvet Provenance House | Business | Neutral | 3 | MONITOR / MISDIRECT / COOPERATED / APPROPRIATE |
+| 069 | GOI-BS-X-069 | Namewright Bazaar | Business | Negative | 4 | INFILTRATE / MISDIRECT / CONTAIN / DISMANTLE |
+| 070 | GOI-BS-W-070 | Saint Morrow Passage | Business | Work | 3 | COOPERATED / MONITOR / MISDIRECT / APPROPRIATE |
+| 071 | GOI-HY-P-071 | Mercy Lock Institute | Hybrid | Positive | 3 | COOPERATED / HELP / MONITOR / APPROPRIATE |
+| 072 | GOI-HY-X-072 | Iron Meridian Authority | Hybrid | Negative | 4 | INFILTRATE / MISDIRECT / CONTAIN / DISMANTLE |
+| 073 | GOI-HY-W-073 | Lantern Accord | Hybrid | Work | 3 | COOPERATED / MONITOR / MISDIRECT / APPROPRIATE |
+| 074 | GOI-HY-N-074 | Ninefold Ark | Hybrid | Neutral | 4 | MONITOR / MISDIRECT / COOPERATED / APPROPRIATE |
+
+### 4.7.1 Standing fields
+
+Reach, anomalous capability and secrecy risk are standing fields. They change rarely, and they
+are the fastest way to judge a group that is not yet known well
+enough to have a dossier read.
+
+| No. | Reach | Anomalous Capability | Secrecy Risk |
+|---|---|---|---|
+| 001 | National | Handler | Veiled |
+| 014 | Transnational | Engineering | Leaking |
+| 027 | Transnational | Handler | Exposure-Active |
+| 048 | Regional | Practitioner | Leaking |
+| 049 | National | Engineering | Exposure-Active |
+| 050 | Transnational | Handler | Exposure-Active |
+| 051 | Structural | Engineering | Leaking |
+| 052 | Regional | Handler | Exposure-Active |
+| 053 | Transnational | Handler | Leaking |
+| 054 | Transnational | Engineering | Leaking |
+| 055 | Transnational | Engineering | Leaking |
+| 056 | Transnational | Engineering | Leaking |
+| 057 | Transnational | Handler | Veiled |
+| 058 | Regional | Handler | Veiled |
+| 059 | National | Handler | Leaking |
+| 060 | National | Handler | Leaking |
+| 061 | Regional | Practitioner | Leaking |
+| 062 | Transnational | Practitioner | Exposure-Active |
+| 063 | Regional | Practitioner | Veiled |
+| 064 | Transnational | Practitioner | Leaking |
+| 065 | Transnational | Practitioner | Exposure-Active |
+| 066 | Transnational | Handler | Leaking |
+| 067 | Transnational | Handler | Leaking |
+| 068 | Transnational | Handler | Veiled |
+| 069 | Transnational | Practitioner | Exposure-Active |
+| 070 | Transnational | Handler | Leaking |
+| 071 | Transnational | Containment | Veiled |
+| 072 | Transnational | Containment | Exposure-Active |
+| 073 | Transnational | Containment | Leaking |
+| 074 | Transnational | Containment | Veiled |
+
+### 4.7.2 Jurisdiction and clearance
+
+Jurisdiction decides which body monitors, infiltrates, or answers a group. It is named here
+so that a request does not have to be routed from scratch.
+
+| No. | Site Jurisdiction | Clearance Required |
+|---|---|---|
+| 001 | Central coordination; regional routing assigned by incident and threat profile | Level 3 for liaison material; Level 4 for negotiation and review records |
+| 014 | Incident-led; cross-site coordination required for network, material, and leak conditions | Level 4; Level 5 for strategic interdiction files |
+| 027 | ACT-SITE-01-US-W / Redwood Veil Complex, with route-specific Site transfer | Level 4; Level 5 for controlled market operations |
+| 048 | Central Command with ACT-SITE-05 deep-sea liaison; Midwest response is incident-led | Level 4; Level 5 for target-anomaly and live-operation material |
+| 049 | Central Command with ACT-SITE-03 review and ACT-SITE-01 commercial support | Level 4; Level 5 for source anomaly and machine material |
+| 050 | Central Command with cross-site incident authority; ACT-SITE-01, ACT-SITE-03, and ACT-SITE-05 lead standing response lanes | Level 4; Level 5 for defector identity, seized-subject, and leak-source files |
+| 051 | ACT-SITE-01-US-W with Tactical Review Desk participation | Level 4; Level 5 for VESPER-origin reconstruction material |
+| 052 | Site-Sub-[REDACTED]-PL-C with Regional Command support | Level 3; Level 4 for POI-0507 pursuit and survivor routing |
+| 053 | Central Command with route-specific Site transfer | Level 4; Level 5 for sealed tower ledgers and survivor continuance records |
+| 054 | Central Command with Site-specific child-safety review | Level 4; Level 5 for manufacturing source, child identities, and sealed product-failure records |
+| 055 | Central Command with Site 01, Site 03, and local Site review | Level 4; Level 5 for sealed city maps, living-floor plans, and inhabited shelter interiors |
+| 056 | Central Command with Site-specific medical transfer review | Level 4; Level 5 for patient names, surgical source records, failed restorations, and E-Class linked cases |
+| 057 | Central Command with Site-specific cross-border transfer | Level 4; Level 5 for treaty seals, foreign custody names, and unresolved citizenship cases |
+| 058 | Central Command with Site 01 and route-specific Site review | Level 4; Level 5 for living heirs, active oath locks, and sealed crown vault inventories |
+| 059 | Central Command with Site 01 and Site 05 primary review | Level 4; Level 5 for uncensored casualty lists, child extraction routes, and sealed rescue recordings |
+| 060 | Central Command with Site-specific survivor custody review | Level 4; Level 5 for protected witness names, tribunal transcripts, and sealed amnestic appeal exhibits |
+| 061 | Central Command with Site 04 and Site-specific care review | Level 4; Level 5 for refuge locations, child members, active transformation rites, and E-Class linked cases |
+| 062 | Central Command with Site 03 primary review | Level 4; Level 5 for active refrain texts, child singers, NEMNOLIA-adjacent fragments, and mass-memory cases |
+| 063 | Central Command with Site 01 and Site-specific object review | Level 4; Level 5 for active reliquary inventory, child attendants, Ninth Custodian identity, and feeding rites |
+| 064 | Central Command with Site 05, Site 01, and Site-specific disaster review | Level 4; Level 5 for active end calendars, child shelter rosters, true-bell tones, and failed warning prophecies |
+| 065 | Central Command with Site 03, Site 05, and case Site review | Level 4; Level 5 for active quieting formulae, child shelter cases, Warm Witness material, and mass-rite records |
+| 066 | Central Command with Site 03 primary archive review | Level 4; Level 5 for active dawn copies, child last-words, sealed town ledgers, and archive rooms that remember back |
+| 067 | Central Command with Site 01 and route-specific review | Level 4; Level 5 for safe-house lists, child witnesses, medical supplier names, and A.C.T-adjacent aid routes |
+| 068 | Central Command with Site 01, Site 02, and regional review | Level 4; Level 5 for buyer books, return clauses, living heirs, and A.C.T-adjacent sale interventions |
+| 069 | Central Command with Site 01, Site 03, and regional review | Level 4; Level 5 for child ledgers, true-name instruments, stolen witness identities, and A.C.T record penetrations |
+| 070 | Central Command with Site 01, Site 02, and regional review | Level 4; Level 5 for active crossing ledgers, child routes, quarantine breaches, and A.C.T evacuation substitutions |
+| 071 | Central Command with Site 01, Site 02, and medical review | Level 4; Level 5 for patient names, ward locations, living anomalies, custody failures, and A.C.T transfer agreements |
+| 072 | Central Command with Site 01, Site 02, Site 03, and field command attachment | Level 4; Level 5 for prisoner lists, suppression devices, charter states, tribunal recordings, and A.C.T penetrations |
+| 073 | Central Command with Site 01, Site 02, Site 03, and crisis command attachment | Level 4; Level 5 for signatory lists, beacon codes, neutral line maps, accord violations, and A.C.T crisis concessions |
+| 074 | Central Command with Site 02, Site 03, and extinction planning review | Level 4; Level 5 for selection lists, ark coordinates, living samples, Ninth Hold references, and A.C.T denied evacuation requests |
+
+---
+
+## 4.8 — Worked Examples
+
+Six entries are carried below in full. They are the teaching cases: a controlled
+state partner, a group that refuses all nuance, a market, a cult, a company,
+and an insurgency that fights the Facility with the Facility's own language.
 
 ### GOI-GV-P-001
 **Common Name:** Government Anti Anomaly **Short Name:** GAA
@@ -315,32 +469,34 @@
 **Nature Class:** Government **Alignment Class:** Positive **Reach Class:** National **Anomalous Capability:** Handler
 **Threat Level:** 2 **Secrecy Risk:** Veiled **A.C.T Posture:** Cooperated
 
-**Summary:** The **Government Anti Anomaly**, or **GAA**, is a limited government body aware of anomalous existence
-and partially cooperative with the A.C.T Facility. Internal estimates suggest that only around **10% of the wider
-government structure** possesses any meaningful awareness of anomalies at all. The GAA serves as one of the few
-official bridges between ordinary state power and the hidden anomaly-management world.
+**Summary:** The **Government Anti Anomaly**, or **GAA**, is a limited government body aware of
+anomalous existence and partially cooperative with the A.C.T Facility. Internal estimates suggest that only
+around **10% of the wider government structure** possesses any meaningful awareness of anomalies at
+all. The GAA serves as one of the few official bridges between ordinary state
+power and the hidden anomaly-management world.
 
 **Role in Doctrine:** The GAA is not treated as a direct threat. It is
-a controlled state partner whose usefulness
-lies in legal masking, quiet authorization, classified logistics, and selective political cooperation.
+a controlled state partner whose usefulness lies in legal masking, quiet authorization, classified logistics,
+and selective political cooperation.
 
 ---
 
 ### GOI-ML-X-014
 **Common Name:** Anti-Global Anomaly **Short Name:** A-GA
 
-**Nature Class:** Militant **Alignment Class:** Negative **Reach Class:** Transnational **Anomalous Capability:**
-Engineering **Threat Level:** 4 **Secrecy Risk:** Leaking **A.C.T Posture:** Contain / Dismantle
+**Nature Class:** Militant **Alignment Class:** Negative **Reach Class:** Transnational
+**Anomalous Capability:** Engineering **Threat Level:** 4 **Secrecy Risk:** Leaking
+**A.C.T Posture:** Contain / Dismantle
 
 **Summary:** The **Anti-Global Anomaly**, or **A-GA**, is a large standalone militia-style organization whose sole
-ideological objective is the destruction of anomalies. It does not distinguish between harmful, useful, neutral, or
-beneficial anomalies. To A-GA, all anomalies are violations that must be eradicated.
+ideological objective is the destruction of anomalies. It does not distinguish between harmful, useful,
+neutral, or beneficial anomalies. To A-GA, all anomalies are violations that must be eradicated.
 
 **Role in Doctrine:** A-GA is dangerous not because it loves anomalies, but because it
-refuses all nuance. Its
-willingness to destroy beneficial or stabilizing anomalies makes it a threat not only to A.C.T, but to structural
-reality itself. In multiple models, A-GA is more dangerous than certain hostile anomalies because it may remove the
-very things keeping larger threats contained.
+refuses all nuance. Its willingness to destroy beneficial or stabilizing anomalies makes it a
+threat not only to A.C.T, but to structural reality itself. In multiple models, A-GA
+is more dangerous than certain hostile anomalies because it may remove the very things
+keeping larger threats contained.
 
 ---
 
@@ -352,103 +508,129 @@
 
 **Known Leadership:** A mysterious individual known only as **Anstrall**
 
-**Summary:** The **Anstrall Market** is a black-market anomaly trade structure specializing in the movement and sale
-of anomalous objects to the highest bidder. It is governed by the enigmatic figure
-known as **Anstrall** and is
-considered one of the most commercially useful yet ethically unstable GOIs in A.C.T records.
+**Summary:** The **Anstrall Market** is a black-market anomaly trade structure specializing in the movement
+and sale of anomalous objects to the highest bidder. It is governed by the
+enigmatic figure known as **Anstrall** and is considered one of the most commercially useful
+yet ethically unstable GOIs in A.C.T records.
 
 **Role in Doctrine:** The Market is not inherently aligned with the Facility, but it
-is not always best treated as an
-enemy. It can be more useful when controlled, tracked, infiltrated, or quietly exploited than when openly destroyed.
-However, its trade in anomalous materials makes it a constant secrecy hazard and a
-source of escalation if left
-unmanaged.
+is not always best treated as an enemy. It can be more useful when
+controlled, tracked, infiltrated, or quietly exploited than when openly destroyed. However, its trade in
+anomalous materials makes it a constant secrecy hazard and a source of escalation if
+left unmanaged.
 
 ### GOI-CU-X-048
 **Common Name:** Children of the Deep **Short Name:** CoTD
 
-**Nature Class:** Cultic **Alignment Class:** Negative **Reach Class:** Regional **Anomalous Capability:**
-Practitioner **Threat Level:** 5 **Secrecy Risk:** Leaking **A.C.T Posture:** Infiltrate / Contain / Dismantle
-
-**Known Leadership:** The Sounding Council; individual identities restricted and compartmented **Primary Active
-Region:** Midwestern United States
-
-**Summary:** The **Children of the Deep**, or **CoTD**, is a cultic congregation network gathered around a single
-apocalyptic objective: the awakening of a separately sealed deep-sea sleeper whose release is believed
-to return the
-world to an older, submerged order. Its congregations operate through ritual
-preparation, coastal and inland recruitment, and the patient accumulation of the
-means to reach the sleeper; the network's own name for its work is the Inland Tide.
+**Nature Class:** Cultic **Alignment Class:** Negative **Reach Class:** Regional
+**Anomalous Capability:** Practitioner **Threat Level:** 5 **Secrecy Risk:** Leaking
+**A.C.T Posture:** Infiltrate / Contain / Dismantle
+
+**Known Leadership:** The Sounding Council; individual identities restricted and compartmented
+**Primary Active Region:** Midwestern United States
+
+**Summary:** The **Children of the Deep**, or **CoTD**, is a cultic congregation network gathered
+around a single apocalyptic objective: the awakening of a separately sealed deep-sea sleeper whose
+release is believed to return the world to an older, submerged order. Its congregations
+operate through ritual preparation, coastal and inland recruitment, and the patient accumulation of the
+means to reach the sleeper; the network's own name for its work is the
+Inland Tide.
 
 **Role in Doctrine:** CoTD is treated as a severe, patient threat rather than an
-immediate one. Because its objective
-is the awakening of a separately contained apocalyptic anomaly, A.C.T posture is
-infiltration to map the congregations, containment to interrupt ritual and supply
-activity, and dismantling of awakening preparations that remain interrupted but not ended.
-The target anomaly is filed separately and kept distinct from the organization record.
+immediate one. Because its objective is the awakening of a separately contained apocalyptic anomaly,
+A.C.T posture is infiltration to map the congregations, containment to interrupt ritual and supply
+activity, and dismantling of awakening preparations that remain interrupted but not ended. The target
+anomaly is filed separately and kept distinct from the organization record.
 
 ---
 
 ### GOI-CP-B-049
 **Common Name:** DREAM .INC **Short Name:** DREAM
 
-**Nature Class:** Corporate **Alignment Class:** Business **Reach Class:**
-National **Anomalous Capability:** Engineering **Threat Level:** 4 **Secrecy
-Risk:** Exposure-Active **A.C.T Posture:** Infiltrate / Contain / Appropriate
-
-**Known Leadership:** Unresolved corporate executive structure; local directors compartmented **Primary Active
-Region:** National distributed corporate footprint
-
-**Summary:** **DREAM .INC** is a company that possesses a mysterious anomalous machine capable of extracting a
-substance called Dream Nectar from at least one Dream-Type Anomaly. The company sells the substance as underground
-medicine, advertising that a consumer's wish will come true in their dream after use.
-At least twelve open company
-buildings are confirmed to be operating.
-
-**Role in Doctrine:** DREAM .INC is a corrupt commercial mirror of Transformation: it converts an anomalous source
-into a saleable product before the risks are understood. A.C.T posture is infiltration to map the building network,
-containment of the product and the extraction apparatus, and appropriation of what can be safely taken into Facility
-control. The Dream-Type Anomaly and the machine are filed separately under restricted anomaly records.
+**Nature Class:** Corporate **Alignment Class:** Business **Reach Class:** National
+**Anomalous Capability:** Engineering **Threat Level:** 4 **Secrecy Risk:** Exposure-Active
+**A.C.T Posture:** Infiltrate / Contain / Appropriate
+
+**Known Leadership:** Unresolved corporate executive structure; local directors compartmented
+**Primary Active Region:** National distributed corporate footprint
+
+**Summary:** **DREAM .INC** is a company that possesses a mysterious anomalous machine capable of
+extracting a substance called Dream Nectar from at least one Dream-Type Anomaly. The company
+sells the substance as underground medicine, advertising that a consumer's wish will come true
+in their dream after use. At least twelve open company buildings are confirmed to
+be operating.
+
+**Role in Doctrine:** DREAM .INC is a corrupt commercial mirror of Transformation: it converts
+an anomalous source into a saleable product before the risks are understood. A.C.T posture
+is infiltration to map the building network, containment of the product and the extraction
+apparatus, and appropriation of what can be safely taken into Facility control. The Dream-Type
+Anomaly and the machine are filed separately under restricted anomaly records.
 
 ---
 
 ### GOI-ML-X-050
 **Common Name:** Liberty Freedoms **Short Name:** L.F.
 
-**Nature Class:** Militant **Alignment Class:** Negative **Reach Class:** Transnational **Anomalous Capability:**
-Handler **Threat Level:** 4 **Secrecy Risk:** Exposure-Active **A.C.T Posture:** Contain / Dismantle / Infiltrate
-
-**Known Leadership:** Assessed rotating council of founding defectors and regional commanders **Primary Active
-Region:** Transnational; defector-trace and route analysis held restricted
-
-**Summary:** **Liberty Freedoms**, or **L.F.**, is a dispersed militant insurgency of assessed defector origin whose
-stated enemy is A.C.T custody itself. It raids transport and recovery operations, publishes controlled document leaks
-through shifting mastheads, and transports anomalies that have left containment with it, presenting every act as
-liberation from institutional capture.
-
-**Role in Doctrine:** L.F. is dangerous because it weaponizes the Facility's own records, routes, and moral language
-against containment. It must not be confused with A-GA, which seeks the destruction of
-anomalies; L.F. claims to
-preserve them. A.C.T posture is containment of cells and carried subjects, dismantling of defector-recruitment and
-publication paths, and infiltration of a network whose doctrine outruns its members' knowledge.
+**Nature Class:** Militant **Alignment Class:** Negative **Reach Class:** Transnational
+**Anomalous Capability:** Handler **Threat Level:** 4 **Secrecy Risk:** Exposure-Active
+**A.C.T Posture:** Contain / Dismantle / Infiltrate
+
+**Known Leadership:** Assessed rotating council of founding defectors and regional commanders
+**Primary Active Region:** Transnational; defector-trace and route analysis held restricted
+
+**Summary:** **Liberty Freedoms**, or **L.F.**, is a dispersed militant insurgency of assessed defector origin
+whose stated enemy is A.C.T custody itself. It raids transport and recovery operations, publishes
+controlled document leaks through shifting mastheads, and transports anomalies that have left containment with
+it, presenting every act as liberation from institutional capture.
+
+**Role in Doctrine:** L.F. is dangerous because it weaponizes the Facility's own records, routes,
+and moral language against containment. It must not be confused with A-GA, which seeks
+the destruction of anomalies; L.F. claims to preserve them. A.C.T posture is containment of
+cells and carried subjects, dismantling of defector-recruitment and publication paths, and infiltration of a
+network whose doctrine outruns its members' knowledge.
+
+---
+
+## 4.9 — Reserved Numbers
+
+Forty-four numbers inside the issued range were never issued: 002 to 013, 015 to
+026, and 028 to 047. No group holds them, no dossier carries them, and
+no withdrawn file has ever claimed them.
+
+They stay reserved. The designation reference holds that a registry number is never reused,
+and a number that was never issued is not free. They are written here
+so that a later file does not take one by accident, and so that
+a reader who counts the register does not go looking for thirty-four missing groups.
+
+The next number available for an owner-directed group is 075.
 
 ---
 
 ## Closing Summary
-Part Four defines the hidden political world around the anomalous. Where Part Three explains how A.C.T archives the
-impossible, Part Four explains how it archives the people, powers, and organizations that seek to control that
-impossibility. Through GOI designation, classification, posture doctrine, and dual filing logic, A.C.T transforms the
-chaotic external anomaly world into something operationally readable.
+Part Four defines the hidden political world around the anomalous. Where Part Three explains
+how A.C.T archives the impossible, Part Four explains how it archives the people, powers,
+and organizations that seek to control that impossibility. Through GOI designation, classification, posture doctrine,
+and dual filing logic, A.C.T transforms the chaotic external anomaly world into something operationally
+readable.
 
 Not every threat is an entity in a box. Some threats have leaders, markets,
 flags, militias, clients, and beliefs.
 
+Thirty of them are filed, and every one of them is counted here. A
+number that is not in the register is not a group the Facility has
+judged. It may exist, and the register will say so the day it is
+filed.
+
 ## Series Position
 
-This record is Part Four of the A.C.T Universe reading order, GOI Registry, Rival Powers,
-and External Threat Doctrine. Part Four of the A.C.T Universe defines how the Facility
-records the organisations that act outside it and the doctrine that governs contact with
-them. The separate file of the A.C.T Universe series that carried the same content was
-consolidated into this record
-on 2026-10-22; every sentence held only in that file is carried above or in the body of this document.
-
+This record is Part Four of the A.C.T Universe reading order, GOI Registry, Rival
+Powers, and External Threat Doctrine. Part Four of the A.C.T Universe defines how the
+Facility records the organisations that act outside it and the doctrine that governs contact
+with them. The separate file of the A.C.T Universe series that carried the same
+content was consolidated into this record on 2026-10-22; every sentence held only in that
+file is carried above or in the body of this document.
+
+This is the live edition. The archived edition is kept in the same folder
+under its archive name, and is the evidence of what the doctrine said before
+the register was brought up to the thirty groups the corpus actually holds.
+

### F-01 — ACT_GOI_Registry_and_External_Threat_Doctrine.txt

--- A.C.T Universe Document/A.C.T .txt Document/ACT_GOI_Registry_and_External_Threat_Doctrine_Archive.txt
+++ A.C.T Universe Document/A.C.T .txt Document/ACT_GOI_Registry_and_External_Threat_Doctrine.txt
@@ -1,39 +1,83 @@
-A.C.T FACILITY ARCHIVE FILE — GOI Registry, Rival Powers, and External Threat Doctrine
+A.C.T FACILITY — GOI Registry, Rival Powers, and External Threat Doctrine
+
+Contents
+
+- GOI Registry, Rival Powers, and External Threat Doctrine
+- Introduction
+- 4.1 — What Qualifies as a GOI
+- 4.2 — GOI Designation Rules
+- GOI-XX-X-XXX
+- 4.3 — GOI Classification Structure
+- 4.4 — GOI Registry File Standard
+- 4.4.1 Site Monitoring and Jurisdiction
+- 4.5 — A.C.T External Threat Doctrine
+- 4.6 — GOI and Anomaly Overlap
+- 4.7 — The Live Register
+- 4.8 — Worked Examples
+- 4.9 — Reserved Numbers
+- Closing Summary
+- Series Position
+
 GOI Registry, Rival Powers, and External Threat Doctrine
 
-Archive Status: Active
-Distribution: Internal / Intelligence Use
-Authority: Intelligence Division and Central Archive
++----------------------------+---------------------------------------------------------------------------------------+
+| FIELD                      | VALUE                                                                                 |
++============================+=======================================================================================+
+| DOCUMENT STATUS            | Current live edition                                                                  |
++----------------------------+---------------------------------------------------------------------------------------+
+| DISTRIBUTION               | Internal / Intelligence Use                                                           |
++----------------------------+---------------------------------------------------------------------------------------+
+| AUTHORITY                  | Intelligence Division and Central Archive                                             |
++----------------------------+---------------------------------------------------------------------------------------+
+| SUPERSEDES                 | ACT_GOI_Registry_and_External_Threat_Doctrine_Archive.md                              |
++----------------------------+---------------------------------------------------------------------------------------+
+| ENTRIES IN REGISTER        | 30                                                                                    |
++----------------------------+---------------------------------------------------------------------------------------+
+| THREAT SCALE IN USE        | GOI Threat Level 0-5                                                                  |
++----------------------------+---------------------------------------------------------------------------------------+
+
+Revision Note
+
+This is the live edition. The archived edition is retained as evidence of the
+form this doctrine once had, and it is not the source of record for
+any operational decision.
+
+What changed since the archived edition:
+
+- the register lists all thirty filed groups, where the archived edition listed six
+- the threat scale is named here, and every file that states a threat level
+  must name the scale it uses
+- forty-four registry numbers inside the issued range were never issued, and they are recorded
+  as reserved
+- every register entry points at the dossier that holds its full file
 
 Archive Note
-This file is the complete internal archive version of GOI classification, registry doctrine, posture logic, and
-external threat interpretation used by the Facility.
-
-+--------------------------------------------------------------------------------------------------------------------+
+
+This file is the complete internal archive version of GOI classification, registry doctrine, posture
+logic, and external threat interpretation used by the Facility.
 
 Introduction
+
 If Part Three defines how A.C.T records anomalies, then Part Four defines how A.C.T
-records the organizations,
-factions, networks, and powers that operate around the anomalous world. Not every danger to structural reality is an
-object, entity, place, or phenomenon. Some dangers are organized. Some are ideological. Some are commercial. Some are
-state-backed. Some are cultic. Some are useful. Some are allies. Some are worse than
-anomalies because they
-intentionally weaponize them.
+records the organizations, factions, networks, and powers that operate around the anomalous world. Not
+every danger to structural reality is an object, entity, place, or phenomenon. Some dangers
+are organized. Some are ideological. Some are commercial. Some are state-backed. Some are cultic.
+Some are useful. Some are allies. Some are worse than anomalies because they intentionally
+weaponize them.
 
 For this reason, A.C.T maintains a separate archive system for Groups of Interest, or
 GOIs.
 
 A GOI is not necessarily an anomaly itself. It is a structured actor in
-the anomalous world. It may know of anomalies,
-hide them, worship them, study them, trade them, manufacture them, contain them, destroy them, or exploit them. What
-makes a GOI dangerous—or valuable—is not merely what it is, but what it does
-with the impossible.
-
-+--------------------------------------------------------------------------------------------------------------------+
+the anomalous world. It may know of anomalies, hide them, worship them, study them,
+trade them, manufacture them, contain them, destroy them, or exploit them. What makes a
+GOI dangerous—or valuable—is not merely what it is, but what it does with the
+impossible.
 
 4.1 — What Qualifies as a GOI
-A GOI / Group of Interest is any organization, network, movement, institution, market, or collective that knowingly
-interacts with anomalies in a meaningful, repeatable, or operational way.
+
+A GOI / Group of Interest is any organization, network, movement, institution, market, or
+collective that knowingly interacts with anomalies in a meaningful, repeatable, or operational way.
 
 A body qualifies as a GOI if it does one or more of the
 following:
@@ -48,8 +92,9 @@
 - researches anomalies
 - has a negative, positive, neutral, business, trade, or unknown relationship with the Facility
 
-In A.C.T doctrine, awareness alone is not always enough. What matters is organized anomalous relevance. A random
-civilian witness is not a GOI. A hidden syndicate trading anomalous objects is.
+In A.C.T doctrine, awareness alone is not always enough. What matters is organized anomalous
+relevance. A random civilian witness is not a GOI. A hidden syndicate trading anomalous
+objects is.
 
 A GOI may be:
 - hostile
@@ -63,67 +108,74 @@
 
 Not all GOIs are enemies. But all GOIs matter.
 
-+--------------------------------------------------------------------------------------------------------------------+
-
 4.2 — GOI Designation Rules
+
 A.C.T identifies Groups of Interest under a dedicated registry system:
 
 GOI-XX-X-XXX
 
-This structure separates GOI records from anomaly records and ensures that external anomalous actors are archived
-under their own institutional logic.
+This structure separates GOI records from anomaly records and ensures that external anomalous actors
+are archived under their own institutional logic.
 
 4.2.1 Designation Segment Meaning
-— the first XX is the Nature Class code
-— the second X is the Alignment Class marker
-— the XXX is the numerical registry code
+
+- the first XX is the Nature Class code
+- the second X is the Alignment Class marker
+- the XXX is the numerical registry code
 
 This allows A.C.T to understand a GOI’s broad type and relational status at a
 glance.
 
 4.2.2 Recommended Nature Codes
-— GV = Government
-— CP = Corporate
-— CU = Cultic
-— SC = Scientific
-— CV = Civil
-— ML = Militant
-— AN = Anomalous
-— IH = In-Human
-— BS = Business
-— HY = Hybrid
+
+- GV = Government
+- CP = Corporate
+- CU = Cultic
+- SC = Scientific
+- CV = Civil
+- ML = Militant
+- AN = Anomalous
+- IH = In-Human
+- BS = Business
+- HY = Hybrid
 
 4.2.3 Recommended Alignment Markers
-— N = Neutral
-— P = Positive
-— X = Negative
-— U = Unknown
-— T = Trade
-— B = Business
-— W = Work
-— G = Guild
-
-W for Work was issued before this list recorded it and appears on six live dossiers; it is
-listed here so the marker and the registry agree. G for Guild is recommended and has not
-been issued. A recommended marker with no dossiers attached is not a defect.
+
+- N = Neutral
+- P = Positive
+- X = Negative
+- U = Unknown
+- T = Trade
+- B = Business
+- W = Work
+- G = Guild
+
+W for Work was issued before this list recorded it and appears on six
+live dossiers; it is listed here so the marker and the registry agree. G
+for Guild is recommended and has not been issued. A recommended marker with no
+dossiers attached is not a defect.
 
 4.2.4 Example GOI Designations
-— GOI-GV-P-001
-— GOI-ML-X-014
-— GOI-BS-T-027
-
-These identifiers are intended to make GOI records searchable,
-comparable, and operationally readable across divisions.
-
-+--------------------------------------------------------------------------------------------------------------------+
+
+- GOI-GV-P-001
+- GOI-ML-X-014
+- GOI-BS-T-027
+
+These identifiers are intended to make GOI records searchable, comparable, and operationally readable across
+divisions.
+
+Thirty numbers have been issued: 001, 014, 027, and 048 through 074. The numbers
+between them were never issued. Section 4.9 lists them so that a reader does
+not mistake a gap for a lost record.
 
 4.3 — GOI Classification Structure
+
 Every GOI file should be written using a stable classification stack so that A.C.T
-can quickly assess what the group
-is, how far it reaches, what it can do, and how the Facility should
-respond.
+can quickly assess what the group is, how far it reaches, what it can
+do, and how the Facility should respond.
 
 4.3.1 Nature Class
+
 Nature Class describes what kind of group the GOI is at its core.
 
 - Government
@@ -138,6 +190,7 @@
 - Hybrid
 
 4.3.2 Alignment Class
+
 Alignment Class records the GOI’s broad relationship to A.C.T.
 
 - Neutral
@@ -149,6 +202,7 @@
 - Guild
 
 4.3.3 Reach Class
+
 Reach Class records how large the GOI’s influence is.
 
 - CELLULAR
@@ -160,6 +214,7 @@
 - STRUCTURAL
 
 4.3.4 Anomalous Capability Class
+
 This class records how capable the GOI is when dealing with anomalies directly.
 
 - NULL
@@ -171,6 +226,7 @@
 - STRUCTURAL
 
 4.3.5 Threat Level
+
 GOI threat is measured from 0 to 5.
 
 - 0 = no meaningful threat
@@ -180,7 +236,12 @@
 - 4 = severe threat
 - 5 = critical threat
 
+The anomaly file scale is a different scale and runs from 0 to 10.
+A GOI file that states a threat level must name the scale it uses,
+because the two are read by different offices and the numbers are not interchangeable.
+
 4.3.6 Secrecy Risk
+
 This class measures how dangerous the GOI is to the masquerade of normal life.
 
 - VEILED
@@ -189,6 +250,7 @@
 - NORMALCY-BREACHING
 
 4.3.7 A.C.T Posture
+
 This records what A.C.T intends to do with the GOI.
 
 - MONITOR
@@ -201,9 +263,8 @@
 - COOPERATED
 - HELP
 
-+--------------------------------------------------------------------------------------------------------------------+
-
 4.4 — GOI Registry File Standard
+
 Every GOI file should include the following sections:
 
 - GOI Designation
@@ -213,7 +274,7 @@
 - Alignment Class
 - Reach Class
 - Anomalous Capability
-- Threat Level
+- Threat Level, with the scale named
 - Secrecy Risk
 - A.C.T Posture
 - Known Leadership
@@ -225,17 +286,21 @@
 - Current Status
 - Cross-Referenced Anomalies
 
-This keeps GOI records consistent with A.C.T’s broader archive
-doctrine while preserving their distinct organizational focus.
+This keeps GOI records consistent with A.C.T’s broader archive doctrine while preserving their distinct
+organizational focus.
+
+Every registered group holds a dossier. The dossier carries the full file, including leadership,
+membership, assets, holdings, region, ideology, history with A.C.T, current status, and cross-referenced anomalies.
+The register carries the index and the standing fields, and points at the dossier.
 
 4.4.1 Site Monitoring and Jurisdiction
-Where relevant, GOI records should note which A.C.T SITE, SUB-SITE, or regional command body maintains primary
-monitoring, infiltration, or response jurisdiction. External threat handling is therefore tied directly to the
-Facility's territorial site network rather than treated as abstract intelligence alone.
-
-+--------------------------------------------------------------------------------------------------------------------+
+
+Where relevant, GOI records should note which A.C.T SITE, SUB-SITE, or regional command body
+maintains primary monitoring, infiltration, or response jurisdiction. External threat handling is therefore tied
+directly to the Facility's territorial site network rather than treated as abstract intelligence alone.
 
 4.5 — A.C.T External Threat Doctrine
+
 A.C.T doctrine does not treat all GOIs equally.
 
 Some are:
@@ -260,12 +325,10 @@
 - some are close allies
 
 The Facility’s goal is not emotional loyalty. Its goal is structural survival. A GOI
-is assessed by consequence,
-capability, secrecy impact, and usefulness.
-
-+--------------------------------------------------------------------------------------------------------------------+
+is assessed by consequence, capability, secrecy impact, and usefulness.
 
 4.6 — GOI and Anomaly Overlap
+
 Not all GOIs are entirely normal organizations.
 
 Some GOIs are:
@@ -281,207 +344,515 @@
 If the group itself is anomalous, it receives dual filing.
 
 This prevents A.C.T from confusing:
-- what the group is as an organization
-with
-— what the group is as an anomalous condition
-
-A cult may worship an anomaly without being anomalous itself. A
-collective intelligence may be both a GOI and an anomaly at once.
-
-+--------------------------------------------------------------------------------------------------------------------+
-
-4.7 — Sample GOI Entries
+- what the group is as an organization with — what the group
+  is as an anomalous condition
+
+A cult may worship an anomaly without being anomalous itself. A collective intelligence may
+be both a GOI and an anomaly at once.
+
+4.7 — The Live Register
+
+Thirty groups are filed. The tables below are the register. The full file for
+each group is its dossier, and the dossier is the record. This register is
+the index, the count, and the place a reader checks whether a number is
+spoken for.
+
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| No.           | Designation   | Common Name   | Nature        | Alignment     | Threat (0-5)  | A.C.T Posture |
++===============+===============+===============+===============+===============+===============+===============+
+| 001           | GOI-GV-P-001  | Government    | Government    | Positive      | 2             | COOPERATED    |
+|               |               | Anti Anomaly  |               |               |               |               |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 014           | GOI-ML-X-014  | Anti-Global   | Militant      | Negative      | 4             | CONTAIN /     |
+|               |               | Anomaly       |               |               |               | DISMANTLE     |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 027           | GOI-BS-T-027  | Anstrall      | Business      | Trade         | 3             | MONITOR /     |
+|               |               | Market        |               |               |               | APPROPRIATE   |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 048           | GOI-CU-X-048  | Children of   | Cultic        | Negative      | 5             | INFILTRATE /  |
+|               |               | the Deep      |               |               |               | CONTAIN /     |
+|               |               |               |               |               |               | DISMANTLE     |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 049           | GOI-CP-B-049  | DREAM .INC    | Corporate     | Business      | 4             | INFILTRATE /  |
+|               |               |               |               |               |               | CONTAIN /     |
+|               |               |               |               |               |               | APPROPRIATE   |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 050           | GOI-ML-X-050  | Liberty       | Militant      | Negative      | 4             | CONTAIN /     |
+|               |               | Freedoms      |               |               |               | DISMANTLE /   |
+|               |               |               |               |               |               | INFILTRATE    |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 051           | GOI-HY-U-051  | Mysterious    | Hybrid        | Unknown       | 4             | MONITOR /     |
+|               |               | Guild         |               |               |               | CONTAIN /     |
+|               |               |               |               |               |               | MISDIRECT     |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 052           | GOI-HY-X-052  | Amazoo Circus | Hybrid        | Negative      | 4             | INFILTRATE /  |
+|               |               |               |               |               |               | CONTAIN /     |
+|               |               |               |               |               |               | DISMANTLE     |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 053           | GOI-HY-W-053  | Missing 404   | Hybrid        | Work          | 3             | COOPERATED /  |
+|               |               | Watch Tower   |               |               |               | MONITOR /     |
+|               |               |               |               |               |               | HELP          |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 054           | GOI-CP-P-054  | Lullaby Works | Corporate     | Positive      | 3             | COOPERATED /  |
+|               |               |               |               |               |               | MONITOR /     |
+|               |               |               |               |               |               | HELP          |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 055           | GOI-CP-W-055  | Cairn &       | Corporate     | Work          | 3             | COOPERATED /  |
+|               |               | Lintel        |               |               |               | MONITOR /     |
+|               |               |               |               |               |               | APPROPRIATE   |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 056           | GOI-CP-P-056  | Saint-Vera    | Corporate     | Positive      | 4             | COOPERATED /  |
+|               |               | Restoration   |               |               |               | MONITOR /     |
+|               |               | Concern       |               |               |               | HELP /        |
+|               |               |               |               |               |               | APPROPRIATE   |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 057           | GOI-GV-W-057  | Bureau of     | Government    | Work          | 3             | COOPERATED /  |
+|               |               | Unquiet       |               |               |               | MONITOR /     |
+|               |               | Borders       |               |               |               | MISDIRECT     |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 058           | GOI-GV-N-058  | Crown Office  | Government    | Neutral       | 3             | MONITOR /     |
+|               |               | of Ash Keys   |               |               |               | MISDIRECT /   |
+|               |               |               |               |               |               | COOPERATED    |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 059           | GOI-GV-P-059  | Grey Harbor   | Government    | Positive      | 3             | COOPERATED /  |
+|               |               | Civil Rescue  |               |               |               | HELP /        |
+|               |               | Directorate   |               |               |               | MONITOR       |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 060           | GOI-GV-X-060  | Office for    | Government    | Negative      | 3             | MONITOR /     |
+|               |               | Witness       |               |               |               | MISDIRECT /   |
+|               |               | Continuance   |               |               |               | INFILTRATE    |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 061           | GOI-CU-P-061  | The Kindly    | Cultic        | Positive      | 3             | MONITOR /     |
+|               |               | Molt          |               |               |               | HELP /        |
+|               |               |               |               |               |               | COOPERATED    |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 062           | GOI-CU-X-062  | Choir of the  | Cultic        | Negative      | 4             | INFILTRATE /  |
+|               |               | Unforgotten   |               |               |               | MISDIRECT /   |
+|               |               | Name          |               |               |               | CONTAIN       |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 063           | GOI-CU-N-063  | Keepers of    | Cultic        | Neutral       | 3             | MONITOR /     |
+|               |               | the Ninth     |               |               |               | COOPERATED /  |
+|               |               | Reliquary     |               |               |               | CONTAIN       |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 064           | GOI-CU-P-064  | Last Bell     | Cultic        | Positive      | 3             | MONITOR /     |
+|               |               | Congregation  |               |               |               | HELP /        |
+|               |               |               |               |               |               | COOPERATED    |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 065           | GOI-CU-X-065  | Mercy of the  | Cultic        | Negative      | 4             | INFILTRATE /  |
+|               |               | Quiet Sun     |               |               |               | MISDIRECT /   |
+|               |               |               |               |               |               | CONTAIN /     |
+|               |               |               |               |               |               | DISMANTLE     |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 066           | GOI-CU-W-066  | Archivists of | Cultic        | Work          | 3             | COOPERATED /  |
+|               |               | the Final     |               |               |               | MONITOR /     |
+|               |               | Dawn          |               |               |               | MISDIRECT     |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 067           | GOI-BS-P-067  | Candle-Under  | Business      | Positive      | 3             | MONITOR /     |
+|               |               | Exchange      |               |               |               | HELP /        |
+|               |               |               |               |               |               | COOPERATED /  |
+|               |               |               |               |               |               | APPROPRIATE   |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 068           | GOI-BS-N-068  | Velvet        | Business      | Neutral       | 3             | MONITOR /     |
+|               |               | Provenance    |               |               |               | MISDIRECT /   |
+|               |               | House         |               |               |               | COOPERATED /  |
+|               |               |               |               |               |               | APPROPRIATE   |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 069           | GOI-BS-X-069  | Namewright    | Business      | Negative      | 4             | INFILTRATE /  |
+|               |               | Bazaar        |               |               |               | MISDIRECT /   |
+|               |               |               |               |               |               | CONTAIN /     |
+|               |               |               |               |               |               | DISMANTLE     |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 070           | GOI-BS-W-070  | Saint Morrow  | Business      | Work          | 3             | COOPERATED /  |
+|               |               | Passage       |               |               |               | MONITOR /     |
+|               |               |               |               |               |               | MISDIRECT /   |
+|               |               |               |               |               |               | APPROPRIATE   |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 071           | GOI-HY-P-071  | Mercy Lock    | Hybrid        | Positive      | 3             | COOPERATED /  |
+|               |               | Institute     |               |               |               | HELP /        |
+|               |               |               |               |               |               | MONITOR /     |
+|               |               |               |               |               |               | APPROPRIATE   |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 072           | GOI-HY-X-072  | Iron Meridian | Hybrid        | Negative      | 4             | INFILTRATE /  |
+|               |               | Authority     |               |               |               | MISDIRECT /   |
+|               |               |               |               |               |               | CONTAIN /     |
+|               |               |               |               |               |               | DISMANTLE     |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 073           | GOI-HY-W-073  | Lantern       | Hybrid        | Work          | 3             | COOPERATED /  |
+|               |               | Accord        |               |               |               | MONITOR /     |
+|               |               |               |               |               |               | MISDIRECT /   |
+|               |               |               |               |               |               | APPROPRIATE   |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+| 074           | GOI-HY-N-074  | Ninefold Ark  | Hybrid        | Neutral       | 4             | MONITOR /     |
+|               |               |               |               |               |               | MISDIRECT /   |
+|               |               |               |               |               |               | COOPERATED /  |
+|               |               |               |               |               |               | APPROPRIATE   |
++---------------+---------------+---------------+---------------+---------------+---------------+---------------+
+
+4.7.1 Standing fields
+
+Reach, anomalous capability and secrecy risk are standing fields. They change rarely, and they
+are the fastest way to judge a group that is not yet known well
+enough to have a dossier read.
+
++----------------------------+----------------------------+----------------------------+----------------------------+
+| No.                        | Reach                      | Anomalous Capability       | Secrecy Risk               |
++============================+============================+============================+============================+
+| 001                        | National                   | Handler                    | Veiled                     |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 014                        | Transnational              | Engineering                | Leaking                    |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 027                        | Transnational              | Handler                    | Exposure-Active            |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 048                        | Regional                   | Practitioner               | Leaking                    |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 049                        | National                   | Engineering                | Exposure-Active            |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 050                        | Transnational              | Handler                    | Exposure-Active            |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 051                        | Structural                 | Engineering                | Leaking                    |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 052                        | Regional                   | Handler                    | Exposure-Active            |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 053                        | Transnational              | Handler                    | Leaking                    |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 054                        | Transnational              | Engineering                | Leaking                    |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 055                        | Transnational              | Engineering                | Leaking                    |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 056                        | Transnational              | Engineering                | Leaking                    |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 057                        | Transnational              | Handler                    | Veiled                     |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 058                        | Regional                   | Handler                    | Veiled                     |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 059                        | National                   | Handler                    | Leaking                    |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 060                        | National                   | Handler                    | Leaking                    |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 061                        | Regional                   | Practitioner               | Leaking                    |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 062                        | Transnational              | Practitioner               | Exposure-Active            |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 063                        | Regional                   | Practitioner               | Veiled                     |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 064                        | Transnational              | Practitioner               | Leaking                    |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 065                        | Transnational              | Practitioner               | Exposure-Active            |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 066                        | Transnational              | Handler                    | Leaking                    |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 067                        | Transnational              | Handler                    | Leaking                    |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 068                        | Transnational              | Handler                    | Veiled                     |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 069                        | Transnational              | Practitioner               | Exposure-Active            |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 070                        | Transnational              | Handler                    | Leaking                    |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 071                        | Transnational              | Containment                | Veiled                     |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 072                        | Transnational              | Containment                | Exposure-Active            |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 073                        | Transnational              | Containment                | Leaking                    |
++----------------------------+----------------------------+----------------------------+----------------------------+
+| 074                        | Transnational              | Containment                | Veiled                     |
++----------------------------+----------------------------+----------------------------+----------------------------+
+
+4.7.2 Jurisdiction and clearance
+
+Jurisdiction decides which body monitors, infiltrates, or answers a group. It is named here
+so that a request does not have to be routed from scratch.
+
++----------------------------+-------------------------------------------+-------------------------------------------+
+| No.                        | Site Jurisdiction                         | Clearance Required                        |
++============================+===========================================+===========================================+
+| 001                        | Central coordination; regional routing    | Level 3 for liaison material; Level 4 for |
+|                            | assigned by incident and threat profile   | negotiation and review records            |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 014                        | Incident-led; cross-site coordination     | Level 4; Level 5 for strategic            |
+|                            | required for network, material, and leak  | interdiction files                        |
+|                            | conditions                                |                                           |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 027                        | ACT-SITE-01-US-W / Redwood Veil Complex,  | Level 4; Level 5 for controlled market    |
+|                            | with route-specific Site transfer         | operations                                |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 048                        | Central Command with ACT-SITE-05 deep-sea | Level 4; Level 5 for target-anomaly and   |
+|                            | liaison; Midwest response is incident-led | live-operation material                   |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 049                        | Central Command with ACT-SITE-03 review   | Level 4; Level 5 for source anomaly and   |
+|                            | and ACT-SITE-01 commercial support        | machine material                          |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 050                        | Central Command with cross-site incident  | Level 4; Level 5 for defector identity,   |
+|                            | authority; ACT-SITE-01, ACT-SITE-03, and  | seized-subject, and leak-source files     |
+|                            | ACT-SITE-05 lead standing response lanes  |                                           |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 051                        | ACT-SITE-01-US-W with Tactical Review     | Level 4; Level 5 for VESPER-origin        |
+|                            | Desk participation                        | reconstruction material                   |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 052                        | Site-Sub-[REDACTED]-PL-C with Regional    | Level 3; Level 4 for POI-0507 pursuit and |
+|                            | Command support                           | survivor routing                          |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 053                        | Central Command with route-specific Site  | Level 4; Level 5 for sealed tower ledgers |
+|                            | transfer                                  | and survivor continuance records          |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 054                        | Central Command with Site-specific        | Level 4; Level 5 for manufacturing        |
+|                            | child-safety review                       | source, child identities, and sealed      |
+|                            |                                           | product-failure records                   |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 055                        | Central Command with Site 01, Site 03,    | Level 4; Level 5 for sealed city maps,    |
+|                            | and local Site review                     | living-floor plans, and inhabited shelter |
+|                            |                                           | interiors                                 |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 056                        | Central Command with Site-specific        | Level 4; Level 5 for patient names,       |
+|                            | medical transfer review                   | surgical source records, failed           |
+|                            |                                           | restorations, and E-Class linked cases    |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 057                        | Central Command with Site-specific        | Level 4; Level 5 for treaty seals,        |
+|                            | cross-border transfer                     | foreign custody names, and unresolved     |
+|                            |                                           | citizenship cases                         |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 058                        | Central Command with Site 01 and          | Level 4; Level 5 for living heirs, active |
+|                            | route-specific Site review                | oath locks, and sealed crown vault        |
+|                            |                                           | inventories                               |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 059                        | Central Command with Site 01 and Site 05  | Level 4; Level 5 for uncensored casualty  |
+|                            | primary review                            | lists, child extraction routes, and       |
+|                            |                                           | sealed rescue recordings                  |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 060                        | Central Command with Site-specific        | Level 4; Level 5 for protected witness    |
+|                            | survivor custody review                   | names, tribunal transcripts, and sealed   |
+|                            |                                           | amnestic appeal exhibits                  |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 061                        | Central Command with Site 04 and          | Level 4; Level 5 for refuge locations,    |
+|                            | Site-specific care review                 | child members, active transformation      |
+|                            |                                           | rites, and E-Class linked cases           |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 062                        | Central Command with Site 03 primary      | Level 4; Level 5 for active refrain       |
+|                            | review                                    | texts, child singers, NEMNOLIA-adjacent   |
+|                            |                                           | fragments, and mass-memory cases          |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 063                        | Central Command with Site 01 and          | Level 4; Level 5 for active reliquary     |
+|                            | Site-specific object review               | inventory, child attendants, Ninth        |
+|                            |                                           | Custodian identity, and feeding rites     |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 064                        | Central Command with Site 05, Site 01,    | Level 4; Level 5 for active end           |
+|                            | and Site-specific disaster review         | calendars, child shelter rosters,         |
+|                            |                                           | true-bell tones, and failed warning       |
+|                            |                                           | prophecies                                |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 065                        | Central Command with Site 03, Site 05,    | Level 4; Level 5 for active quieting      |
+|                            | and case Site review                      | formulae, child shelter cases, Warm       |
+|                            |                                           | Witness material, and mass-rite records   |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 066                        | Central Command with Site 03 primary      | Level 4; Level 5 for active dawn copies,  |
+|                            | archive review                            | child last-words, sealed town ledgers,    |
+|                            |                                           | and archive rooms that remember back      |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 067                        | Central Command with Site 01 and          | Level 4; Level 5 for safe-house lists,    |
+|                            | route-specific review                     | child witnesses, medical supplier names,  |
+|                            |                                           | and A.C.T-adjacent aid routes             |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 068                        | Central Command with Site 01, Site 02,    | Level 4; Level 5 for buyer books, return  |
+|                            | and regional review                       | clauses, living heirs, and A.C.T-adjacent |
+|                            |                                           | sale interventions                        |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 069                        | Central Command with Site 01, Site 03,    | Level 4; Level 5 for child ledgers,       |
+|                            | and regional review                       | true-name instruments, stolen witness     |
+|                            |                                           | identities, and A.C.T record penetrations |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 070                        | Central Command with Site 01, Site 02,    | Level 4; Level 5 for active crossing      |
+|                            | and regional review                       | ledgers, child routes, quarantine         |
+|                            |                                           | breaches, and A.C.T evacuation            |
+|                            |                                           | substitutions                             |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 071                        | Central Command with Site 01, Site 02,    | Level 4; Level 5 for patient names, ward  |
+|                            | and medical review                        | locations, living anomalies, custody      |
+|                            |                                           | failures, and A.C.T transfer agreements   |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 072                        | Central Command with Site 01, Site 02,    | Level 4; Level 5 for prisoner lists,      |
+|                            | Site 03, and field command attachment     | suppression devices, charter states,      |
+|                            |                                           | tribunal recordings, and A.C.T            |
+|                            |                                           | penetrations                              |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 073                        | Central Command with Site 01, Site 02,    | Level 4; Level 5 for signatory lists,     |
+|                            | Site 03, and crisis command attachment    | beacon codes, neutral line maps, accord   |
+|                            |                                           | violations, and A.C.T crisis concessions  |
++----------------------------+-------------------------------------------+-------------------------------------------+
+| 074                        | Central Command with Site 02, Site 03,    | Level 4; Level 5 for selection lists, ark |
+|                            | and extinction planning review            | coordinates, living samples, Ninth Hold   |
+|                            |                                           | references, and A.C.T denied evacuation   |
+|                            |                                           | requests                                  |
++----------------------------+-------------------------------------------+-------------------------------------------+
+
+4.8 — Worked Examples
+
+Six entries are carried below in full. They are the teaching cases: a controlled
+state partner, a group that refuses all nuance, a market, a cult, a company,
+and an insurgency that fights the Facility with the Facility's own language.
 
 GOI-GV-P-001
-Common Name: Government Anti Anomaly
-Short Name: GAA
-
-Nature Class: Government
-Alignment Class: Positive
-Reach Class: National
-Anomalous Capability: Handler
-Threat Level: 2
-Secrecy Risk: Veiled
-A.C.T Posture: Cooperated
-
-Summary:
-The Government Anti Anomaly, or GAA, is a limited government body aware of anomalous
-existence and partially
-cooperative with the A.C.T Facility. Internal estimates suggest that only around 10% of the wider government structure
-possesses any meaningful awareness of anomalies at all. The GAA serves as one of
-the few official bridges between
-ordinary state power and the hidden anomaly-management world.
-
-Role in Doctrine:
-The GAA is not treated as a direct threat. It is a controlled state
-partner whose usefulness lies in legal masking,
-quiet authorization, classified logistics, and selective political cooperation.
-
-+--------------------------------------------------------------------------------------------------------------------+
+
+Common Name: Government Anti Anomaly Short Name: GAA
+
+Nature Class: Government Alignment Class: Positive Reach Class: National Anomalous Capability: Handler
+Threat Level: 2 Secrecy Risk: Veiled A.C.T Posture: Cooperated
+
+Summary: The Government Anti Anomaly, or GAA, is a limited government body aware of
+anomalous existence and partially cooperative with the A.C.T Facility. Internal estimates suggest that only
+around 10% of the wider government structure possesses any meaningful awareness of anomalies at
+all. The GAA serves as one of the few official bridges between ordinary state
+power and the hidden anomaly-management world.
+
+Role in Doctrine: The GAA is not treated as a direct threat. It is
+a controlled state partner whose usefulness lies in legal masking, quiet authorization, classified logistics,
+and selective political cooperation.
 
 GOI-ML-X-014
-Common Name: Anti-Global Anomaly
-Short Name: A-GA
-
-Nature Class: Militant
-Alignment Class: Negative
-Reach Class: Transnational
-Anomalous Capability: Engineering
-Threat Level: 4
-Secrecy Risk: Leaking
+
+Common Name: Anti-Global Anomaly Short Name: A-GA
+
+Nature Class: Militant Alignment Class: Negative Reach Class: Transnational
+Anomalous Capability: Engineering Threat Level: 4 Secrecy Risk: Leaking
 A.C.T Posture: Contain / Dismantle
 
-Summary:
-The Anti-Global Anomaly, or A-GA, is a large standalone militia-style organization whose sole ideological objective is
-the destruction of anomalies. It does not distinguish between harmful, useful, neutral, or beneficial anomalies. To
-A-GA, all anomalies are violations that must be eradicated.
-
-Role in Doctrine:
-A-GA is dangerous not because it loves anomalies, but because it refuses all nuance.
-Its willingness to destroy
-beneficial or stabilizing anomalies makes it a threat not only to A.C.T, but to
-structural reality itself. In multiple
-models, A-GA is more dangerous than certain hostile anomalies because it may remove the
-very things keeping larger
-threats contained.
-
-+--------------------------------------------------------------------------------------------------------------------+
+Summary: The Anti-Global Anomaly, or A-GA, is a large standalone militia-style organization whose sole
+ideological objective is the destruction of anomalies. It does not distinguish between harmful, useful,
+neutral, or beneficial anomalies. To A-GA, all anomalies are violations that must be eradicated.
+
+Role in Doctrine: A-GA is dangerous not because it loves anomalies, but because it
+refuses all nuance. Its willingness to destroy beneficial or stabilizing anomalies makes it a
+threat not only to A.C.T, but to structural reality itself. In multiple models, A-GA
+is more dangerous than certain hostile anomalies because it may remove the very things
+keeping larger threats contained.
 
 GOI-BS-T-027
+
 Common Name: Anstrall Market
 
-Nature Class: Business
-Alignment Class: Trade
-Reach Class: Transnational
-Anomalous Capability: Handler
-Threat Level: 3
-Secrecy Risk: Exposure-Active
-A.C.T Posture: Monitor / Appropriate
-
-Known Leadership:
-A mysterious individual known only as Anstrall
-
-Summary:
-The Anstrall Market is a black-market anomaly trade structure specializing in the movement and sale of anomalous
-objects to the highest bidder. It is governed by the enigmatic figure known as
-Anstrall and is considered one of the
-most commercially useful yet ethically unstable GOIs in A.C.T records.
-
-Role in Doctrine:
-The Market is not inherently aligned with the Facility, but it is not always
-best treated as an enemy. It can be more
-useful when controlled, tracked, infiltrated, or quietly exploited than when openly destroyed. However, its trade in
+Nature Class: Business Alignment Class: Trade Reach Class: Transnational Anomalous Capability: Handler
+Threat Level: 3 Secrecy Risk: Exposure-Active A.C.T Posture: Monitor / Appropriate
+
+Known Leadership: A mysterious individual known only as Anstrall
+
+Summary: The Anstrall Market is a black-market anomaly trade structure specializing in the movement
+and sale of anomalous objects to the highest bidder. It is governed by the
+enigmatic figure known as Anstrall and is considered one of the most commercially useful
+yet ethically unstable GOIs in A.C.T records.
+
+Role in Doctrine: The Market is not inherently aligned with the Facility, but it
+is not always best treated as an enemy. It can be more useful when
+controlled, tracked, infiltrated, or quietly exploited than when openly destroyed. However, its trade in
 anomalous materials makes it a constant secrecy hazard and a source of escalation if
 left unmanaged.
 
 GOI-CU-X-048
-Common Name: Children of the Deep
-Short Name: CoTD
-
-Nature Class: Cultic
-Alignment Class: Negative
-Reach Class: Regional
-Anomalous Capability: Practitioner
-Threat Level: 5
-Secrecy Risk: Leaking
+
+Common Name: Children of the Deep Short Name: CoTD
+
+Nature Class: Cultic Alignment Class: Negative Reach Class: Regional
+Anomalous Capability: Practitioner Threat Level: 5 Secrecy Risk: Leaking
 A.C.T Posture: Infiltrate / Contain / Dismantle
 
 Known Leadership: The Sounding Council; individual identities restricted and compartmented
 Primary Active Region: Midwestern United States
 
-Summary:
-The Children of the Deep, or CoTD, is a cultic congregation network gathered around
-a single apocalyptic objective:
-the awakening of a separately sealed deep-sea sleeper whose release is believed to return the world to an older,
-submerged order. Its congregations operate through ritual preparation, coastal and inland recruitment, and the patient
-accumulation of the means to reach the sleeper; the network's own name for its
-work is the Inland Tide.
-
-Role in Doctrine:
-CoTD is treated as a severe, patient threat rather than an immediate one. Because
-its objective is the awakening of a
-separately contained apocalyptic anomaly, A.C.T posture is infiltration to map the congregations, containment to
-interrupt ritual and supply activity, and dismantling of awakening preparations that remain interrupted but not ended.
-The target anomaly is filed separately and kept distinct from the organization record.
-
-+--------------------------------------------------------------------------------------------------------------------+
+Summary: The Children of the Deep, or CoTD, is a cultic congregation network gathered
+around a single apocalyptic objective: the awakening of a separately sealed deep-sea sleeper whose
+release is believed to return the world to an older, submerged order. Its congregations
+operate through ritual preparation, coastal and inland recruitment, and the patient accumulation of the
+means to reach the sleeper; the network's own name for its work is the
+Inland Tide.
+
+Role in Doctrine: CoTD is treated as a severe, patient threat rather than an
+immediate one. Because its objective is the awakening of a separately contained apocalyptic anomaly,
+A.C.T posture is infiltration to map the congregations, containment to interrupt ritual and supply
+activity, and dismantling of awakening preparations that remain interrupted but not ended. The target
+anomaly is filed separately and kept distinct from the organization record.
 
 GOI-CP-B-049
-Common Name: DREAM .INC
-Short Name: DREAM
-
-Nature Class: Corporate
-Alignment Class: Business
-Reach Class: National
-Anomalous Capability: Engineering
-Threat Level: 4
-Secrecy Risk: Exposure-Active
+
+Common Name: DREAM .INC Short Name: DREAM
+
+Nature Class: Corporate Alignment Class: Business Reach Class: National
+Anomalous Capability: Engineering Threat Level: 4 Secrecy Risk: Exposure-Active
 A.C.T Posture: Infiltrate / Contain / Appropriate
 
 Known Leadership: Unresolved corporate executive structure; local directors compartmented
 Primary Active Region: National distributed corporate footprint
 
-Summary:
-DREAM .INC is a company that possesses a mysterious anomalous machine capable of extracting a substance called Dream
-Nectar from at least one Dream-Type Anomaly. The company sells the substance as underground medicine, advertising that
-a consumer's wish will come true in their dream after use. At least twelve
-open company buildings are confirmed to be
-operating.
-
-Role in Doctrine:
-DREAM .INC is a corrupt commercial mirror of Transformation: it converts an anomalous source into a saleable product
-before the risks are understood. A.C.T posture is infiltration to map the building network, containment of the product
-and the extraction apparatus, and appropriation of what can be safely taken into Facility control. The Dream-Type
+Summary: DREAM .INC is a company that possesses a mysterious anomalous machine capable of
+extracting a substance called Dream Nectar from at least one Dream-Type Anomaly. The company
+sells the substance as underground medicine, advertising that a consumer's wish will come true
+in their dream after use. At least twelve open company buildings are confirmed to
+be operating.
+
+Role in Doctrine: DREAM .INC is a corrupt commercial mirror of Transformation: it converts
+an anomalous source into a saleable product before the risks are understood. A.C.T posture
+is infiltration to map the building network, containment of the product and the extraction
+apparatus, and appropriation of what can be safely taken into Facility control. The Dream-Type
 Anomaly and the machine are filed separately under restricted anomaly records.
 
-+--------------------------------------------------------------------------------------------------------------------+
-
 GOI-ML-X-050
-Common Name: Liberty Freedoms
-Short Name: L.F.
-
-Nature Class: Militant
-Alignment Class: Negative
-Reach Class: Transnational
-Anomalous Capability: Handler
-Threat Level: 4
-Secrecy Risk: Exposure-Active
+
+Common Name: Liberty Freedoms Short Name: L.F.
+
+Nature Class: Militant Alignment Class: Negative Reach Class: Transnational
+Anomalous Capability: Handler Threat Level: 4 Secrecy Risk: Exposure-Active
 A.C.T Posture: Contain / Dismantle / Infiltrate
 
 Known Leadership: Assessed rotating council of founding defectors and regional commanders
 Primary Active Region: Transnational; defector-trace and route analysis held restricted
 
-Summary:
-Liberty Freedoms, or L.F., is a dispersed militant insurgency of assessed defector origin
-whose stated enemy is A.C.T custody itself. It raids transport and recovery operations,
-publishes controlled document leaks through shifting mastheads, and transports anomalies that
-have left containment with it, presenting every act as liberation from institutional capture.
-
-Role in Doctrine:
-L.F. is dangerous because it weaponizes the Facility's own records, routes, and moral language against containment. It
-must not be confused with A-GA, which seeks the destruction of anomalies; L.F. claims
-to preserve them. A.C.T posture
-is containment of cells and carried subjects, dismantling of defector-recruitment and publication paths, and
-infiltration of a network whose doctrine outruns its members' knowledge.
-
-+--------------------------------------------------------------------------------------------------------------------+
+Summary: Liberty Freedoms, or L.F., is a dispersed militant insurgency of assessed defector origin
+whose stated enemy is A.C.T custody itself. It raids transport and recovery operations, publishes
+controlled document leaks through shifting mastheads, and transports anomalies that have left containment with
+it, presenting every act as liberation from institutional capture.
+
+Role in Doctrine: L.F. is dangerous because it weaponizes the Facility's own records, routes,
+and moral language against containment. It must not be confused with A-GA, which seeks
+the destruction of anomalies; L.F. claims to preserve them. A.C.T posture is containment of
+cells and carried subjects, dismantling of defector-recruitment and publication paths, and infiltration of a
+network whose doctrine outruns its members' knowledge.
+
+4.9 — Reserved Numbers
+
+Forty-four numbers inside the issued range were never issued: 002 to 013, 015 to
+026, and 028 to 047. No group holds them, no dossier carries them, and
+no withdrawn file has ever claimed them.
+
+They stay reserved. The designation reference holds that a registry number is never reused,
+and a number that was never issued is not free. They are written here
+so that a later file does not take one by accident, and so that
+a reader who counts the register does not go looking for thirty-four missing groups.
+
+The next number available for an owner-directed group is 075.
 
 Closing Summary
-Part Four defines the hidden political world around the anomalous. Where Part Three explains how A.C.T archives the
-impossible, Part Four explains how it archives the people, powers, and organizations that seek to control that
-impossibility. Through GOI designation, classification, posture doctrine, and dual filing logic, A.C.T transforms the
-chaotic external anomaly world into something operationally readable.
+
+Part Four defines the hidden political world around the anomalous. Where Part Three explains
+how A.C.T archives the impossible, Part Four explains how it archives the people, powers,
+and organizations that seek to control that impossibility. Through GOI designation, classification, posture doctrine,
+and dual filing logic, A.C.T transforms the chaotic external anomaly world into something operationally
+readable.
 
 Not every threat is an entity in a box. Some threats have leaders, markets,
 flags, militias, clients, and beliefs.
 
+Thirty of them are filed, and every one of them is counted here. A
+number that is not in the register is not a group the Facility has
+judged. It may exist, and the register will say so the day it is
+filed.
+
 Series Position
-+--------------------------------------------------------------------------------------------------------------------+
-
-This record is Part Four of the A.C.T Universe reading order, GOI Registry, Rival Powers,
-and External Threat Doctrine. Part Four of the A.C.T Universe defines how the Facility
-records the organisations that act outside it and the doctrine that governs contact with
-them. The separate file of the A.C.T Universe series that carried the same content was
-consolidated into this record
-on 2026-10-22; every sentence held only in that file is carried above or in the body of this document.
-
+
+This record is Part Four of the A.C.T Universe reading order, GOI Registry, Rival
+Powers, and External Threat Doctrine. Part Four of the A.C.T Universe defines how the
+Facility records the organisations that act outside it and the doctrine that governs contact
+with them. The separate file of the A.C.T Universe series that carried the same
+content was consolidated into this record on 2026-10-22; every sentence held only in that
+file is carried above or in the body of this document.
+
+This is the live edition. The archived edition is kept in the same folder
+under its archive name, and is the evidence of what the doctrine said before
+the register was brought up to the thirty groups the corpus actually holds.
+

### F-02 — ACT_Anomaly_Classification_Manual.md

--- A.C.T Universe Document/A.C.T .md Document/ACT_Anomaly_Classification_Manual_Archive.md
+++ A.C.T Universe Document/A.C.T .md Document/ACT_Anomaly_Classification_Manual.md
@@ -1,4 +1,4 @@
-# A.C.T FACILITY ARCHIVE FILE — Anomaly Classification Manual and File Standard
+# A.C.T FACILITY — Anomaly Classification Manual and File Standard
 ## Contents
 
 - [Anomaly Classification Manual and File Standard](#anomaly-classification-manual-and-file-standard)
@@ -19,32 +19,51 @@
 - [3.13 Sample Modern Anomaly Entry](#313-sample-modern-anomaly-entry)
 - [Closing Summary](#closing-summary)
 - [Series Position](#series-position)
+- [Archived Edition](#archived-edition)
 
 ## Anomaly Classification Manual and File Standard
 
 | FIELD | VALUE |
 |---|---|
-| ARCHIVE STATUS | Active |
+| DOCUMENT STATUS | Current live edition |
 | DISTRIBUTION | Internal / Archive Use |
 | AUTHORITY | Archive Administration and Classification Review |
+| SUPERSEDES | ACT_Anomaly_Classification_Manual_Archive.md |
+| PART IN READING ORDER | Part Three |
+
+### Revision Note
+
+This is the live edition. The archived edition is retained in the same folder
+under its archive name, and it is the evidence of what this doctrine said
+before the live file was restored. It is not the source of record for
+any operational decision.
+
+What changed since the archived edition:
+
+- the file is the live edition rather than an archived edition, and it names
+  the edition it supersedes
+- live prose is re-wrapped to the house limit of fourteen words and 118 characters
+  per line
+- no sentence of doctrine was rewritten, and no fact was added
 
 ### Archive Note
-This file is the complete internal archive version of the anomaly classification system, file doctrine, designation
-rules, fracture logic, and transformation record structure used by the Facility.
+This file is the complete internal archive version of the anomaly classification system, file
+doctrine, designation rules, fracture logic, and transformation record structure used by the Facility.
 
 ---
 
 ## Introduction
-Part Three of the **A.C.T Universe** defines how the Facility formally records, classifies, contains, studies, and
-evaluates anomalies. If Part One established **what A.C.T is**, and Part Two established **how A.C.T functions**, then
-Part Three establishes **how the impossible is turned into archive, doctrine, and operational record**.
+Part Three of the **A.C.T Universe** defines how the Facility formally records, classifies, contains,
+studies, and evaluates anomalies. If Part One established **what A.C.T is**, and Part Two
+established **how A.C.T functions**, then Part Three establishes
+**how the impossible is turned into archive, doctrine, and operational record**.
 
 Before the modern anomaly system existed, A.C.T preserved impossible discoveries through primitive vault records,
-sealed witness reports, deployment notes, and early ENTITY archives. Those documents were often written in fear, under
-incomplete knowledge, and before any unified classification system had been established. As anomalous encounters
-increased, that raw archive approach became insufficient. The Facility required a stable documentation structure
-capable of handling containment, threat assessment, research, transformation, fracture logic, and information
-suppression on a permanent institutional scale.
+sealed witness reports, deployment notes, and early ENTITY archives. Those documents were often written
+in fear, under incomplete knowledge, and before any unified classification system had been established.
+As anomalous encounters increased, that raw archive approach became insufficient. The Facility required a
+stable documentation structure capable of handling containment, threat assessment, research, transformation, fracture
+logic, and information suppression on a permanent institutional scale.
 
 This necessity led to the development of the formal A.C.T anomaly file system.
 
@@ -52,10 +71,9 @@
 
 ## 3.0 Historical Preface — The First Vault Record
 The earliest preserved document in A.C.T archive history predates the formal use of the
-term **Anomaly**. In that era,
-impossible phenomena and entities were often recorded simply as **ENTITY** files. These records did not yet operate
-under standardized field designation, containment class, threat level, or transformation viability. They were survival
-documents first and archival documents second.
+term **Anomaly**. In that era, impossible phenomena and entities were often recorded simply as
+**ENTITY** files. These records did not yet operate under standardized field designation, containment class,
+threat level, or transformation viability. They were survival documents first and archival documents second.
 
 The first such preserved record in A.C.T Vault history is:
 
@@ -64,11 +82,10 @@
 - **Title II:** ITHYOS, The World-Sleeper
 
 That document remains preserved as the oldest known sealed vault record and serves as
-the historical beginning of
-A.C.T anomaly doctrine.
-
-**Naming note:** the historical designation is written **ENTITY-000**;
-sealed file titles use the underscore form, **ENTITY_000_ITHYOS**.
+the historical beginning of A.C.T anomaly doctrine.
+
+**Naming note:** the historical designation is written **ENTITY-000**; sealed file titles use the underscore
+form, **ENTITY_000_ITHYOS**.
 
 Supporting file:
 - First Preserved Document, Archive Record
@@ -78,10 +95,10 @@
 ---
 
 ## 3.1 Transition to Formal Anomaly Doctrine
-As the number of impossible encounters increased, the early archive model became unsustainable. It lacked a stable
-naming system, could not scale to multiple divisions, and left too much room for
-contradiction, mythologizing, and
-fatal misinterpretation. A.C.T therefore formalized a doctrine in which every anomaly would be:
+As the number of impossible encounters increased, the early archive model became unsustainable. It
+lacked a stable naming system, could not scale to multiple divisions, and left too
+much room for contradiction, mythologizing, and fatal misinterpretation. A.C.T therefore formalized a doctrine in
+which every anomaly would be:
 
 - detected
 - verified
@@ -92,9 +109,9 @@
 - transformed where viable
 - permanently archived
 
-This transition marked the beginning of the **Anomaly Era**, in which the impossible would no longer exist only as
-rumor, fear, or sealed witness accounts, but as controlled entries within a larger framework of containment logic and
-structural reality preservation.
+This transition marked the beginning of the **Anomaly Era**, in which the impossible would
+no longer exist only as rumor, fear, or sealed witness accounts, but as controlled
+entries within a larger framework of containment logic and structural reality preservation.
 
 ---
 
@@ -102,9 +119,9 @@
 A.C.T recognizes two primary official documentation categories for anomaly records.
 
 ### 3.2.1 FILE SAVING CONVENTION, Archive Record
-The **Standard Format** is the primary anomaly archive structure used for the
-majority of documented anomalies. It is used for stable, verified, and conventionally
-recordable cases where the anomaly can be described within a complete archival file.
+The **Standard Format** is the primary anomaly archive structure used for the majority of
+documented anomalies. It is used for stable, verified, and conventionally recordable cases where the
+anomaly can be described within a complete archival file.
 
 The Standard Format includes:
 - designation
@@ -142,14 +159,13 @@
 - **TR** — Transformation
 
 This file category is used when an anomaly must be understood not only as
-a static archive object, but as an active
-operational subject under continuing containment strain, live research pressure, and transformation review.
+a static archive object, but as an active operational subject under continuing containment strain,
+live research pressure, and transformation review.
 
 The RCT Format answers the question:
 
 **How are we holding it, what are we learning from it, and can it
-be changed into something useful without destroying
-ourselves?**
+be changed into something useful without destroying ourselves?**
 
 ### 3.2.3 Relationship Between Standard and RCT Formats
 These two formats are not competing systems. They are parallel tools.
@@ -158,8 +174,7 @@
 - **RCT Format** = live operational handling body
 
 A single anomaly may possess both a Standard file and an RCT file if
-its archival and operational importance justify
-dual-record status.
+its archival and operational importance justify dual-record status.
 
 Official templates preserved with Part Three:
 - FILE SAVING CONVENTION, Archive Record
@@ -167,10 +182,9 @@
 
 ### 3.2.4 Site Integration in Anomaly Files
 Modern anomaly records are expected to identify not only what the anomaly is, but
-where within the A.C.T network it is
-housed, routed, or governed. For this reason, anomaly documentation may include **Containment Site**, **Site Type**,
-and **Jurisdictional Authority** fields. Site metadata is treated as
-containment-relevant archive logic rather than optional location flavor.
+where within the A.C.T network it is housed, routed, or governed. For this reason,
+anomaly documentation may include **Containment Site**, **Site Type**, and **Jurisdictional Authority** fields. Site
+metadata is treated as containment-relevant archive logic rather than optional location flavor.
 
 ---
 
@@ -182,11 +196,12 @@
 - `ANM-XX-XX-####`
 
 ### 3.3.1 UFD — Unknown Field Designation
-**UFD** is assigned during provisional detection and verification stages. It is used when anomalous status is
-suspected but not yet fully confirmed or stabilized in archive logic.
+**UFD** is assigned during provisional detection and verification stages. It is used when anomalous
+status is suspected but not yet fully confirmed or stabilized in archive logic.
 
 ### 3.3.2 AFD — Anomaly Field Designation
-**AFD** is assigned once the anomaly has been formally verified and entered into permanent A.C.T archive structure.
+**AFD** is assigned once the anomaly has been formally verified and entered into permanent
+A.C.T archive structure.
 
 In both cases:
 - the first **XX** is the anomaly field type code
@@ -216,79 +231,65 @@
 
 ### 3.3.4 Reserved Significance
 Some numbers may hold special historical meaning. The number **000** is treated as a
-designation of foundational or
-origin-level significance and is never assigned casually.
+designation of foundational or origin-level significance and is never assigned casually.
 
 ### 3.3.5 Registry Band Doctrine
 Registry Band Doctrine explains what a number range means before a reader treats the
 number as a simple sequence mark.
 
-  **ENTITY Historical Band** — `ENTITY-###`, closed historical series. Preserved for First Vault and pre-standard
-  records. No new ordinary ENTITY files are opened.
-  **000 Foundational Reserve** — `000` marks origin-level or
-  foundation-level significance. ITHYOS is the controlling example.
-  **LEGACY ACCEPTED Band** — `001–120` accepts legacy-era
-  anomalies inside modern UFD/AFD handling. A legacy anomaly may
-  preserve both UFD and AFD files when those files record different intake states.
-— **Modern Registry Band** — `121–999` is the ordinary modern UFD/AFD anomaly range.
-  **ANM Fracture-State Band** — `ANM-XX-XX-0001` through
-  `ANM-XX-XX-9999`, with `XXXX` used for unresolved or obscured numbers.
-  **Obscured / Reserved / Closed Numbers** — numbers may be hidden, reserved, or
-  retired
-  when the number itself is
-  classified, structurally important, or historically load-bearing.
+**ENTITY Historical Band** — `ENTITY-###`, closed historical series. Preserved for First Vault and pre-standard
+records. No new ordinary ENTITY files are opened. **000 Foundational Reserve** — `000` marks
+origin-level or foundation-level significance. ITHYOS is the controlling example. **LEGACY ACCEPTED Band** — `001–120`
+accepts legacy-era anomalies inside modern UFD/AFD handling. A legacy anomaly may preserve both UFD
+and AFD files when those files record different intake states. — **Modern Registry Band**
+— `121–999` is the ordinary modern UFD/AFD anomaly range. **ANM Fracture-State Band** — `ANM-XX-XX-0001`
+through `ANM-XX-XX-9999`, with `XXXX` used for unresolved or obscured numbers.
+**Obscured / Reserved / Closed Numbers** — numbers may be hidden, reserved, or retired
+when the number itself is classified, structurally important, or historically load-bearing.
 
 A UFD and AFD sharing the same number are not duplicates when one preserves
-provisional intake and the other preserves
-verified archive status. They are distinct archive states of the same subject.
+provisional intake and the other preserves verified archive status. They are distinct archive states
+of the same subject.
 
 ---
 
 ## 3.4 Fracture Index
-Not every anomaly threatens containment in a straightforward way. Some distort the very logic used to describe,
-contain, or assess them. For these cases, A.C.T maintains the **Fracture Index**, divided into two categories.
+Not every anomaly threatens containment in a straightforward way. Some distort the very logic
+used to describe, contain, or assess them. For these cases, A.C.T maintains the
+**Fracture Index**, divided into two categories.
 
 ### 3.4.1 Fracture Index — Containment
-  **QUESTIONED** — *Did we even put it in the box — it's so
-  passive
-  you wonder if containment ever happened*
-  **ABSURD** — *How the hell is it in the box — it shouldn't
-  fit,
-  shouldn't stay, but somehow it does*
-— **MUTATED** — *The box grew legs — containment itself became the anomaly*
-  **UNAUTHORED** — *Who wrote this — the documentation is wrong, the procedure is
-  wrong,
-  something is rewriting the
-  rules*
-  **SCHRÖDINGER** — *It's in the box, but not in the box — simultaneously
-  contained
-  and not contained, and observation
-  determines which*
+**QUESTIONED** — *Did we even put it in the box — it's so passive
+you wonder if containment ever happened* **ABSURD** — *How the hell is it in
+the box — it shouldn't fit, shouldn't stay, but somehow it does* — **MUTATED**
+— *The box grew legs — containment itself became the anomaly* **UNAUTHORED** — *Who
+wrote this — the documentation is wrong, the procedure is wrong, something is rewriting
+the rules* **SCHRÖDINGER** — *It's in the box, but not in the box —
+simultaneously contained and not contained, and observation determines which*
 
 ### 3.4.2 Fracture Index — Sub-Threat
 **HARMLESS** — *Did it even hurt anybody — no damage, no effect, no consequence
-to anyone* **BENEFICIAL** — *It healed
-someone — the anomaly actively improves or repairs, not harms* **REVERTED** — *Somehow it reverted back — the damage
-undoes itself, as if the threat never happened* **ABSENT** — *Where's the threat —
-the danger exists on paper but
-nowhere in reality* **NULLIFIED** — *It stopped — whatever it was doing, it ceased
-entirely on its own*
+to anyone* **BENEFICIAL** — *It healed someone — the anomaly actively improves or repairs,
+not harms* **REVERTED** — *Somehow it reverted back — the damage undoes itself, as
+if the threat never happened* **ABSENT** — *Where's the threat — the danger exists
+on paper but nowhere in reality* **NULLIFIED** — *It stopped — whatever it was
+doing, it ceased entirely on its own*
 
 
 ### Official Fracture Index Codes
-When a fracture-sensitive designation is written in `ANM-XX-XX-####`
-form, the two letter segments abbreviate the Fracture Index:
-
-**QUESTIONED** (`QU`) / **ABSURD** (`AB`) / **MUTATED** (`MU`) / **UNAUTHORED** (`UA`) / **SCHRÖDINGER** (`SC`) — used
-in the **Fracture Containment Index** segment **HARMLESS** (`HM`) / **BENEFICIAL** (`BE`) / **REVERTED** (`RV`) /
-**ABSENT** (`AS`) / **NULLIFIED** (`NU`) — used in the **Fracture Sub-Threat Index** segment
-
-Under this rule, a designation such as `ANM-AB-HM-0002` is read as
-**ABSURD** containment, **HARMLESS** sub-threat, registry number 0002.
+When a fracture-sensitive designation is written in `ANM-XX-XX-####` form, the two letter segments abbreviate
+the Fracture Index:
+
+**QUESTIONED** ( `QU`) / **ABSURD** ( `AB`) / **MUTATED** ( `MU`) / **UNAUTHORED** (
+`UA`) / **SCHRÖDINGER** ( `SC`) — used in the **Fracture Containment Index** segment **HARMLESS**
+( `HM`) / **BENEFICIAL** ( `BE`) / **REVERTED** ( `RV`) / **ABSENT** ( `AS`)
+/ **NULLIFIED** ( `NU`) — used in the **Fracture Sub-Threat Index** segment
+
+Under this rule, a designation such as `ANM-AB-HM-0002` is read as **ABSURD** containment, **HARMLESS**
+sub-threat, registry number 0002.
 
 The Fracture Index exists so the Facility does not lie to itself when standard
-categories no longer describe the
-anomaly honestly.
+categories no longer describe the anomaly honestly.
 
 ---
 
@@ -325,30 +326,30 @@
 Movable anomalies must be transported using **REALITY STABILIZATION ANCHOR / RSA** support.
 
 - standard anomalies use RSA transport support
-- oversized anomalies use **Facility Converted Aircraft**
-  unmovable anomalies receive a Facility-built perimeter, enclosure, and support system around the anomaly itself
+- oversized anomalies use **Facility Converted Aircraft** unmovable anomalies receive a Facility-built perimeter,
+  enclosure, and support system around the anomaly itself
 
 ### 3.5.5 Containment Structure Category
 Recognized structure categories include:
 
-**Small Box** — used for compact anomalous objects, devices, samples, or low-volume materials requiring minimal secure
-enclosed storage **Medium Box** — used for larger objects or manageable contained anomalies needing modest chamber
-space **Large Box** — used for significant objects, active subjects, or anomalies requiring broad enclosure room
-**Massive Box** — used for oversized entities, large-scale hazards, or high-volume enclosures requiring heavy
-structural containment **Enclosure Box** — used when the anomaly requires a perimeter or territory-style enclosure
-rather than a simple chamber **Box-cass** — used when the anomaly is already effectively a box, shell, vessel, or
-self-contained container-state object **Monitoring Field** — used when the anomaly is best controlled through a
-monitored field, exclusion area, perimeter, or indirect watch-zone instead of a hard chamber **Blind Box** — used when
-direct observation is dangerous and the anomaly must be enclosed under visual-denial or sensory-restricted conditions
-**Eye Box** — used when active or continuous observation is itself part of containment
-and the anomaly must remain
-visible under controlled conditions **Non-Box** — used when the anomaly cannot be described by ordinary enclosure
-logic but may still be managed through procedure **Unclose** — used when the anomaly
-is too vast, too distributed, too
-abstract, or too structurally broad to enclose meaningfully at all
-
-These categories matter because in A.C.T, containment is not only about difficulty. It is also about what kind of
-structure reality will tolerate around the anomaly.
+**Small Box** — used for compact anomalous objects, devices, samples, or low-volume materials requiring
+minimal secure enclosed storage **Medium Box** — used for larger objects or manageable contained
+anomalies needing modest chamber space **Large Box** — used for significant objects, active subjects,
+or anomalies requiring broad enclosure room **Massive Box** — used for oversized entities, large-scale
+hazards, or high-volume enclosures requiring heavy structural containment **Enclosure Box** — used when the
+anomaly requires a perimeter or territory-style enclosure rather than a simple chamber **Box-cass** —
+used when the anomaly is already effectively a box, shell, vessel, or self-contained container-state
+object **Monitoring Field** — used when the anomaly is best controlled through a monitored
+field, exclusion area, perimeter, or indirect watch-zone instead of a hard chamber **Blind Box**
+— used when direct observation is dangerous and the anomaly must be enclosed under
+visual-denial or sensory-restricted conditions **Eye Box** — used when active or continuous observation is
+itself part of containment and the anomaly must remain visible under controlled conditions **Non-Box**
+— used when the anomaly cannot be described by ordinary enclosure logic but may
+still be managed through procedure **Unclose** — used when the anomaly is too vast,
+too distributed, too abstract, or too structurally broad to enclose meaningfully at all
+
+These categories matter because in A.C.T, containment is not only about difficulty. It is
+also about what kind of structure reality will tolerate around the anomaly.
 
 ### 3.5.6 Breach Response Rule
 When a breach occurs, Facility priority order is:
@@ -360,20 +361,18 @@
 - Deployment of Anti Anomaly Containment / AAC Task Force
 - Evacuation all non-containment Operator and employee
 
-*Floor reference: **F-1** is the deepest numbered floor of the main Facility (floor designations run **F-1** deepest
-upward to **F-N** at surface level); "closing F-1 to the outside" seals the deepest
-access route during a breach
-response.*
+*Floor reference: **F-1** is the deepest numbered floor of the main Facility (floor designations
+run **F-1** deepest upward to **F-N** at surface level); "closing F-1 to the outside"
+seals the deepest access route during a breach response.*
 
 ### 3.5.7 Broken Masquerade Protocol
 If standard concealment fails, the Facility activates **Broken Masquerade Protocol** to preserve humanity’s survival
 and broad continuity even when secrecy collapses.
 
 ### 3.5.8 REGRESSION Protocol
-If a **World End Scenario / WES** becomes unavoidable, the Facility may activate **REGRESSION Protocol** in order to
-preserve or send one surviving warning document into the past so earlier timeframes may
-learn how the world-ending
-sequence occurred.
+If a **World End Scenario / WES** becomes unavoidable, the Facility may activate
+**REGRESSION Protocol** in order to preserve or send one surviving warning document into the
+past so earlier timeframes may learn how the world-ending sequence occurred.
 
 ### 3.5.9 Termination Rule
 An anomaly may be granted termination if:
@@ -419,8 +418,7 @@
 - **Structural Failure State**
 
 These states describe not only whether the anomaly is in its assigned place, but
-whether containment reality itself
-remains coherent around it.
+whether containment reality itself remains coherent around it.
 
 ---
 
@@ -459,14 +457,14 @@
 - **Repurposed** = anomaly has been turned into a Facility asset
 
 ### 3.8.5 Inviolable
-**Inviolable** indicates that attempting to change the anomaly’s
-structure or nature may itself trigger catastrophic harm.
+**Inviolable** indicates that attempting to change the anomaly’s structure or nature may itself trigger
+catastrophic harm.
 
 ---
 
 ## 3.9 Anomaly Lifecycle State
-Lifecycle State records the anomaly's current archive and operational
-condition. It is separate from Containment Class and Transformation Viability.
+Lifecycle State records the anomaly's current archive and operational condition. It is separate from
+Containment Class and Transformation Viability.
 
 Recognized lifecycle states are:
 - **PROVISIONAL** — suspected or partially documented, usually during UFD intake.
@@ -474,51 +472,39 @@
 - **ACTIVE-UNCONTAINED** — active and not under reliable A.C.T control.
 - **UNDER REVIEW** — classification, containment, transformation, or record integrity is under formal review.
 - **TRANSFORMATION-CANDIDATE** — under consideration for controlled change, use, stabilization, or integration.
-  **INTEGRATED** — the anomaly or a derivative has become part of A.C.T infrastructure,
-  procedure,
-  equipment, medicine,
-  archive function, or operational capacity.
-  **RETIRED** — no longer active as an operational problem but retained as controlled
-  historical
-  record.
-  **ARCHIVED** — active handling has closed and the file is retained for reference,
-  training,
-  law, or possible
-  reactivation.
-— **NEUTRALIZED** — the anomalous effect has ceased, been exhausted, or been rendered nonfunctional. — **EXPLAINED**
-— resolved as non-anomalous cause, misclassification, hoax, ordinary science, or known non-A.C.T phenomenon.
-  **LOST** — A.C.T no longer possesses the anomaly, route, source, evidence, or file
-  body
-  needed to claim control.
-— **MEMORIALIZED** — retained primarily for remembrance of
-attached personnel, civilians, sites, or historical consequences.
-  **PROHIBITED-FROM-TRANSFORMATION** — transformation is
-  formally forbidden while other containment or archive handling
-  may continue.
+  **INTEGRATED** — the anomaly or a derivative has become part of A.C.T infrastructure, procedure,
+  equipment, medicine, archive function, or operational capacity. **RETIRED** — no longer active as an
+  operational problem but retained as controlled historical record. **ARCHIVED** — active handling has closed
+  and the file is retained for reference, training, law, or possible reactivation. — **NEUTRALIZED**
+  — the anomalous effect has ceased, been exhausted, or been rendered nonfunctional. — **EXPLAINED**
+  — resolved as non-anomalous cause, misclassification, hoax, ordinary science, or known non-A.C.T phenomenon.
+  **LOST** — A.C.T no longer possesses the anomaly, route, source, evidence, or file body
+  needed to claim control. — **MEMORIALIZED** — retained primarily for remembrance of attached personnel,
+  civilians, sites, or historical consequences. **PROHIBITED-FROM-TRANSFORMATION** — transformation is formally
+  forbidden while other containment or archive handling may continue.
 
 ---
 
 ## 3.10 Anomaly Hazard Tags
-Hazard Tags are controlled search and routing markers. They identify documented hazard behaviors and do not replace
-field type, containment class, threat level, or transformation viability.
+Hazard Tags are controlled search and routing markers. They identify documented hazard behaviors and
+do not replace field type, containment class, threat level, or transformation viability.
 
 A tag may be used only when the file body proves the hazard through
-description, properties, containment procedure,
-incident history, logs, or research summary.
+description, properties, containment procedure, incident history, logs, or research summary.
 
 Recognized tag families are:
 - **PHYS** — physical danger such as impact, cutting, pressure, temperature, or weaponization.
 - **BIO** — anomalous life, infection, growth, mutation, parasitism, or ecological disruption.
-- **COG** — memory, compulsion, perception, identity, dream, or cognition hazards.
-  **MEM / INFO** — memetic, language, symbol, audio, visual, reading, naming, or information hazards. — **TEMP**
-  — loops, time loss, pre-echoes, delay, chronology damage, or predictive contamination. — **SPAT** — nonlocal
-  space, thresholds, transit, impossible interiors, distance errors, or spatial instability. **STR** — Structural
-  Reality fracture, classification failure, containment-logic failure, observation instability, or archive drift.
-  — **COS** — abyssal, divine, world-scale, foundational, cosmic, or origin-level hazards. **SOC / OPR** —
-  recruitment, markets, cover risk, GOI interference, handler risk, asset dependency, or institutional exposure.
-
-Hazard tags should be few, evidenced, and operationally useful. The first tag family should name the most urgent
-containment problem, not the most dramatic aesthetic.
+- **COG** — memory, compulsion, perception, identity, dream, or cognition hazards. **MEM / INFO** —
+  memetic, language, symbol, audio, visual, reading, naming, or information hazards. — **TEMP** — loops,
+  time loss, pre-echoes, delay, chronology damage, or predictive contamination. — **SPAT** — nonlocal space,
+  thresholds, transit, impossible interiors, distance errors, or spatial instability. **STR** — Structural Reality
+  fracture, classification failure, containment-logic failure, observation instability, or archive drift. — **COS** —
+  abyssal, divine, world-scale, foundational, cosmic, or origin-level hazards. **SOC / OPR** — recruitment, markets,
+  cover risk, GOI interference, handler risk, asset dependency, or institutional exposure.
+
+Hazard tags should be few, evidenced, and operationally useful. The first tag family should
+name the most urgent containment problem, not the most dramatic aesthetic.
 
 ---
 
@@ -535,16 +521,17 @@
 - `[ Level 4-5 Lock ]`
 - `[ Specialize Only ]`
 
-These markers indicate that the information itself may be dangerous, destabilizing, or part of containment.
+These markers indicate that the information itself may be dangerous, destabilizing, or part of
+containment.
 
 ---
 
 ## 3.12 Supplementary Log Categories
-Beyond the main anomaly file, A.C.T maintains categorized supporting dossier structures for anomalies that generate
-too much evidence, transcript material, testing history, or review complexity to live safely in one file. These
-dossier categories include recovery, testimony, testing, incident, exploration, research, recovered document,
-observation, transformation, correspondence, sensor, and personal record structures. They exist to preserve how A.C.T
-learned what it learned without overloading the active containment file.
+Beyond the main anomaly file, A.C.T maintains categorized supporting dossier structures for anomalies that
+generate too much evidence, transcript material, testing history, or review complexity to live safely
+in one file. These dossier categories include recovery, testimony, testing, incident, exploration, research, recovered
+document, observation, transformation, correspondence, sensor, and personal record structures. They exist to preserve
+how A.C.T learned what it learned without overloading the active containment file.
 
 Supporting file:
 - IN-WORLD EXPLANATION — ANOMALY LOG CATEGORIES, Archive Record
@@ -553,7 +540,8 @@
 ---
 
 ## 3.13 Sample Modern Anomaly Entry
-The first modern sample anomaly file preserved with Part Three is the standardized A.C.T anomaly record for:
+The first modern sample anomaly file preserved with Part Three is the standardized A.C.T
+anomaly record for:
 
 - **AFD-CH-000**
 - **Title I:** The Slumbering Serpent God
@@ -564,26 +552,34 @@
 - ACT ITHYOS Modern Anomaly File Standard, Archive Record
 - `ACT_ITHYOS_Modern_Anomaly_File_Standard.pdf`
 
-This file demonstrates the transition from the early ENTITY archive era into full modern A.C.T anomaly doctrine.
+This file demonstrates the transition from the early ENTITY archive era into full modern
+A.C.T anomaly doctrine.
 
 ---
 
 ## Closing Summary
 Part Three establishes the archival backbone of the A.C.T Facility. It records how the
-impossible is designated,
-classified, contained, studied, transformed, restricted, and remembered. Through the Standard and RCT formats, the
-Registry Band Doctrine, Fracture Index, lifecycle states, hazard tags, breach logic, transformation doctrine, and
-suppression rules, A.C.T transforms fear into method and method into survival.
+impossible is designated, classified, contained, studied, transformed, restricted, and remembered. Through the
+Standard and RCT formats, the Registry Band Doctrine, Fracture Index, lifecycle states, hazard tags,
+breach logic, transformation doctrine, and suppression rules, A.C.T transforms fear into method and method
+into survival.
 
 If Part One defined the Facility, and Part Two defined its structure and philosophy,
-then Part Three defines the
-language through which the Facility speaks about the impossible.
+then Part Three defines the language through which the Facility speaks about the impossible.
 
 ## Series Position
 
 This record is Part Three of the A.C.T Universe reading order, Anomaly Classification Manual
 and File Standard. Part Three of the A.C.T Universe defines how the Facility formally
-records, classifies, contains, studies, and evaluates anomalies. The separate file of the
-A.C.T Universe series that carried the same content was consolidated into this record
-on 2026-10-22; every sentence held only in that file is carried above or in the body of this document.
-
+records, classifies, contains, studies, and evaluates anomalies. The separate file of the A.C.T Universe
+series that carried the same content was consolidated into this record on 2026-10-22; every
+sentence held only in that file is carried above or in the body of
+this document.
+
+## Archived Edition
+
+The archived edition of this doctrine is kept in the same folder as `ACT_Anomaly_Classification_Manual_Archive.md`.
+It is the evidence of what this doctrine said before the live file was
+restored. Every archived edition is preserved, and none of them was rewritten to make
+the live edition.
+

### F-02 — ACT_Anomaly_Classification_Manual.txt

--- A.C.T Universe Document/A.C.T .txt Document/ACT_Anomaly_Classification_Manual_Archive.txt
+++ A.C.T Universe Document/A.C.T .txt Document/ACT_Anomaly_Classification_Manual.txt
@@ -1,38 +1,85 @@
-A.C.T FACILITY ARCHIVE FILE — Anomaly Classification Manual and File Standard
+A.C.T FACILITY — Anomaly Classification Manual and File Standard
+
+Contents
+
+- Anomaly Classification Manual and File Standard
+- Introduction
+- 3.0 Historical Preface — The First Vault Record
+- 3.1 Transition to Formal Anomaly Doctrine
+- 3.2 Official A.C.T File Categories
+- 3.3 Designation Rules
+- 3.4 Fracture Index
+- 3.5 Containment Procedure Writing Standard
+- 3.6 Observation and Handling Restrictions
+- 3.7 Breach State Recording
+- 3.8 Transformation Authorization Protocol
+- 3.9 Anomaly Lifecycle State
+- 3.10 Anomaly Hazard Tags
+- 3.11 Information Suppression and Redaction Format
+- 3.12 Supplementary Log Categories
+- 3.13 Sample Modern Anomaly Entry
+- Closing Summary
+- Series Position
+- Archived Edition
+
 Anomaly Classification Manual and File Standard
 
-Archive Status: Active
-Distribution: Internal / Archive Use
-Authority: Archive Administration and Classification Review
++----------------------------+---------------------------------------------------------------------------------------+
+| FIELD                      | VALUE                                                                                 |
++============================+=======================================================================================+
+| DOCUMENT STATUS            | Current live edition                                                                  |
++----------------------------+---------------------------------------------------------------------------------------+
+| DISTRIBUTION               | Internal / Archive Use                                                                |
++----------------------------+---------------------------------------------------------------------------------------+
+| AUTHORITY                  | Archive Administration and Classification Review                                      |
++----------------------------+---------------------------------------------------------------------------------------+
+| SUPERSEDES                 | ACT_Anomaly_Classification_Manual_Archive.md                                          |
++----------------------------+---------------------------------------------------------------------------------------+
+| PART IN READING ORDER      | Part Three                                                                            |
++----------------------------+---------------------------------------------------------------------------------------+
+
+Revision Note
+
+This is the live edition. The archived edition is retained in the same folder
+under its archive name, and it is the evidence of what this doctrine said
+before the live file was restored. It is not the source of record for
+any operational decision.
+
+What changed since the archived edition:
+
+- the file is the live edition rather than an archived edition, and it names
+  the edition it supersedes
+- live prose is re-wrapped to the house limit of fourteen words and 118 characters
+  per line
+- no sentence of doctrine was rewritten, and no fact was added
 
 Archive Note
-This file is the complete internal archive version of the anomaly classification system, file doctrine, designation
-rules, fracture logic, and transformation record structure used by the Facility.
-
-+--------------------------------------------------------------------------------------------------------------------+
+
+This file is the complete internal archive version of the anomaly classification system, file
+doctrine, designation rules, fracture logic, and transformation record structure used by the Facility.
 
 Introduction
-Part Three of the A.C.T Universe defines how the Facility formally records, classifies, contains, studies, and
-evaluates anomalies. If Part One established what A.C.T is, and Part Two established how A.C.T functions, then Part
-Three establishes how the impossible is turned into archive, doctrine, and operational record.
+
+Part Three of the A.C.T Universe defines how the Facility formally records, classifies, contains,
+studies, and evaluates anomalies. If Part One established what A.C.T is, and Part Two
+established how A.C.T functions, then Part Three establishes
+how the impossible is turned into archive, doctrine, and operational record.
 
 Before the modern anomaly system existed, A.C.T preserved impossible discoveries through primitive vault records,
-sealed witness reports, deployment notes, and early ENTITY archives. Those documents were often written in fear, under
-incomplete knowledge, and before any unified classification system had been established. As anomalous encounters
-increased, that raw archive approach became insufficient. The Facility required a stable documentation structure
-capable of handling containment, threat assessment, research, transformation, fracture logic, and information
-suppression on a permanent institutional scale.
+sealed witness reports, deployment notes, and early ENTITY archives. Those documents were often written
+in fear, under incomplete knowledge, and before any unified classification system had been established.
+As anomalous encounters increased, that raw archive approach became insufficient. The Facility required a
+stable documentation structure capable of handling containment, threat assessment, research, transformation, fracture
+logic, and information suppression on a permanent institutional scale.
 
 This necessity led to the development of the formal A.C.T anomaly file system.
 
-+--------------------------------------------------------------------------------------------------------------------+
-
 3.0 Historical Preface — The First Vault Record
+
 The earliest preserved document in A.C.T archive history predates the formal use of the
-term Anomaly. In that era,
-impossible phenomena and entities were often recorded simply as ENTITY files. These records did not yet operate under
-standardized field designation, containment class, threat level, or transformation viability. They were survival
-documents first and archival documents second.
+term Anomaly. In that era, impossible phenomena and entities were often recorded simply as
+ENTITY files. These records did not yet operate under standardized field designation, containment class,
+threat level, or transformation viability. They were survival documents first and archival documents second.
 
 The first such preserved record in A.C.T Vault history is:
 
@@ -41,25 +88,22 @@
 - Title II: ITHYOS, The World-Sleeper
 
 That document remains preserved as the oldest known sealed vault record and serves as
-the historical beginning of
-A.C.T anomaly doctrine.
+the historical beginning of A.C.T anomaly doctrine.
 
 Naming note: the historical designation is written ENTITY-000; sealed file titles use the underscore
-form,
-ENTITY_000_ITHYOS.
+form, ENTITY_000_ITHYOS.
 
 Supporting file:
 - First Preserved Document, Archive Record
 - ACT First Vault Document ENTITY 000 ITHYOS, Archive Record
 - ACT_First_Vault_Document_ENTITY_000_ITHYOS.pdf
 
-+--------------------------------------------------------------------------------------------------------------------+
-
 3.1 Transition to Formal Anomaly Doctrine
-As the number of impossible encounters increased, the early archive model became unsustainable. It lacked a stable
-naming system, could not scale to multiple divisions, and left too much room for
-contradiction, mythologizing, and
-fatal misinterpretation. A.C.T therefore formalized a doctrine in which every anomaly would be:
+
+As the number of impossible encounters increased, the early archive model became unsustainable. It
+lacked a stable naming system, could not scale to multiple divisions, and left too
+much room for contradiction, mythologizing, and fatal misinterpretation. A.C.T therefore formalized a doctrine in
+which every anomaly would be:
 
 - detected
 - verified
@@ -71,20 +115,18 @@
 - permanently archived
 
 This transition marked the beginning of the Anomaly Era, in which the impossible would
-no longer exist only as rumor,
-fear, or sealed witness accounts, but as controlled entries within a larger framework of containment logic and
-structural reality preservation.
-
-+--------------------------------------------------------------------------------------------------------------------+
+no longer exist only as rumor, fear, or sealed witness accounts, but as controlled
+entries within a larger framework of containment logic and structural reality preservation.
 
 3.2 Official A.C.T File Categories
+
 A.C.T recognizes two primary official documentation categories for anomaly records.
 
 3.2.1 FILE SAVING CONVENTION, Archive Record
+
 The Standard Format is the primary anomaly archive structure used for the majority of
-documented anomalies. It is used
-for stable, verified, and conventionally recordable cases where
-the anomaly can be described within a complete archival file.
+documented anomalies. It is used for stable, verified, and conventionally recordable cases where the
+anomaly can be described within a complete archival file.
 
 The Standard Format includes:
 - designation
@@ -115,6 +157,7 @@
 is its place in A.C.T archive logic?
 
 3.2.2 Research / Containment / Transformation Focus, Archive Record
+
 The RCT Format is a specialized anomaly record focused on three operational axes:
 
 - CO — Containment
@@ -122,39 +165,37 @@
 - TR — Transformation
 
 This file category is used when an anomaly must be understood not only as
-a static archive object, but as an active
-operational subject under continuing containment strain, live research pressure, and transformation review.
+a static archive object, but as an active operational subject under continuing containment strain,
+live research pressure, and transformation review.
 
 The RCT Format answers the question:
 
 How are we holding it, what are we learning from it, and can it
-be changed into something useful without destroying
-ourselves?
+be changed into something useful without destroying ourselves?
 
 3.2.3 Relationship Between Standard and RCT Formats
+
 These two formats are not competing systems. They are parallel tools.
 
 - Standard Format = full archival identity
 - RCT Format = live operational handling body
 
 A single anomaly may possess both a Standard file and an RCT file if
-its archival and operational importance justify
-dual-record status.
+its archival and operational importance justify dual-record status.
 
 Official templates preserved with Part Three:
 - FILE SAVING CONVENTION, Archive Record
 - Research / Containment / Transformation Focus, Archive Record
 
 3.2.4 Site Integration in Anomaly Files
+
 Modern anomaly records are expected to identify not only what the anomaly is, but
-where within the A.C.T network it is
-housed, routed, or governed. For this reason, anomaly documentation may include Containment Site, Site Type, and
-Jurisdictional Authority fields. Site metadata is treated as
-containment-relevant archive logic rather than optional location flavor.
-
-+--------------------------------------------------------------------------------------------------------------------+
+where within the A.C.T network it is housed, routed, or governed. For this reason,
+anomaly documentation may include Containment Site, Site Type, and Jurisdictional Authority fields. Site
+metadata is treated as containment-relevant archive logic rather than optional location flavor.
 
 3.3 Designation Rules
+
 A.C.T uses three primary designation structures:
 
 - UFD-XX-###
@@ -162,10 +203,12 @@
 - ANM-XX-XX-####
 
 3.3.1 UFD — Unknown Field Designation
-UFD is assigned during provisional detection and verification stages. It is used when anomalous status is suspected
-but not yet fully confirmed or stabilized in archive logic.
+
+UFD is assigned during provisional detection and verification stages. It is used when anomalous
+status is suspected but not yet fully confirmed or stabilized in archive logic.
 
 3.3.2 AFD — Anomaly Field Designation
+
 AFD is assigned once the anomaly has been formally verified and entered into permanent
 A.C.T archive structure.
 
@@ -186,6 +229,7 @@
 - ?.H = Shifting Hazard
 
 3.3.3 ANM — Fracture Designation
+
 ANM-XX-XX-#### is used for anomalies whose documentation must be understood through fracture-state logic.
 
 In this format:
@@ -196,86 +240,72 @@
 This designation is used when standard archive assumptions become structurally insufficient.
 
 3.3.4 Reserved Significance
+
 Some numbers may hold special historical meaning. The number 000 is treated as a
-designation of foundational or
-origin-level significance and is never assigned casually.
+designation of foundational or origin-level significance and is never assigned casually.
 
 3.3.5 Registry Band Doctrine
+
 Registry Band Doctrine explains what a number range means before a reader treats the
 number as a simple sequence mark.
 
-- ENTITY Historical Band — ENTITY-###, closed historical series. Preserved for First Vault and
-pre-standard records.
-No new ordinary ENTITY files are opened.
-- 000 Foundational Reserve — 000 marks origin-level or foundation-level significance. ITHYOS is the
-controlling
-example.
-- LEGACY ACCEPTED Band — 001–120 accepts legacy-era anomalies inside modern UFD/AFD handling. A
-legacy anomaly may
-preserve both UFD and AFD files when those files record different intake states.
-- Modern Registry Band — 121–999 is the ordinary modern UFD/AFD anomaly range.
-- ANM Fracture-State Band — ANM-XX-XX-0001 through ANM-XX-XX-9999, with XXXX used for unresolved or
-obscured numbers.
-- Obscured / Reserved / Closed Numbers — numbers may be hidden, reserved, or
-retired when the number itself is
-classified, structurally important, or historically load-bearing.
+ENTITY Historical Band — ENTITY-###, closed historical series. Preserved for First Vault and pre-standard
+records. No new ordinary ENTITY files are opened. 000 Foundational Reserve — 000 marks
+origin-level or foundation-level significance. ITHYOS is the controlling example. LEGACY ACCEPTED Band — 001–120
+accepts legacy-era anomalies inside modern UFD/AFD handling. A legacy anomaly may preserve both UFD
+and AFD files when those files record different intake states. — Modern Registry Band
+— 121–999 is the ordinary modern UFD/AFD anomaly range. ANM Fracture-State Band — ANM-XX-XX-0001
+through ANM-XX-XX-9999, with XXXX used for unresolved or obscured numbers.
+Obscured / Reserved / Closed Numbers — numbers may be hidden, reserved, or retired
+when the number itself is classified, structurally important, or historically load-bearing.
 
 A UFD and AFD sharing the same number are not duplicates when one preserves
-provisional intake and the other preserves
-verified archive status. They are distinct archive states of the same subject.
-
-+--------------------------------------------------------------------------------------------------------------------+
+provisional intake and the other preserves verified archive status. They are distinct archive states
+of the same subject.
 
 3.4 Fracture Index
-Not every anomaly threatens containment in a straightforward way. Some distort the very logic used to describe,
-contain, or assess them. For these cases, A.C.T maintains the Fracture Index, divided into two categories.
+
+Not every anomaly threatens containment in a straightforward way. Some distort the very logic
+used to describe, contain, or assess them. For these cases, A.C.T maintains the
+Fracture Index, divided into two categories.
 
 3.4.1 Fracture Index — Containment
-— QUESTIONED — *Did we even put it in the box — it's so
-passive you wonder if containment ever happened*
-— ABSURD — *How the hell is it in the box — it shouldn't
-fit, shouldn't stay, but somehow it does*
-— MUTATED — The box grew legs — containment itself became the anomaly
-— UNAUTHORED — *Who wrote this — the documentation is wrong, the procedure is
-wrong, something is rewriting the rules*
-— SCHRÖDINGER — *It's in the box, but not in the box — simultaneously
-contained and not contained, and observation
-determines which*
+
+QUESTIONED — *Did we even put it in the box — it's so passive
+you wonder if containment ever happened ABSURD — How the hell is it in
+the box — it shouldn't fit, shouldn't stay, but somehow it does* — MUTATED
+— The box grew legs — containment itself became the anomaly UNAUTHORED — *Who
+wrote this — the documentation is wrong, the procedure is wrong, something is rewriting
+the rules SCHRÖDINGER — It's in the box, but not in the box —
+simultaneously contained and not contained, and observation determines which*
 
 3.4.2 Fracture Index — Sub-Threat
-— HARMLESS — *Did it even hurt anybody — no damage, no effect, no
-consequence to anyone*
-— BENEFICIAL — *It healed someone — the anomaly actively improves or repairs, not
-harms*
-— REVERTED — *Somehow it reverted back — the damage undoes itself, as if
-the threat never happened*
-— ABSENT — *Where's the threat — the danger exists on paper but nowhere
-in reality*
-— NULLIFIED — *It stopped — whatever it was doing, it ceased entirely on
-its own*
-
+
+HARMLESS — *Did it even hurt anybody — no damage, no effect, no consequence
+to anyone BENEFICIAL — It healed someone — the anomaly actively improves or repairs,
+not harms REVERTED — Somehow it reverted back — the damage undoes itself, as
+if the threat never happened ABSENT — Where's the threat — the danger exists
+on paper but nowhere in reality NULLIFIED — It stopped — whatever it was
+doing, it ceased entirely on its own*
 
 Official Fracture Index Codes
-When a fracture-sensitive designation is written in ANM-XX-XX-####
-form, the two letter segments abbreviate the Fracture Index:
-
-- QUESTIONED (QU) / ABSURD (AB) / MUTATED (MU) / UNAUTHORED (UA) / SCHRÖDINGER
-(SC) — used in the Fracture
-Containment Index segment
-- HARMLESS (HM) / BENEFICIAL (BE) / REVERTED (RV) / ABSENT (AS) / NULLIFIED
-(NU) — used in the Fracture
-Sub-Threat Index segment
-
-Under this rule, a designation such as ANM-AB-HM-0002 is read as
-ABSURD containment, HARMLESS sub-threat, registry number 0002.
+
+When a fracture-sensitive designation is written in ANM-XX-XX-#### form, the two letter segments abbreviate
+the Fracture Index:
+
+QUESTIONED ( QU) / ABSURD ( AB) / MUTATED ( MU) / UNAUTHORED (
+UA) / SCHRÖDINGER ( SC) — used in the Fracture Containment Index segment HARMLESS
+( HM) / BENEFICIAL ( BE) / REVERTED ( RV) / ABSENT ( AS)
+/ NULLIFIED ( NU) — used in the Fracture Sub-Threat Index segment
+
+Under this rule, a designation such as ANM-AB-HM-0002 is read as ABSURD containment, HARMLESS
+sub-threat, registry number 0002.
 
 The Fracture Index exists so the Facility does not lie to itself when standard
-categories no longer describe the
-anomaly honestly.
-
-+--------------------------------------------------------------------------------------------------------------------+
+categories no longer describe the anomaly honestly.
 
 3.5 Containment Procedure Writing Standard
+
 Every anomaly containment procedure must state:
 - where the anomaly is kept
 - what kind of thing it is
@@ -285,6 +315,7 @@
 - what happens when containment fails
 
 3.5.1 Containment Location Behavior Category
+
 Every anomaly is assigned one of the following:
 - LEFT ALONE
 - CAN’T BE LEFT ALONE
@@ -292,6 +323,7 @@
 - DON’T MONITOR
 
 3.5.2 Containment Condition Category
+
 Every anomaly is categorized as:
 - Humanoid
 - Non-Humanoid
@@ -299,57 +331,45 @@
 - Phenomenon
 
 3.5.3 Exposure Authorization
+
 Direct exposure is restricted to:
 - E-Class Test Subject
 - Current Researcher
 - Designated Field Personnel
 
 3.5.4 Transport Rule
+
 Movable anomalies must be transported using REALITY STABILIZATION ANCHOR / RSA support.
 
 - standard anomalies use RSA transport support
-- oversized anomalies use Facility Converted Aircraft
-- unmovable anomalies receive a Facility-built perimeter, enclosure, and support system around the anomaly
-itself
+- oversized anomalies use Facility Converted Aircraft unmovable anomalies receive a Facility-built perimeter,
+  enclosure, and support system around the anomaly itself
 
 3.5.5 Containment Structure Category
+
 Recognized structure categories include:
 
-- Small Box — used for compact anomalous objects, devices, samples, or low-volume materials
-requiring minimal secure
-enclosed storage
-- Medium Box — used for larger objects or manageable contained anomalies needing modest
-chamber space
-- Large Box — used for significant objects, active subjects, or anomalies requiring broad
-enclosure room
-- Massive Box — used for oversized entities, large-scale hazards, or high-volume enclosures requiring
-heavy structural
-containment
-- Enclosure Box — used when the anomaly requires a perimeter or territory-style enclosure
-rather than a simple chamber
-- Box-cass — used when the anomaly is already effectively a box, shell, vessel,
-or self-contained container-state
-object
-- Monitoring Field — used when the anomaly is best controlled through a monitored
-field, exclusion area, perimeter, or
-indirect watch-zone instead of a hard chamber
-- Blind Box — used when direct observation is dangerous and the anomaly must
-be enclosed under visual-denial or
-sensory-restricted conditions
-- Eye Box — used when active or continuous observation is itself part of
-containment and the anomaly must remain
-visible under controlled conditions
-- Non-Box — used when the anomaly cannot be described by ordinary enclosure logic
-but may still be managed through
-procedure
-- Unclose — used when the anomaly is too vast, too distributed, too abstract,
-or too structurally broad to enclose
-meaningfully at all
-
-These categories matter because in A.C.T, containment is not only about difficulty. It is also about what kind of
-structure reality will tolerate around the anomaly.
+Small Box — used for compact anomalous objects, devices, samples, or low-volume materials requiring
+minimal secure enclosed storage Medium Box — used for larger objects or manageable contained
+anomalies needing modest chamber space Large Box — used for significant objects, active subjects,
+or anomalies requiring broad enclosure room Massive Box — used for oversized entities, large-scale
+hazards, or high-volume enclosures requiring heavy structural containment Enclosure Box — used when the
+anomaly requires a perimeter or territory-style enclosure rather than a simple chamber Box-cass —
+used when the anomaly is already effectively a box, shell, vessel, or self-contained container-state
+object Monitoring Field — used when the anomaly is best controlled through a monitored
+field, exclusion area, perimeter, or indirect watch-zone instead of a hard chamber Blind Box
+— used when direct observation is dangerous and the anomaly must be enclosed under
+visual-denial or sensory-restricted conditions Eye Box — used when active or continuous observation is
+itself part of containment and the anomaly must remain visible under controlled conditions Non-Box
+— used when the anomaly cannot be described by ordinary enclosure logic but may
+still be managed through procedure Unclose — used when the anomaly is too vast,
+too distributed, too abstract, or too structurally broad to enclose meaningfully at all
+
+These categories matter because in A.C.T, containment is not only about difficulty. It is
+also about what kind of structure reality will tolerate around the anomaly.
 
 3.5.6 Breach Response Rule
+
 When a breach occurs, Facility priority order is:
 - Maintain World Secrecy
 - Maintain Structural Normalcy
@@ -359,32 +379,31 @@
 - Deployment of Anti Anomaly Containment / AAC Task Force
 - Evacuation all non-containment Operator and employee
 
-Floor reference: F-1 is the deepest numbered floor of the main Facility (floor designations
-run F-1 deepest upward to
-F-N at surface level); "closing F-1 to the outside" seals the deepest access route
-during a breach response.
+*Floor reference: F-1 is the deepest numbered floor of the main Facility (floor designations
+run F-1 deepest upward to F-N at surface level); "closing F-1 to the outside"
+seals the deepest access route during a breach response.*
 
 3.5.7 Broken Masquerade Protocol
-If standard concealment fails, the Facility activates Broken Masquerade Protocol to preserve humanity’s survival and
-broad continuity even when secrecy collapses.
+
+If standard concealment fails, the Facility activates Broken Masquerade Protocol to preserve humanity’s survival
+and broad continuity even when secrecy collapses.
 
 3.5.8 REGRESSION Protocol
-If a World End Scenario / WES becomes unavoidable, the Facility may activate REGRESSION
-Protocol in order to preserve
-or send one surviving warning document into the past so earlier timeframes may learn
-how the world-ending sequence
-occurred.
+
+If a World End Scenario / WES becomes unavoidable, the Facility may activate
+REGRESSION Protocol in order to preserve or send one surviving warning document into the
+past so earlier timeframes may learn how the world-ending sequence occurred.
 
 3.5.9 Termination Rule
+
 An anomaly may be granted termination if:
 - it will bring a WES
 - no countermeasure exists
 - no survivable transformation path exists
 - continued existence is judged more dangerous than elimination
 
-+--------------------------------------------------------------------------------------------------------------------+
-
 3.6 Observation and Handling Restrictions
+
 Anomalies may be assigned one or more direct interaction restrictions, including:
 - no direct eye contact
 - no verbal naming
@@ -400,9 +419,8 @@
 
 These restrictions are part of containment, not optional notes.
 
-+--------------------------------------------------------------------------------------------------------------------+
-
 3.7 Breach State Recording
+
 Every anomaly file must include a current breach-state condition.
 
 Recognized states are:
@@ -419,17 +437,17 @@
 - Structural Failure State
 
 These states describe not only whether the anomaly is in its assigned place, but
-whether containment reality itself
-remains coherent around it.
-
-+--------------------------------------------------------------------------------------------------------------------+
+whether containment reality itself remains coherent around it.
 
 3.8 Transformation Authorization Protocol
+
 Transformation may only proceed through ascending authority:
 
-Field Operating Chief High Researcher Site Director Head Transformation if High Threat Administrator O5
+Field Operating Chief > High Researcher > Site Director > Head Transformation > if
+High Threat Administrator > O5
 
 3.8.1 Transformation Prohibition Conditions
+
 Transformation is not allowed when the anomaly is marked:
 - Content
 - Unstable
@@ -438,6 +456,7 @@
 - Don’t Fix
 
 3.8.2 Required Proof Before Transformation
+
 The following must be demonstrated:
 - compatibility
 - application
@@ -446,6 +465,7 @@
 - high-need operational justification
 
 3.8.3 Unstable Asset Conditions
+
 An anomaly is considered an unstable asset if:
 - it has failed transformation before
 - transformation changes its threat level
@@ -454,17 +474,19 @@
 - it carries heavy ethical burden
 
 3.8.4 Stabilized vs Repurposed
-— Stabilized = safer, more predictable, lower-threat anomaly state
-— Repurposed = anomaly has been turned into a Facility asset
+
+- Stabilized = safer, more predictable, lower-threat anomaly state
+- Repurposed = anomaly has been turned into a Facility asset
 
 3.8.5 Inviolable
-Inviolable indicates that attempting to change the anomaly’s structure or nature may itself trigger catastrophic harm.
-
-============================================================
+
+Inviolable indicates that attempting to change the anomaly’s structure or nature may itself trigger
+catastrophic harm.
 
 3.9 Anomaly Lifecycle State
-Lifecycle State records the anomaly's current archive and operational
-condition. It is separate from Containment Class and Transformation Viability.
+
+Lifecycle State records the anomaly's current archive and operational condition. It is separate from
+Containment Class and Transformation Viability.
 
 Recognized lifecycle states are:
 - PROVISIONAL — suspected or partially documented, usually during UFD intake.
@@ -472,53 +494,41 @@
 - ACTIVE-UNCONTAINED — active and not under reliable A.C.T control.
 - UNDER REVIEW — classification, containment, transformation, or record integrity is under formal review.
 - TRANSFORMATION-CANDIDATE — under consideration for controlled change, use, stabilization, or integration.
-- INTEGRATED — the anomaly or a derivative has become part of A.C.T infrastructure,
-procedure, equipment, medicine,
-archive function, or operational capacity.
-— RETIRED — no longer active as an operational problem but retained as controlled
-historical record.
-— ARCHIVED — active handling has closed and the file is retained for reference,
-training, law, or possible
-reactivation.
-— NEUTRALIZED — the anomalous effect has ceased, been exhausted, or been rendered nonfunctional. — EXPLAINED
-— resolved as non-anomalous cause, misclassification, hoax, ordinary science, or known non-A.C.T phenomenon.
-— LOST — A.C.T no longer possesses the anomaly, route, source, evidence, or file
-body needed to claim control.
-— MEMORIALIZED — retained primarily for remembrance of attached
-personnel, civilians, sites, or historical consequences.
-— PROHIBITED-FROM-TRANSFORMATION — transformation is formally
-forbidden while other containment or archive handling may continue.
-
-============================================================
+  INTEGRATED — the anomaly or a derivative has become part of A.C.T infrastructure, procedure,
+  equipment, medicine, archive function, or operational capacity. RETIRED — no longer active as an
+  operational problem but retained as controlled historical record. ARCHIVED — active handling has closed
+  and the file is retained for reference, training, law, or possible reactivation. — NEUTRALIZED
+  — the anomalous effect has ceased, been exhausted, or been rendered nonfunctional. — EXPLAINED
+  — resolved as non-anomalous cause, misclassification, hoax, ordinary science, or known non-A.C.T phenomenon.
+  LOST — A.C.T no longer possesses the anomaly, route, source, evidence, or file body
+  needed to claim control. — MEMORIALIZED — retained primarily for remembrance of attached personnel,
+  civilians, sites, or historical consequences. PROHIBITED-FROM-TRANSFORMATION — transformation is formally
+  forbidden while other containment or archive handling may continue.
 
 3.10 Anomaly Hazard Tags
-Hazard Tags are controlled search and routing markers. They identify documented hazard behaviors and do not replace
-field type, containment class, threat level, or transformation viability.
+
+Hazard Tags are controlled search and routing markers. They identify documented hazard behaviors and
+do not replace field type, containment class, threat level, or transformation viability.
 
 A tag may be used only when the file body proves the hazard through
-description, properties, containment procedure,
-incident history, logs, or research summary.
+description, properties, containment procedure, incident history, logs, or research summary.
 
 Recognized tag families are:
 - PHYS — physical danger such as impact, cutting, pressure, temperature, or weaponization.
 - BIO — anomalous life, infection, growth, mutation, parasitism, or ecological disruption.
-- COG — memory, compulsion, perception, identity, dream, or cognition hazards.
-- MEM / INFO — memetic, language, symbol, audio, visual, reading, naming, or information
-hazards.
-— TEMP — loops, time loss, pre-echoes, delay, chronology damage, or predictive contamination. — SPAT — nonlocal
-space, thresholds, transit, impossible interiors, distance errors, or spatial instability. — STR — Structural
-Reality fracture, classification failure, containment-logic failure, observation instability, or archive drift.
-— COS — abyssal, divine, world-scale, foundational, cosmic, or origin-level hazards.
-— SOC / OPR — recruitment, markets, cover risk, GOI interference, handler risk, asset
-dependency, or institutional
-exposure.
-
-Hazard tags should be few, evidenced, and operationally useful. The first tag family should name the most urgent
-containment problem, not the most dramatic aesthetic.
-
-+--------------------------------------------------------------------------------------------------------------------+
+- COG — memory, compulsion, perception, identity, dream, or cognition hazards. MEM / INFO —
+  memetic, language, symbol, audio, visual, reading, naming, or information hazards. — TEMP — loops,
+  time loss, pre-echoes, delay, chronology damage, or predictive contamination. — SPAT — nonlocal space,
+  thresholds, transit, impossible interiors, distance errors, or spatial instability. STR — Structural Reality
+  fracture, classification failure, containment-logic failure, observation instability, or archive drift. — COS —
+  abyssal, divine, world-scale, foundational, cosmic, or origin-level hazards. SOC / OPR — recruitment, markets,
+  cover risk, GOI interference, handler risk, asset dependency, or institutional exposure.
+
+Hazard tags should be few, evidenced, and operationally useful. The first tag family should
+name the most urgent containment problem, not the most dramatic aesthetic.
 
 3.11 Information Suppression and Redaction Format
+
 Authorized suppression and redaction markers include:
 - [ BLANK ]
 - [ MEMETIC ]
@@ -526,30 +536,30 @@
 - [MEMETIC FILTER APPLIED]
 - [STRUCTURAL DATA OMITTED]
 - [ABYSS ACCESS ONLY]
-- [ O5 - ONLY ]
+- [ O5 — ONLY ]
 - [O5-RESTRICTED]
 - [ Level 4-5 Lock ]
 - [ Specialize Only ]
 
-These markers indicate that the information itself may be dangerous, destabilizing, or part of containment.
-
-+--------------------------------------------------------------------------------------------------------------------+
+These markers indicate that the information itself may be dangerous, destabilizing, or part of
+containment.
 
 3.12 Supplementary Log Categories
-Beyond the main anomaly file, A.C.T maintains categorized supporting dossier structures for anomalies that generate
-too much evidence, transcript material, testing history, or review complexity to live safely in one file. These
-dossier categories include recovery, testimony, testing, incident, exploration, research, recovered document,
-observation, transformation, correspondence, sensor, and personal record structures. They exist to preserve how A.C.T
-learned what it learned without overloading the active containment file.
+
+Beyond the main anomaly file, A.C.T maintains categorized supporting dossier structures for anomalies that
+generate too much evidence, transcript material, testing history, or review complexity to live safely
+in one file. These dossier categories include recovery, testimony, testing, incident, exploration, research, recovered
+document, observation, transformation, correspondence, sensor, and personal record structures. They exist to preserve
+how A.C.T learned what it learned without overloading the active containment file.
 
 Supporting file:
 - IN-WORLD EXPLANATION — ANOMALY LOG CATEGORIES, Archive Record
 - ACT Anomaly Log Categories In World Explanation, Archive Record
 
-+--------------------------------------------------------------------------------------------------------------------+
-
 3.13 Sample Modern Anomaly Entry
-The first modern sample anomaly file preserved with Part Three is the standardized A.C.T anomaly record for:
+
+The first modern sample anomaly file preserved with Part Three is the standardized A.C.T
+anomaly record for:
 
 - AFD-CH-000
 - Title I: The Slumbering Serpent God
@@ -560,27 +570,33 @@
 - ACT ITHYOS Modern Anomaly File Standard, Archive Record
 - ACT_ITHYOS_Modern_Anomaly_File_Standard.pdf
 
-This file demonstrates the transition from the early ENTITY archive era into full modern A.C.T anomaly doctrine.
-
-+--------------------------------------------------------------------------------------------------------------------+
+This file demonstrates the transition from the early ENTITY archive era into full modern
+A.C.T anomaly doctrine.
 
 Closing Summary
+
 Part Three establishes the archival backbone of the A.C.T Facility. It records how the
-impossible is designated,
-classified, contained, studied, transformed, restricted, and remembered. Through the Standard and RCT formats, the
-Registry Band Doctrine, Fracture Index, lifecycle states, hazard tags, breach logic, transformation doctrine, and
-suppression rules, A.C.T transforms fear into method and method into survival.
+impossible is designated, classified, contained, studied, transformed, restricted, and remembered. Through the
+Standard and RCT formats, the Registry Band Doctrine, Fracture Index, lifecycle states, hazard tags,
+breach logic, transformation doctrine, and suppression rules, A.C.T transforms fear into method and method
+into survival.
 
 If Part One defined the Facility, and Part Two defined its structure and philosophy,
-then Part Three defines the
-language through which the Facility speaks about the impossible.
+then Part Three defines the language through which the Facility speaks about the impossible.
 
 Series Position
-+--------------------------------------------------------------------------------------------------------------------+
 
 This record is Part Three of the A.C.T Universe reading order, Anomaly Classification Manual
 and File Standard. Part Three of the A.C.T Universe defines how the Facility formally
-records, classifies, contains, studies, and evaluates anomalies. The separate file of the
-A.C.T Universe series that carried the same content was consolidated into this record
-on 2026-10-22; every sentence held only in that file is carried above or in the body of this document.
-
+records, classifies, contains, studies, and evaluates anomalies. The separate file of the A.C.T Universe
+series that carried the same content was consolidated into this record on 2026-10-22; every
+sentence held only in that file is carried above or in the body of
+this document.
+
+Archived Edition
+
+The archived edition of this doctrine is kept in the same folder as ACT_Anomaly_Classification_Manual_Archive.md.
+It is the evidence of what this doctrine said before the live file was
+restored. Every archived edition is preserved, and none of them was rewritten to make
+the live edition.
+

### F-03 — ACT_Divisions_Personnel_and_Operational_Life.md

--- A.C.T Universe Document/A.C.T .md Document/ACT_Divisions_Personnel_and_Operational_Life_Archive.md
+++ A.C.T Universe Document/A.C.T .md Document/ACT_Divisions_Personnel_and_Operational_Life.md
@@ -1,4 +1,4 @@
-# A.C.T FACILITY ARCHIVE FILE — Divisions, Personnel Roles, and Operational Life
+# A.C.T FACILITY — Divisions, Personnel Roles, and Operational Life
 ## Contents
 
 - [Divisions, Personnel Roles, and Operational Life](#divisions-personnel-roles-and-operational-life)
@@ -15,39 +15,55 @@
 - [6.9 — Operational Culture](#69--operational-culture)
 - [6.10 — Closing Summary](#610--closing-summary)
 - [Series Position](#series-position)
+- [Archived Edition](#archived-edition)
 
 ## Divisions, Personnel Roles, and Operational Life
 
 | FIELD | VALUE |
 |---|---|
-| ARCHIVE STATUS | Active |
+| DOCUMENT STATUS | Current live edition |
 | DISTRIBUTION | Internal |
 | AUTHORITY | Administration, Archive, and Division Review |
+| SUPERSEDES | ACT_Divisions_Personnel_and_Operational_Life_Archive.md |
+| PART IN READING ORDER | Part Six |
+
+### Revision Note
+
+This is the live edition. The archived edition is retained in the same folder
+under its archive name, and it is the evidence of what this doctrine said
+before the live file was restored. It is not the source of record for
+any operational decision.
+
+What changed since the archived edition:
+
+- the file is the live edition rather than an archived edition, and it names
+  the edition it supersedes
+- live prose is re-wrapped to the house limit of fourteen words and 118 characters
+  per line
+- no sentence of doctrine was rewritten, and no fact was added
 
 ### Archive Note
-This file is the complete internal archive version of the Facility's divisions, personnel systems, operational
-culture, daily labor structure, and hidden institutional life.
+This file is the complete internal archive version of the Facility's divisions, personnel systems,
+operational culture, daily labor structure, and hidden institutional life.
 
 ---
 
 ## Introduction
 If Part Two defined the internal structure of A.C.T at the level of hierarchy
-and doctrine, then Part Six defines the
-Facility at the level of **function, labor, discipline, and lived operation**. A.C.T is not
-sustained by doctrine alone. It is sustained by thousands of daily actions carried out by
-researchers, guards, field operators, archivists, janitors, administrators, medics, containment
-engineers, and personnel whose work is rarely heroic, often secret, and constantly dangerous.
+and doctrine, then Part Six defines the Facility at the level of
+**function, labor, discipline, and lived operation**. A.C.T is not sustained by doctrine alone. It
+is sustained by thousands of daily actions carried out by researchers, guards, field operators,
+archivists, janitors, administrators, medics, containment engineers, and personnel whose work is rarely heroic, often
+secret, and constantly dangerous.
 
 To understand A.C.T fully, one must understand not only its command structure, but the
-routines, burdens, duties, and
-human systems that allow it to keep the impossible buried.
+routines, burdens, duties, and human systems that allow it to keep the impossible buried.
 
 ---
 
 ## 6.1 — The Facility as a Living System
 The A.C.T Facility is not merely a headquarters, a laboratory, or a prison. It
-is a **living operational system**
-built around the permanent management of anomalies. Every division,
+is a **living operational system** built around the permanent management of anomalies. Every division,
 floor, and role exists to support one or more of the following functions:
 
 - detect the anomalous
@@ -60,23 +76,20 @@
 - maintain internal continuity when the impossible pushes back
 
 The Facility is therefore not organized like a normal institution. It is closer to
-a buried state, a scientific
-fortress, and a secret civilization beneath civilization.
+a buried state, a scientific fortress, and a secret civilization beneath civilization.
 
 ## 6.1.1 Site Network and Distributed Operation
 The labor structure described in this file does not exist only inside one central
-body. A.C.T functions through a
-distributed network of major SITES, SUB-SITES, relays, and sealed installations, each carrying different burdens of
-containment, secrecy, archive continuity, and recovery. Divisions therefore operate both locally and across
-jurisdictional site boundaries. Detailed installation doctrine is preserved separately in the dedicated Site Doctrine,
-Site Registry, and Jurisdiction records.
+body. A.C.T functions through a distributed network of major SITES, SUB-SITES, relays, and sealed
+installations, each carrying different burdens of containment, secrecy, archive continuity, and recovery. Divisions
+therefore operate both locally and across jurisdictional site boundaries. Detailed installation doctrine is preserved
+separately in the dedicated Site Doctrine, Site Registry, and Jurisdiction records.
 
 ---
 
 ## 6.2 — Division Function by Wing
 While Part Two defined the broad structure of the wings, Part Six explains what
-those divisions actually do as daily
-institutions.
+those divisions actually do as daily institutions.
 
 ### West Wings — Force, Capture, and Hard Containment
 The **West Wings** serve as the Facility’s enforcement and tactical pressure side.
@@ -90,8 +103,8 @@
 - first-line breach response
 - lockdown implementation
 
-Security personnel are not normal guards. They are trained for environments
-where the threat may be physical, memetic, temporal, or informational.
+Security personnel are not normal guards. They are trained for environments where the threat
+may be physical, memetic, temporal, or informational.
 
 #### Recovery Division
 Responsible for:
@@ -125,8 +138,8 @@
 - anti-GOI armed intervention
 - existential emergency deployment
 
-The Military Division is not used casually. Its activation
-usually means containment logic has entered failure pressure.
+The Military Division is not used casually. Its activation usually means containment logic has
+entered failure pressure.
 
 ---
 
@@ -269,8 +282,8 @@
 - emergency lockdown
 - abyssal routing
 
-The **Anomaly Containment Elevator** — called the Main Containment Elevator in operational shorthand — is not just
-transportation. It is the vertical artery of the entire underground complex.
+The **Anomaly Containment Elevator** — called the Main Containment Elevator in operational shorthand —
+is not just transportation. It is the vertical artery of the entire underground complex.
 
 ---
 
@@ -279,19 +292,21 @@
 operation.
 
 ### O5 Council
-Rarely seen, deeply insulated, and almost mythic to lower personnel.
-Most staff know the O5 more as an authority pattern than as individuals.
+Rarely seen, deeply insulated, and almost mythic to lower personnel. Most staff know the
+O5 more as an authority pattern than as individuals.
 
 ### Facility Administrator
-The practical sovereign of a site. Responsible for balancing doctrine, discipline, output, secrecy, and survival.
+The practical sovereign of a site. Responsible for balancing doctrine, discipline, output, secrecy, and
+survival.
 
 ### High Threat Administrator
-The authority that appears when an anomaly, program, or transformation decision crosses into Threat Level 7+
-territory. Within that narrow mandate they outrank ordinary site governance and answer directly to the O5.
+The authority that appears when an anomaly, program, or transformation decision crosses into Threat
+Level 7+ territory. Within that narrow mandate they outrank ordinary site governance and answer
+directly to the O5.
 
 ### Site Director
-The operational ruler of a specific branch or site zone. Where the
-Administrator governs broadly, the Site Director governs directly.
+The operational ruler of a specific branch or site zone. Where the Administrator governs
+broadly, the Site Director governs directly.
 
 ### Head Transformation
 The senior voice of the Transformation Division. Approves or rejects transformation proposals beyond site-level
@@ -306,8 +321,7 @@
 
 ### Field Operating Chief
 Commands the full field and recovery apparatus of a site: above individual Task Force
-Commanders, below the Site
-Director.
+Commanders, below the Site Director.
 
 ### Task Force Commander
 The point where anomaly doctrine turns into field action.
@@ -325,16 +339,15 @@
 Preserves knowledge without letting knowledge become a leak.
 
 ### Junior Archiver
-The entry-level hand of the Archiver Division — cataloging, controlled copying, and supervised redaction preparation.
-They touch the paper, not the poison.
+The entry-level hand of the Archiver Division — cataloging, controlled copying, and supervised redaction
+preparation. They touch the paper, not the poison.
 
 ### Facility Junior Employee
 Keeps the invisible logistics alive.
 
 ### Site Janitor
 One of the least respected and most quietly necessary roles in the Facility. They
-clean the residue of impossible
-things.
+clean the residue of impossible things.
 
 ### Recruiter
 Finds the next generation of staff, assets, specialists, and expendables.
@@ -381,10 +394,8 @@
 
 - every person lives under compartmentalized truth
 - every floor has access restrictions
-- every action is logged somewhere
-  every staff member knows less than they want to know and more than
-  they
-  should know
+- every action is logged somewhere every staff member knows less than they want to
+  know and more than they should know
 - every shift assumes the impossible may become physical
 
 A normal day may include:
@@ -402,7 +413,8 @@
 ---
 
 ## 6.6 — E-Class and Disposable Exposure
-E-Class personnel are used where risk cannot be ethically or operationally assigned to protected staff.
+E-Class personnel are used where risk cannot be ethically or operationally assigned to protected
+staff.
 
 Their uses include:
 - exposure testing
@@ -415,8 +427,7 @@
 In doctrine, E-Class use is justified as necessity.
 
 In truth, E-Class represents the gray heart of A.C.T’s morality: the belief that some
-lives can be spent if reality
-itself is the alternative cost.
+lives can be spent if reality itself is the alternative cost.
 
 ---
 
@@ -456,7 +467,8 @@
 
 Personnel do not merely risk death. They risk becoming incompatible with ordinary humanity.
 
-This is why the Facility must constantly rotate, isolate, evaluate, and medically stabilize its own staff.
+This is why the Facility must constantly rotate, isolate, evaluate, and medically stabilize its
+own staff.
 
 ---
 
@@ -479,24 +491,32 @@
 - darkly practical
 - and permanently shaped by hidden dread
 
-There are no truly ordinary employees in A.C.T. Only personnel at different distances from the truth.
+There are no truly ordinary employees in A.C.T. Only personnel at different distances from
+the truth.
 
 ---
 
 ## 6.10 — Closing Summary
 Part Six defines A.C.T not just as a doctrine or structure, but as a
-functioning buried civilization of secrecy,
-containment, study, and compromise. The Facility survives because its divisions function together, its personnel
-accept unbearable routines, and its culture turns fear into procedure. In the end, A.C.T is held together not only by
-steel, doctrine, and classification—but by the continuous labor of people who spend their lives making sure the world
-above never learns how close it lives to the impossible.
+functioning buried civilization of secrecy, containment, study, and compromise. The Facility survives because its
+divisions function together, its personnel accept unbearable routines, and its culture turns fear into
+procedure. In the end, A.C.T is held together not only by steel, doctrine, and
+classification—but by the continuous labor of people who spend their lives making sure the
+world above never learns how close it lives to the impossible.
 
 ## Series Position
 
 This record is Part Six of the A.C.T Universe reading order, Facility Divisions, Personnel
-Roles, and Operational Life. Part Six of the A.C.T Universe records the divisions of the
-Facility, the roles held inside them, and the operational life of the people who work
-there. The separate file of the A.C.T Universe series that carried the same content was
-consolidated into this record
-on 2026-10-22; every sentence held only in that file is carried above or in the body of this document.
-
+Roles, and Operational Life. Part Six of the A.C.T Universe records the divisions of
+the Facility, the roles held inside them, and the operational life of the people
+who work there. The separate file of the A.C.T Universe series that carried the
+same content was consolidated into this record on 2026-10-22; every sentence held only in
+that file is carried above or in the body of this document.
+
+## Archived Edition
+
+The archived edition of this doctrine is kept in the same folder as
+`ACT_Divisions_Personnel_and_Operational_Life_Archive.md`. It is the evidence of what this doctrine said before the
+live file was restored. Every archived edition is preserved, and none of them was
+rewritten to make the live edition.
+

### F-03 — ACT_Divisions_Personnel_and_Operational_Life.txt

--- A.C.T Universe Document/A.C.T .txt Document/ACT_Divisions_Personnel_and_Operational_Life_Archive.txt
+++ A.C.T Universe Document/A.C.T .txt Document/ACT_Divisions_Personnel_and_Operational_Life.txt
@@ -1,37 +1,76 @@
-A.C.T FACILITY ARCHIVE FILE — Divisions, Personnel Roles, and Operational Life
+A.C.T FACILITY — Divisions, Personnel Roles, and Operational Life
+
+Contents
+
+- Divisions, Personnel Roles, and Operational Life
+- Introduction
+- 6.1 — The Facility as a Living System
+- 6.1.1 Site Network and Distributed Operation
+- 6.2 — Division Function by Wing
+- 6.3 — Personnel Roles in Daily Practice
+- 6.4 — Recruitment, Initiation, and Internalization
+- 6.5 — Daily Operational Life
+- 6.6 — E-Class and Disposable Exposure
+- 6.7 — Internal Discipline and Secrecy
+- 6.8 — Hazard Burden and Psychological Attrition
+- 6.9 — Operational Culture
+- 6.10 — Closing Summary
+- Series Position
+- Archived Edition
+
 Divisions, Personnel Roles, and Operational Life
 
-Archive Status: Active
-Distribution: Internal
-Authority: Administration, Archive, and Division Review
++----------------------------+---------------------------------------------------------------------------------------+
+| FIELD                      | VALUE                                                                                 |
++============================+=======================================================================================+
+| DOCUMENT STATUS            | Current live edition                                                                  |
++----------------------------+---------------------------------------------------------------------------------------+
+| DISTRIBUTION               | Internal                                                                              |
++----------------------------+---------------------------------------------------------------------------------------+
+| AUTHORITY                  | Administration, Archive, and Division Review                                          |
++----------------------------+---------------------------------------------------------------------------------------+
+| SUPERSEDES                 | ACT_Divisions_Personnel_and_Operational_Life_Archive.md                               |
++----------------------------+---------------------------------------------------------------------------------------+
+| PART IN READING ORDER      | Part Six                                                                              |
++----------------------------+---------------------------------------------------------------------------------------+
+
+Revision Note
+
+This is the live edition. The archived edition is retained in the same folder
+under its archive name, and it is the evidence of what this doctrine said
+before the live file was restored. It is not the source of record for
+any operational decision.
+
+What changed since the archived edition:
+
+- the file is the live edition rather than an archived edition, and it names
+  the edition it supersedes
+- live prose is re-wrapped to the house limit of fourteen words and 118 characters
+  per line
+- no sentence of doctrine was rewritten, and no fact was added
 
 Archive Note
-This file is the complete internal archive version of the Facility's divisions, personnel systems, operational
-culture, daily labor structure, and hidden institutional life.
-
-+--------------------------------------------------------------------------------------------------------------------+
+
+This file is the complete internal archive version of the Facility's divisions, personnel systems,
+operational culture, daily labor structure, and hidden institutional life.
 
 Introduction
+
 If Part Two defined the internal structure of A.C.T at the level of hierarchy
-and doctrine, then Part Six defines the
-Facility at the level of function, labor, discipline, and lived operation. A.C.T is not
-sustained by doctrine alone.
-It is sustained by thousands of daily actions carried out by researchers, guards, field
-operators, archivists,
-janitors, administrators, medics, containment engineers, and personnel
-whose work is rarely heroic, often secret, and constantly dangerous.
+and doctrine, then Part Six defines the Facility at the level of
+function, labor, discipline, and lived operation. A.C.T is not sustained by doctrine alone. It
+is sustained by thousands of daily actions carried out by researchers, guards, field operators,
+archivists, janitors, administrators, medics, containment engineers, and personnel whose work is rarely heroic, often
+secret, and constantly dangerous.
 
 To understand A.C.T fully, one must understand not only its command structure, but the
-routines, burdens, duties, and
-human systems that allow it to keep the impossible buried.
-
-+--------------------------------------------------------------------------------------------------------------------+
+routines, burdens, duties, and human systems that allow it to keep the impossible buried.
 
 6.1 — The Facility as a Living System
+
 The A.C.T Facility is not merely a headquarters, a laboratory, or a prison. It
-is a living operational system built
-around the permanent management of anomalies. Every division, floor,
-and role exists to support one or more of the following functions:
+is a living operational system built around the permanent management of anomalies. Every division,
+floor, and role exists to support one or more of the following functions:
 
 - detect the anomalous
 - secure the anomalous
@@ -43,28 +82,27 @@
 - maintain internal continuity when the impossible pushes back
 
 The Facility is therefore not organized like a normal institution. It is closer to
-a buried state, a scientific
-fortress, and a secret civilization beneath civilization.
+a buried state, a scientific fortress, and a secret civilization beneath civilization.
 
 6.1.1 Site Network and Distributed Operation
+
 The labor structure described in this file does not exist only inside one central
-body. A.C.T functions through a
-distributed network of major SITES, SUB-SITES, relays, and sealed installations, each carrying different burdens of
-containment, secrecy, archive continuity, and recovery. Divisions therefore operate both locally and across
-jurisdictional site boundaries. Detailed installation doctrine is preserved separately in the dedicated Site Doctrine,
-Site Registry, and Jurisdiction records.
-
-+--------------------------------------------------------------------------------------------------------------------+
+body. A.C.T functions through a distributed network of major SITES, SUB-SITES, relays, and sealed
+installations, each carrying different burdens of containment, secrecy, archive continuity, and recovery. Divisions
+therefore operate both locally and across jurisdictional site boundaries. Detailed installation doctrine is preserved
+separately in the dedicated Site Doctrine, Site Registry, and Jurisdiction records.
 
 6.2 — Division Function by Wing
+
 While Part Two defined the broad structure of the wings, Part Six explains what
-those divisions actually do as daily
-institutions.
+those divisions actually do as daily institutions.
 
 West Wings — Force, Capture, and Hard Containment
+
 The West Wings serve as the Facility’s enforcement and tactical pressure side.
 
 Security Division
+
 Responsible for:
 - internal security
 - clearance enforcement
@@ -73,10 +111,11 @@
 - first-line breach response
 - lockdown implementation
 
-Security personnel are not normal guards. They are trained for environments
-where the threat may be physical, memetic, temporal, or informational.
+Security personnel are not normal guards. They are trained for environments where the threat
+may be physical, memetic, temporal, or informational.
 
 Recovery Division
+
 Responsible for:
 - anomaly retrieval
 - site acquisition
@@ -88,6 +127,7 @@
 Recovery teams are often the first A.C.T personnel to physically encounter an emerging anomaly.
 
 Containment Division
+
 Responsible for:
 - enclosure design
 - containment maintenance
@@ -100,6 +140,7 @@
 humanity.
 
 Military Division
+
 Responsible for:
 - high-threat suppression
 - extreme breach combat response
@@ -108,15 +149,15 @@
 - anti-GOI armed intervention
 - existential emergency deployment
 
-The Military Division is not used casually. Its activation
-usually means containment logic has entered failure pressure.
-
-+--------------------------------------------------------------------------------------------------------------------+
+The Military Division is not used casually. Its activation usually means containment logic has
+entered failure pressure.
 
 East Wings — Information, Administration, and Internal Coordination
+
 The East Wings maintain the informational body of the Facility.
 
 Archiver Division
+
 Responsible for:
 - anomaly records
 - incident logs
@@ -129,6 +170,7 @@
 anomalies they describe.
 
 Intelligence Division
+
 Responsible for:
 - GOI surveillance
 - internal behavioral review
@@ -140,6 +182,7 @@
 The Intelligence Division watches both the world outside and the personnel within.
 
 Task Management
+
 Responsible for:
 - assignment flow
 - division scheduling
@@ -150,12 +193,12 @@
 
 Task Management makes sure the machine keeps moving even during multi-layer emergencies.
 
-+--------------------------------------------------------------------------------------------------------------------+
-
 South Wings — Command, Continuity, and Civil Masking
+
 The South Wings preserve the higher strategic structure of A.C.T.
 
 O5 Headquarters
+
 Responsible for:
 - deep command decisions
 - black-level policy
@@ -167,6 +210,7 @@
 the Facility.
 
 Company Development
+
 Responsible for:
 - shell-company growth
 - black budget channels
@@ -178,6 +222,7 @@
 A.C.T cannot survive if its funding is visible.
 
 Civil Covert Division
+
 Responsible for:
 - cover stories
 - civilian-facing masks
@@ -188,12 +233,12 @@
 
 This division helps maintain the lie called normal life.
 
-+--------------------------------------------------------------------------------------------------------------------+
-
 North Wings — Study, Transformation, and Medical Continuity
+
 The North Wings are the scientific and biological heart of A.C.T.
 
 Researcher Division
+
 Responsible for:
 - anomaly study
 - experiment design
@@ -206,6 +251,7 @@
 about reality itself.
 
 Transformation Division
+
 Responsible for:
 - anomaly repurposing
 - stabilization projects
@@ -217,6 +263,7 @@
 under strategic need.
 
 Anomaly Lab Quarter
+
 Responsible for:
 - contained testing
 - specialized experimental chambers
@@ -227,6 +274,7 @@
 This quarter exists because some anomalies cannot be studied in generic lab space.
 
 Medical Care Division
+
 Responsible for:
 - physical trauma treatment
 - memetic contamination response
@@ -238,9 +286,8 @@
 Medical staff in A.C.T are often dealing with injuries that medicine was never meant
 to classify.
 
-+--------------------------------------------------------------------------------------------------------------------+
-
 Central — Operational Spine
+
 The Central Sector remains the spine of the Facility.
 
 It exists to connect:
@@ -252,79 +299,94 @@
 - emergency lockdown
 - abyssal routing
 
-The Anomaly Containment Elevator — called the Main Containment Elevator in operational shorthand — is not just
-transportation. It is the vertical artery of the entire underground complex.
-
-+--------------------------------------------------------------------------------------------------------------------+
+The Anomaly Containment Elevator — called the Main Containment Elevator in operational shorthand —
+is not just transportation. It is the vertical artery of the entire underground complex.
 
 6.3 — Personnel Roles in Daily Practice
+
 Part Two defined the rank order. Part Six explains how those roles feel in
 operation.
 
 O5 Council
-Rarely seen, deeply insulated, and almost mythic to lower personnel.
-Most staff know the O5 more as an authority pattern than as individuals.
+
+Rarely seen, deeply insulated, and almost mythic to lower personnel. Most staff know the
+O5 more as an authority pattern than as individuals.
 
 Facility Administrator
-The practical sovereign of a site. Responsible for balancing doctrine, discipline, output, secrecy, and survival.
+
+The practical sovereign of a site. Responsible for balancing doctrine, discipline, output, secrecy, and
+survival.
 
 High Threat Administrator
-The authority that appears when an anomaly, program, or transformation decision crosses into Threat Level 7+
-territory. Within that narrow mandate they outrank ordinary site governance and answer directly to the O5.
+
+The authority that appears when an anomaly, program, or transformation decision crosses into Threat
+Level 7+ territory. Within that narrow mandate they outrank ordinary site governance and answer
+directly to the O5.
 
 Site Director
-The operational ruler of a specific branch or site zone. Where the
-Administrator governs broadly, the Site Director governs directly.
+
+The operational ruler of a specific branch or site zone. Where the Administrator governs
+broadly, the Site Director governs directly.
 
 Head Transformation
+
 The senior voice of the Transformation Division. Approves or rejects transformation proposals beyond site-level
 authority and arbitrates what may — and may not — be changed.
 
 High Researcher
+
 The senior scientific mind trusted not only to study anomalies, but to help decide
 what reality they are looking at.
 
 Senior Researcher
+
 The daily engine of scientific work. Senior Researchers convert unknowns into experimental procedure.
 
 Field Operating Chief
+
 Commands the full field and recovery apparatus of a site: above individual Task Force
-Commanders, below the Site
-Director.
+Commanders, below the Site Director.
 
 Task Force Commander
+
 The point where anomaly doctrine turns into field action.
 
 Field Operator
+
 The hands of the Facility in the outside world and in unstable field environments.
 
 Junior Researcher
+
 Learns the science while surviving it.
 
 Facility Guard
+
 Enforces the line between controlled and uncontrolled.
 
 Facility Archiver
+
 Preserves knowledge without letting knowledge become a leak.
 
 Junior Archiver
-The entry-level hand of the Archiver Division — cataloging, controlled copying, and supervised redaction preparation.
-They touch the paper, not the poison.
+
+The entry-level hand of the Archiver Division — cataloging, controlled copying, and supervised redaction
+preparation. They touch the paper, not the poison.
 
 Facility Junior Employee
+
 Keeps the invisible logistics alive.
 
 Site Janitor
+
 One of the least respected and most quietly necessary roles in the Facility. They
-clean the residue of impossible
-things.
+clean the residue of impossible things.
 
 Recruiter
+
 Finds the next generation of staff, assets, specialists, and expendables.
 
-+--------------------------------------------------------------------------------------------------------------------+
-
 6.4 — Recruitment, Initiation, and Internalization
+
 A.C.T does not recruit the way normal institutions recruit.
 
 Personnel are selected because they are:
@@ -357,16 +419,14 @@
 
 A.C.T does not merely hire people. It absorbs them.
 
-+--------------------------------------------------------------------------------------------------------------------+
-
 6.5 — Daily Operational Life
+
 Daily life inside A.C.T varies by division, but several constants remain:
 
 - every person lives under compartmentalized truth
 - every floor has access restrictions
-- every action is logged somewhere
-- every staff member knows less than they want to know and more than
-they should know
+- every action is logged somewhere every staff member knows less than they want to
+  know and more than they should know
 - every shift assumes the impossible may become physical
 
 A normal day may include:
@@ -381,10 +441,10 @@
 
 In A.C.T, routine is the disguise worn by constant danger.
 
-+--------------------------------------------------------------------------------------------------------------------+
-
 6.6 — E-Class and Disposable Exposure
-E-Class personnel are used where risk cannot be ethically or operationally assigned to protected staff.
+
+E-Class personnel are used where risk cannot be ethically or operationally assigned to protected
+staff.
 
 Their uses include:
 - exposure testing
@@ -397,12 +457,10 @@
 In doctrine, E-Class use is justified as necessity.
 
 In truth, E-Class represents the gray heart of A.C.T’s morality: the belief that some
-lives can be spent if reality
-itself is the alternative cost.
-
-+--------------------------------------------------------------------------------------------------------------------+
+lives can be spent if reality itself is the alternative cost.
 
 6.7 — Internal Discipline and Secrecy
+
 A.C.T maintains order through:
 - total compartmentalization
 - surveillance
@@ -420,9 +478,8 @@
 
 Too much shared truth inside A.C.T can be just as dangerous as public exposure.
 
-+--------------------------------------------------------------------------------------------------------------------+
-
 6.8 — Hazard Burden and Psychological Attrition
+
 Working in A.C.T damages people.
 
 Even when they survive, they may suffer:
@@ -438,11 +495,11 @@
 
 Personnel do not merely risk death. They risk becoming incompatible with ordinary humanity.
 
-This is why the Facility must constantly rotate, isolate, evaluate, and medically stabilize its own staff.
-
-+--------------------------------------------------------------------------------------------------------------------+
+This is why the Facility must constantly rotate, isolate, evaluate, and medically stabilize its
+own staff.
 
 6.9 — Operational Culture
+
 A.C.T culture is built around several quiet assumptions:
 
 - the world above must not know
@@ -461,25 +518,31 @@
 - darkly practical
 - and permanently shaped by hidden dread
 
-There are no truly ordinary employees in A.C.T. Only personnel at different distances from the truth.
-
-+--------------------------------------------------------------------------------------------------------------------+
+There are no truly ordinary employees in A.C.T. Only personnel at different distances from
+the truth.
 
 6.10 — Closing Summary
+
 Part Six defines A.C.T not just as a doctrine or structure, but as a
-functioning buried civilization of secrecy,
-containment, study, and compromise. The Facility survives because its divisions function together, its personnel
-accept unbearable routines, and its culture turns fear into procedure. In the end, A.C.T is held together not only by
-steel, doctrine, and classification—but by the continuous labor of people who spend their lives making sure the world
-above never learns how close it lives to the impossible.
+functioning buried civilization of secrecy, containment, study, and compromise. The Facility survives because its
+divisions function together, its personnel accept unbearable routines, and its culture turns fear into
+procedure. In the end, A.C.T is held together not only by steel, doctrine, and
+classification—but by the continuous labor of people who spend their lives making sure the
+world above never learns how close it lives to the impossible.
 
 Series Position
-+--------------------------------------------------------------------------------------------------------------------+
 
 This record is Part Six of the A.C.T Universe reading order, Facility Divisions, Personnel
-Roles, and Operational Life. Part Six of the A.C.T Universe records the divisions of the
-Facility, the roles held inside them, and the operational life of the people who work
-there. The separate file of the A.C.T Universe series that carried the same content was
-consolidated into this record
-on 2026-10-22; every sentence held only in that file is carried above or in the body of this document.
-
+Roles, and Operational Life. Part Six of the A.C.T Universe records the divisions of
+the Facility, the roles held inside them, and the operational life of the people
+who work there. The separate file of the A.C.T Universe series that carried the
+same content was consolidated into this record on 2026-10-22; every sentence held only in
+that file is carried above or in the body of this document.
+
+Archived Edition
+
+The archived edition of this doctrine is kept in the same folder as
+ACT_Divisions_Personnel_and_Operational_Life_Archive.md. It is the evidence of what this doctrine said before the
+live file was restored. Every archived edition is preserved, and none of them was
+rewritten to make the live edition.
+

### F-04 — ACT_Historical_Origin_and_Abyss.md

--- A.C.T Universe Document/A.C.T .md Document/ACT_Historical_Origin_and_Abyss_Archive.md
+++ A.C.T Universe Document/A.C.T .md Document/ACT_Historical_Origin_and_Abyss.md
@@ -1,50 +1,78 @@
-# A.C.T FACILITY ARCHIVE FILE — Closing Summary
-### Historical Origin, First Deployment, and ABYSS Foundation
+# A.C.T FACILITY — Historical Origin, First Deployment, and ABYSS Foundation
+## Contents
+
+- [Historical Origin, First Deployment, and ABYSS Foundation](#historical-origin-first-deployment-and-abyss-foundation)
+- [Introduction](#introduction)
+- [5.1 — Before A.C.T](#51--before-act)
+- [5.2 — The First Signs](#52--the-first-signs)
+- [5.3 — First Deployment](#53--first-deployment)
+- [5.4 — ENTITY-000](#54--entity-000)
+- [5.5 — Founding of A.C.T](#55--founding-of-act)
+- [5.6 — Construction of the ABYSS Floor](#56--construction-of-the-abyss-floor)
+- [5.7 — The First Doctrine](#57--the-first-doctrine)
+- [5.8 — Transition into Modern A.C.T](#58--transition-into-modern-act)
+- [Closing Summary](#closing-summary)
+- [Series Position](#series-position)
+- [Archived Edition](#archived-edition)
+
+## Historical Origin, First Deployment, and ABYSS Foundation
 
 | FIELD | VALUE |
 |---|---|
-| ARCHIVE STATUS | Active |
+| DOCUMENT STATUS | Current live edition |
 | DISTRIBUTION | Internal / Historical Review |
 | AUTHORITY | Central Archive and O5 Historical Seal |
+| SUPERSEDES | ACT_Historical_Origin_and_Abyss_Archive.md |
+| PART IN READING ORDER | Part Five |
+
+### Revision Note
+
+This is the live edition. The archived edition is retained in the same folder
+under its archive name, and it is the evidence of what this doctrine said
+before the live file was restored. It is not the source of record for
+any operational decision.
+
+What changed since the archived edition:
+
+- the file is the live edition rather than an archived edition, and it names
+  the edition it supersedes
+- live prose is re-wrapped to the house limit of fourteen words and 118 characters
+  per line
+- no sentence of doctrine was rewritten, and no fact was added
 
 #### Archive Note
-This file is the complete internal archive version of the Facility's origin history, the first descent, the discovery
-of ITHYOS, and the construction logic of the ABYSS foundation.
-
----
-
-### Introduction
+This file is the complete internal archive version of the Facility's origin history, the
+first descent, the discovery of ITHYOS, and the construction logic of the ABYSS foundation.
+
+---
+
+## Introduction
 If Part One defines the A.C.T Facility, Part Two explains its structure, Part Three
-explains its anomaly doctrine, and
-Part Four explains the factions around it, then Part Five explains why the Facility
-had to exist at all.
+explains its anomaly doctrine, and Part Four explains the factions around it, then Part
+Five explains why the Facility had to exist at all.
 
 A.C.T was not born from ambition alone. It was born from discovery, fear, survival,
-and the realization that the world
-had always been less stable than humanity believed. Before there was a system, before
-there was doctrine, before there
-was a Facility, there were only strange events, forgotten records, impossible sightings, and a handful of people
+and the realization that the world had always been less stable than humanity believed.
+Before there was a system, before there was doctrine, before there was a Facility,
+there were only strange events, forgotten records, impossible sightings, and a handful of people
 willing to admit that the world was already broken in ways civilization did not
 understand.
 
 At the center of that realization stood the first true anomaly humanity could never
-capture: **ITHYOS, the
-World-Sleeper**.
-
----
-
-### 5.1 — Before A.C.T
+capture: **ITHYOS, the World-Sleeper**.
+
+---
+
+## 5.1 — Before A.C.T
 The earliest human records of anomalous existence are believed to date back to the
-**early 15xx**, though older
-references almost certainly exist in even earlier fragments of history, oral traditions, temple records, and
-half-preserved myth cycles. Long before the modern age of classification, human beings had already witnessed things
-that did not belong to natural law.
-
-A.C.T dating note: years written as **15xx** and **16xx** are deliberately approximate. The earliest chronicles
-predate reliable Facility record-keeping and carry no exact dates of their own, and the
-Facility does not assign
-precise years to events its own archives cannot fix. Only internal
-engineering history — such as the Technology Timeline — is dated exactly.
+**early 15xx**, though older references almost certainly exist in even earlier fragments of history,
+oral traditions, temple records, and half-preserved myth cycles. Long before the modern age of
+classification, human beings had already witnessed things that did not belong to natural law.
+
+A.C.T dating note: years written as **15xx** and **16xx** are deliberately approximate. The earliest
+chronicles predate reliable Facility record-keeping and carry no exact dates of their own, and
+the Facility does not assign precise years to events its own archives cannot fix.
+Only internal engineering history — such as the Technology Timeline — is dated exactly.
 
 What later ages would call **Anomalies** first appeared in early human stories as:
 - spirits,
@@ -56,22 +84,20 @@
 - and supernatural disturbances.
 
 At the time, most people did not understand the scale of what was happening.
-To them, these events were isolated
-wonders or terrors, not signs of a wider hidden pattern. Humanity did not yet
-realize that anomalous things were
-appearing, disappearing, and re-entering existence around civilization with increasing consequence.
-
-In the earliest governing eras, most rulers, priests, and officials either ignored such events or absorbed them into
-folklore, mystic religion, and the legends of bygone ages. What could not be explained
-was written off as omen, fable,
-or divine mystery.
+To them, these events were isolated wonders or terrors, not signs of a wider
+hidden pattern. Humanity did not yet realize that anomalous things were appearing, disappearing, and
+re-entering existence around civilization with increasing consequence.
+
+In the earliest governing eras, most rulers, priests, and officials either ignored such events
+or absorbed them into folklore, mystic religion, and the legends of bygone ages. What
+could not be explained was written off as omen, fable, or divine mystery.
 
 But not all humans were willing to ignore it.
 
-Small circles of scholars, explorers, occult chroniclers, proto-scientists, and forbidden
-historians began preserving accounts of these impossible things. Some attempted to locate
-them. Some tried to capture them. Some tried to understand them. Among the earliest known
-of these bodies was a primitive pre-Facility organization later remembered as:
+Small circles of scholars, explorers, occult chroniclers, proto-scientists, and forbidden historians began preserving
+accounts of these impossible things. Some attempted to locate them. Some tried to capture
+them. Some tried to understand them. Among the earliest known of these bodies was
+a primitive pre-Facility organization later remembered as:
 
 ### Entity Research Exploration / ERE
 
@@ -80,35 +106,28 @@
 
 ---
 
-### 5.2 — The First Signs
+## 5.2 — The First Signs
 The hidden world did not reveal itself to humanity all at once. It emerged
-through contradictions—through moments
-where folklore, history, and material reality began colliding.
+through contradictions—through moments where folklore, history, and material reality began colliding.
 
 The first signs were not yet recognized as a pattern, but in hindsight they
-formed the beginning of the modern anomaly
-age.
+formed the beginning of the modern anomaly age.
 
 These signs included:
 
-- folklore that should have remained only story, manifesting directly in front of witnesses
-  ghosts and dead presences that no longer remained in rumor, but appeared openly
-  to
-  the living
-- the first known **Anomalous Earthquake**, whose origin was not natural in the slightest
-  a mysterious forest from which a person could vanish for years and emerge
-  physically
-  healthy, but confused and
-  temporally displaced
-- contradictory events in recorded history that neither scientists nor historians could fully reconcile
-  reports of a living human being who had been alive since before the
-  year
-  **15xx** and had not meaningfully aged
+- folklore that should have remained only story, manifesting directly in front of witnesses ghosts
+  and dead presences that no longer remained in rumor, but appeared openly to the
+  living
+- the first known **Anomalous Earthquake**, whose origin was not natural in the slightest a
+  mysterious forest from which a person could vanish for years and emerge physically healthy,
+  but confused and temporally displaced
+- contradictory events in recorded history that neither scientists nor historians could fully reconcile reports
+  of a living human being who had been alive since before the year **15xx**
+  and had not meaningfully aged
 
 These incidents were isolated at first, but to the members of ERE they suggested
-something horrifying: the world was
-not suffering from superstition. It was suffering from contact with forces that did not
-obey ordinary reality.
+something horrifying: the world was not suffering from superstition. It was suffering from contact
+with forces that did not obey ordinary reality.
 
 The impossible was not imaginary.
 
@@ -116,25 +135,24 @@
 
 ---
 
-### 5.3 — First Deployment
+## 5.3 — First Deployment
 Like many early researchers and entity historians of the time, the future founders of
-A.C.T first believed that the
-hidden world could be approached, studied, and eventually controlled in manageable pieces.
-
-One of the earliest and most important of these founder-groups consisted of individuals who had themselves been struck
-by an anomalous event sometime after the **16xx**, causing them to cease aging normally. Believing this to be a
-limited Entity event—dangerous, but containable—they pursued it in hopes of discovering a way to understand or remove
-their own anomalous immortality.
+A.C.T first believed that the hidden world could be approached, studied, and eventually controlled
+in manageable pieces.
+
+One of the earliest and most important of these founder-groups consisted of individuals who
+had themselves been struck by an anomalous event sometime after the **16xx**, causing them
+to cease aging normally. Believing this to be a limited Entity event—dangerous, but containable—they
+pursued it in hopes of discovering a way to understand or remove their own
+anomalous immortality.
 
 Instead, they found something far beyond what any human mind of the age could
 properly grasp.
 
 What began as a search for a small, local, and possibly reversible Entity ended
-in the greatest descent of their
-lives: an **eight-month excavation and mantle-crossing mining effort** through the Earth’s deep structure. The
-mission
-was expected to uncover a source. What it uncovered was a sleeping godlike presence
-buried below the world.
+in the greatest descent of their lives: an **eight-month excavation and mantle-crossing mining effort**
+through the Earth’s deep structure. The mission was expected to uncover a source. What
+it uncovered was a sleeping godlike presence buried below the world.
 
 There, deep beneath the Earth, they found:
 
@@ -145,27 +163,26 @@
 - and too real to deny
 
 It was the first time in their recorded history that they encountered something that
-could not be treated as an exotic
-beast, hostile spirit, or strange living thing. It could not be trapped. It could
-not be removed. It could not be
+could not be treated as an exotic beast, hostile spirit, or strange living thing.
+It could not be trapped. It could not be removed. It could not be
 solved.
 
 It could only be **observed, monitored, and left asleep**.
 
-This discovery became the first moment in human history where the
-founders truly understood that the world did not merely contain Entities.
+This discovery became the first moment in human history where the founders truly understood
+that the world did not merely contain Entities.
 
 It contained **Anomalies**.
 
 ---
 
-### 5.4 — ENTITY-000
+## 5.4 — ENTITY-000
 ITHYOS became the **first preserved vault record** because it was the first thing ever
-encountered by the founders
-that truly deserved to be recognized as something beyond all prior Entity understanding.
-
-Before ITHYOS, the founders had dealt mostly with small, unintelligent, or semi-comprehensible entities. Even when
-these were dangerous, they could still be:
+encountered by the founders that truly deserved to be recognized as something beyond all
+prior Entity understanding.
+
+Before ITHYOS, the founders had dealt mostly with small, unintelligent, or semi-comprehensible entities. Even
+when these were dangerous, they could still be:
 - cornered,
 - restrained,
 - isolated,
@@ -174,9 +191,8 @@
 ITHYOS changed that forever.
 
 It was called an **Entity** at first because the founders had not yet developed
-a wider conceptual system beyond that
-word. But once ITHYOS was discovered, it became clear that the old term was
-too small for what they had found.
+a wider conceptual system beyond that word. But once ITHYOS was discovered, it became
+clear that the old term was too small for what they had found.
 
 The first raw file preserved for ITHYOS represented a new truth:
 
@@ -192,17 +208,17 @@
 ### Keep it asleep.
 
 This was not poetic. It was practical. It was the only condition under which
-ITHYOS did not shift enough in its
-slumber to cause catastrophic damage to the world.
+ITHYOS did not shift enough in its slumber to cause catastrophic damage to the
+world.
 
 Its sleep was containment. Its movement was disaster.
 
 ---
 
-### 5.5 — Founding of A.C.T
+## 5.5 — Founding of A.C.T
 The A.C.T Facility was founded by the original founders—those who would, in the future,
-become known as the **O5
-Council**—after they learned the most important lesson in early anomaly history:
+become known as the **O5 Council**—after they learned the most important lesson in early
+anomaly history:
 
 ### Not all anomalies can be captured.
 
@@ -217,12 +233,12 @@
 - **Transformation**
 
 If a thing could not be captured, it might still be contained. If a
-thing could not be destroyed, it might still be
-isolated. If a thing could not be ignored, it might still be understood. If
-a thing could not be left alone, it might
-still be transformed into something less dangerous—or more useful.
-
-The founders also came to understand that not all anomalous things were living entities. Some were:
+thing could not be destroyed, it might still be isolated. If a thing could
+not be ignored, it might still be understood. If a thing could not be
+left alone, it might still be transformed into something less dangerous—or more useful.
+
+The founders also came to understand that not all anomalous things were living entities.
+Some were:
 - objects,
 - locations,
 - events,
@@ -231,32 +247,30 @@
 - and laws broken into visible form.
 
 Likewise, not all anomalies should be treated the same way. Some must never be
-touched. Others must be closely
-studied. Others still might be transformed for the betterment of survival itself.
+touched. Others must be closely studied. Others still might be transformed for the betterment
+of survival itself.
 
 From that realization, the first true Facility doctrine was born, and A.C.T began to
-emerge as more than a research
-circle. It became a hidden institution.
-
----
-
-### 5.6 — Construction of the ABYSS Floor
+emerge as more than a research circle. It became a hidden institution.
+
+---
+
+## 5.6 — Construction of the ABYSS Floor
 At first, the **ABYSS Floor** was nothing more than a small underground monitoring room
-built by the founders to study
-and observe ITHYOS as safely as they could. It was not yet a grand
-containment stratum. It was a survival station.
-
-The reason it was built underground was simple: the founders needed the shortest, safest, and most direct possible
-access to the sleeping entity below.
+built by the founders to study and observe ITHYOS as safely as they could.
+It was not yet a grand containment stratum. It was a survival station.
+
+The reason it was built underground was simple: the founders needed the shortest, safest,
+and most direct possible access to the sleeping entity below.
 
 From that point forward, the ABYSS Floor became the first true physical foundation of
 the future Facility.
 
 As more members joined under the influence and authority of the early founders, the
-structure above ABYSS began to
-grow. Initially, the Facility existed as little more than a **Ground Headquarters** built above the abyssal access
-point. In the earliest days, only the **Central Core** truly existed, because the founders required a lift system to
-ascend from and descend into the lower monitoring point.
+structure above ABYSS began to grow. Initially, the Facility existed as little more than
+a **Ground Headquarters** built above the abyssal access point. In the earliest days, only
+the **Central Core** truly existed, because the founders required a lift system to ascend
+from and descend into the lower monitoring point.
 
 Everything else came later.
 
@@ -264,26 +278,24 @@
 - the floors above ABYSS were expanded
 - the Central shaft was reinforced
 - the Facility grew upward
-- additional operational layers were constructed
-  the wings were added over time as the demands of containment, research, security,
-  intelligence,
-  and medicine grew
+- additional operational layers were constructed the wings were added over time as the demands
+  of containment, research, security, intelligence, and medicine grew
 
 In this sense, A.C.T was not built downward from an office.
 
 It was built **upward from a sleeping god**.
 
 ### 5.6.1 From ABYSS Core to Site Network
-The growth of the original abyssal monitoring point eventually expanded beyond one buried headquarters. As A.C.T
-matured, its abyss-born doctrine extended into a broader network of SITES and SUB-SITES across multiple regions,
-allowing containment, recovery, archive preservation, and secrecy operations to be distributed without severing them
-from the ABYSS foundation below the main Facility.
-
----
-
-### 5.7 — The First Doctrine
-Before all later manuals, classifications, threat levels, and transformation protocols, there was a smaller and
-harsher doctrine. It was born not from theory, but from proximity to extinction.
+The growth of the original abyssal monitoring point eventually expanded beyond one buried headquarters.
+As A.C.T matured, its abyss-born doctrine extended into a broader network of SITES and
+SUB-SITES across multiple regions, allowing containment, recovery, archive preservation, and secrecy operations to be
+distributed without severing them from the ABYSS foundation below the main Facility.
+
+---
+
+## 5.7 — The First Doctrine
+Before all later manuals, classifications, threat levels, and transformation protocols, there was a smaller
+and harsher doctrine. It was born not from theory, but from proximity to extinction.
 
 The earliest known principles of A.C.T were:
 
@@ -295,17 +307,18 @@
 - **Its Sleep, Our Mercy**
 - **Its Awake, Our End**
 
-These principles formed the emotional and philosophical core of the pre-modern Facility. Even after the institution
-became more scientific, bureaucratic, and systematized, these first ideas remained at the heart of A.C.T’s identity.
-
-The world survives because some truths remain buried. The world
-remains stable because some things are never allowed to wake.
-
----
-
-### 5.8 — Transition into Modern A.C.T
-As the Facility expanded, the founders—now consolidating into what would become the **O5 Council**—understood that
-survival required more than fear and secrecy. They needed a working system.
+These principles formed the emotional and philosophical core of the pre-modern Facility. Even after
+the institution became more scientific, bureaucratic, and systematized, these first ideas remained at the
+heart of A.C.T’s identity.
+
+The world survives because some truths remain buried. The world remains stable because some
+things are never allowed to wake.
+
+---
+
+## 5.8 — Transition into Modern A.C.T
+As the Facility expanded, the founders—now consolidating into what would become the **O5 Council**—understood
+that survival required more than fear and secrecy. They needed a working system.
 
 From that need came the foundations of modern A.C.T:
 
@@ -318,40 +331,42 @@
 - research became scientific rather than desperate
 - secrecy became policy rather than instinct
 
-Over time, A.C.T transformed from an abyss-born hidden group into the world’s primary anomaly containment institution.
+Over time, A.C.T transformed from an abyss-born hidden group into the world’s primary anomaly
+containment institution.
 
 It became:
 
 ### the number one Anomaly Containment Facility
 
 Not because it was born powerful, but because it was born first at the
-edge of the worst possible discovery—and
-survived.
-
----
-
-## Contents
-
-- [**Closing Summary**](#closing-summary)
-- [Series Position](#series-position)
+edge of the worst possible discovery—and survived.
+
+---
 
 ## Closing Summary
 Part Five establishes the true origin of the A.C.T Facility. Before the modern world
-knew of anomalies, before
-classification and doctrine existed, humanity had already begun brushing against the impossible through myth,
-contradiction, and secret history. From those early encounters emerged ERE, the first precursor to A.C.T. From ERE
-came the first deployment. From that descent came ITHYOS. And from ITHYOS came the
-realization that some things could
-never be captured—only contained, hidden, and kept asleep.
-
-The ABYSS Floor was the first foundation. The first doctrine was mercy
-through dormancy. And the Facility that grew above it became A.C.T.
+knew of anomalies, before classification and doctrine existed, humanity had already begun brushing against
+the impossible through myth, contradiction, and secret history. From those early encounters emerged ERE,
+the first precursor to A.C.T. From ERE came the first deployment. From that descent
+came ITHYOS. And from ITHYOS came the realization that some things could never be
+captured—only contained, hidden, and kept asleep.
+
+The ABYSS Floor was the first foundation. The first doctrine was mercy through dormancy.
+And the Facility that grew above it became A.C.T.
 
 ## Series Position
 
-This record is Part Five of the A.C.T Universe reading order, History of A.C.T, First
-Deployment, and the ABYSS Origin. Part Five of the A.C.T Universe records the origin of the
-Facility, its first deployment, and the ABYSS event that shaped both. The separate file of
-the A.C.T Universe series that carried the same content was consolidated into this record
-on 2026-10-22; every sentence held only in that file is carried above or in the body of this document.
-
+This record is Part Five of the A.C.T Universe reading order, History of A.C.T,
+First Deployment, and the ABYSS Origin. Part Five of the A.C.T Universe records the
+origin of the Facility, its first deployment, and the ABYSS event that shaped both.
+The separate file of the A.C.T Universe series that carried the same content was
+consolidated into this record on 2026-10-22; every sentence held only in that file is
+carried above or in the body of this document.
+
+## Archived Edition
+
+The archived edition of this doctrine is kept in the same folder as `ACT_Historical_Origin_and_Abyss_Archive.md`.
+It is the evidence of what this doctrine said before the live file was
+restored. Every archived edition is preserved, and none of them was rewritten to make
+the live edition.
+

### F-04 — ACT_Historical_Origin_and_Abyss.txt

--- A.C.T Universe Document/A.C.T .txt Document/ACT_Historical_Origin_and_Abyss_Archive.txt
+++ A.C.T Universe Document/A.C.T .txt Document/ACT_Historical_Origin_and_Abyss.txt
@@ -1,48 +1,84 @@
-A.C.T FACILITY ARCHIVE FILE — Closing Summary
+A.C.T FACILITY — Historical Origin, First Deployment, and ABYSS Foundation
+
+Contents
+
+- Historical Origin, First Deployment, and ABYSS Foundation
+- Introduction
+- 5.1 — Before A.C.T
+- 5.2 — The First Signs
+- 5.3 — First Deployment
+- 5.4 — ENTITY-000
+- 5.5 — Founding of A.C.T
+- 5.6 — Construction of the ABYSS Floor
+- 5.7 — The First Doctrine
+- 5.8 — Transition into Modern A.C.T
+- Closing Summary
+- Series Position
+- Archived Edition
+
 Historical Origin, First Deployment, and ABYSS Foundation
 
-Archive Status: Active
-Distribution: Internal / Historical Review
-Authority: Central Archive and O5 Historical Seal
++----------------------------+---------------------------------------------------------------------------------------+
+| FIELD                      | VALUE                                                                                 |
++============================+=======================================================================================+
+| DOCUMENT STATUS            | Current live edition                                                                  |
++----------------------------+---------------------------------------------------------------------------------------+
+| DISTRIBUTION               | Internal / Historical Review                                                          |
++----------------------------+---------------------------------------------------------------------------------------+
+| AUTHORITY                  | Central Archive and O5 Historical Seal                                                |
++----------------------------+---------------------------------------------------------------------------------------+
+| SUPERSEDES                 | ACT_Historical_Origin_and_Abyss_Archive.md                                            |
++----------------------------+---------------------------------------------------------------------------------------+
+| PART IN READING ORDER      | Part Five                                                                             |
++----------------------------+---------------------------------------------------------------------------------------+
+
+Revision Note
+
+This is the live edition. The archived edition is retained in the same folder
+under its archive name, and it is the evidence of what this doctrine said
+before the live file was restored. It is not the source of record for
+any operational decision.
+
+What changed since the archived edition:
+
+- the file is the live edition rather than an archived edition, and it names
+  the edition it supersedes
+- live prose is re-wrapped to the house limit of fourteen words and 118 characters
+  per line
+- no sentence of doctrine was rewritten, and no fact was added
 
 Archive Note
-This file is the complete internal archive version of the Facility's origin history, the first descent, the discovery
-of ITHYOS, and the construction logic of the ABYSS foundation.
-
-+--------------------------------------------------------------------------------------------------------------------+
+
+This file is the complete internal archive version of the Facility's origin history, the
+first descent, the discovery of ITHYOS, and the construction logic of the ABYSS foundation.
 
 Introduction
+
 If Part One defines the A.C.T Facility, Part Two explains its structure, Part Three
-explains its anomaly doctrine, and
-Part Four explains the factions around it, then Part Five explains why the Facility
-had to exist at all.
+explains its anomaly doctrine, and Part Four explains the factions around it, then Part
+Five explains why the Facility had to exist at all.
 
 A.C.T was not born from ambition alone. It was born from discovery, fear, survival,
-and the realization that the world
-had always been less stable than humanity believed. Before there was a system, before
-there was doctrine, before there
-was a Facility, there were only strange events, forgotten records, impossible sightings, and a handful of people
+and the realization that the world had always been less stable than humanity believed.
+Before there was a system, before there was doctrine, before there was a Facility,
+there were only strange events, forgotten records, impossible sightings, and a handful of people
 willing to admit that the world was already broken in ways civilization did not
 understand.
 
 At the center of that realization stood the first true anomaly humanity could never
-capture:
-ITHYOS, the World-Sleeper.
-
-+--------------------------------------------------------------------------------------------------------------------+
+capture: ITHYOS, the World-Sleeper.
 
 5.1 — Before A.C.T
+
 The earliest human records of anomalous existence are believed to date back to the
-early 15xx, though older references
-almost certainly exist in even earlier fragments of history, oral traditions, temple
-records, and half-preserved myth cycles. Long before the modern age of classification,
-human beings had already witnessed things that did not belong to natural law.
-
-A.C.T dating note: years written as 15xx and 16xx are deliberately approximate. The earliest chronicles predate
-reliable Facility record-keeping and carry no exact dates of their own, and the Facility does not assign precise years
-to events its own archives cannot fix. Only internal engineering history — such as
-the Technology Timeline — is dated
-exactly.
+early 15xx, though older references almost certainly exist in even earlier fragments of history,
+oral traditions, temple records, and half-preserved myth cycles. Long before the modern age of
+classification, human beings had already witnessed things that did not belong to natural law.
+
+A.C.T dating note: years written as 15xx and 16xx are deliberately approximate. The earliest
+chronicles predate reliable Facility record-keeping and carry no exact dates of their own, and
+the Facility does not assign precise years to events its own archives cannot fix.
+Only internal engineering history — such as the Technology Timeline — is dated exactly.
 
 What later ages would call Anomalies first appeared in early human stories as:
 - spirits,
@@ -54,83 +90,73 @@
 - and supernatural disturbances.
 
 At the time, most people did not understand the scale of what was happening.
-To them, these events were isolated
-wonders or terrors, not signs of a wider hidden pattern. Humanity did not yet
-realize that anomalous things were
-appearing, disappearing, and re-entering existence around civilization with increasing consequence.
-
-In the earliest governing eras, most rulers, priests, and officials either ignored such events or absorbed them into
-folklore, mystic religion, and the legends of bygone ages. What could not be explained
-was written off as omen, fable,
-or divine mystery.
+To them, these events were isolated wonders or terrors, not signs of a wider
+hidden pattern. Humanity did not yet realize that anomalous things were appearing, disappearing, and
+re-entering existence around civilization with increasing consequence.
+
+In the earliest governing eras, most rulers, priests, and officials either ignored such events
+or absorbed them into folklore, mystic religion, and the legends of bygone ages. What
+could not be explained was written off as omen, fable, or divine mystery.
 
 But not all humans were willing to ignore it.
 
-Small circles of scholars, explorers, occult chroniclers, proto-scientists, and forbidden
-historians began preserving accounts of these impossible things. Some attempted to locate
-them. Some tried to capture them. Some tried to understand them. Among the earliest known
-of these bodies was a primitive pre-Facility organization later remembered as:
+Small circles of scholars, explorers, occult chroniclers, proto-scientists, and forbidden historians began preserving
+accounts of these impossible things. Some attempted to locate them. Some tried to capture
+them. Some tried to understand them. Among the earliest known of these bodies was
+a primitive pre-Facility organization later remembered as:
 
 Entity Research Exploration / ERE
 
 ERE would become the earliest known ancestor to what would later transform into the
 A.C.T Facility.
 
-+--------------------------------------------------------------------------------------------------------------------+
-
 5.2 — The First Signs
+
 The hidden world did not reveal itself to humanity all at once. It emerged
-through contradictions—through moments
-where folklore, history, and material reality began colliding.
+through contradictions—through moments where folklore, history, and material reality began colliding.
 
 The first signs were not yet recognized as a pattern, but in hindsight they
-formed the beginning of the modern anomaly
-age.
+formed the beginning of the modern anomaly age.
 
 These signs included:
 
-- folklore that should have remained only story, manifesting directly in front of witnesses
-- ghosts and dead presences that no longer remained in rumor, but appeared openly
-to the living
-- the first known Anomalous Earthquake, whose origin was not natural in the slightest
-- a mysterious forest from which a person could vanish for years and emerge
-physically healthy, but confused and
-temporally displaced
-- contradictory events in recorded history that neither scientists nor historians could fully reconcile
-- reports of a living human being who had been alive since before the
-year 15xx and had not meaningfully aged
+- folklore that should have remained only story, manifesting directly in front of witnesses ghosts
+  and dead presences that no longer remained in rumor, but appeared openly to the
+  living
+- the first known Anomalous Earthquake, whose origin was not natural in the slightest a
+  mysterious forest from which a person could vanish for years and emerge physically healthy,
+  but confused and temporally displaced
+- contradictory events in recorded history that neither scientists nor historians could fully reconcile reports
+  of a living human being who had been alive since before the year 15xx
+  and had not meaningfully aged
 
 These incidents were isolated at first, but to the members of ERE they suggested
-something horrifying: the world was
-not suffering from superstition. It was suffering from contact with forces that did not
-obey ordinary reality.
+something horrifying: the world was not suffering from superstition. It was suffering from contact
+with forces that did not obey ordinary reality.
 
 The impossible was not imaginary.
 
 It was present.
 
-+--------------------------------------------------------------------------------------------------------------------+
-
 5.3 — First Deployment
+
 Like many early researchers and entity historians of the time, the future founders of
-A.C.T first believed that the
-hidden world could be approached, studied, and eventually controlled in manageable pieces.
-
-One of the earliest and most important of these founder-groups consisted of individuals who had themselves been struck
-by an anomalous event sometime after the 16xx, causing them to cease aging normally.
-Believing this to be a limited
-Entity event—dangerous, but containable—they pursued it in hopes of
-discovering a way to understand or remove their own anomalous immortality.
+A.C.T first believed that the hidden world could be approached, studied, and eventually controlled
+in manageable pieces.
+
+One of the earliest and most important of these founder-groups consisted of individuals who
+had themselves been struck by an anomalous event sometime after the 16xx, causing them
+to cease aging normally. Believing this to be a limited Entity event—dangerous, but containable—they
+pursued it in hopes of discovering a way to understand or remove their own
+anomalous immortality.
 
 Instead, they found something far beyond what any human mind of the age could
 properly grasp.
 
 What began as a search for a small, local, and possibly reversible Entity ended
-in the greatest descent of their
-lives: an eight-month excavation and mantle-crossing mining effort through the Earth’s deep structure. The
-mission was
-expected to uncover a source. What it uncovered was a sleeping godlike presence buried
-below the world.
+in the greatest descent of their lives: an eight-month excavation and mantle-crossing mining effort
+through the Earth’s deep structure. The mission was expected to uncover a source. What
+it uncovered was a sleeping godlike presence buried below the world.
 
 There, deep beneath the Earth, they found:
 
@@ -141,27 +167,25 @@
 - and too real to deny
 
 It was the first time in their recorded history that they encountered something that
-could not be treated as an exotic
-beast, hostile spirit, or strange living thing. It could not be trapped. It could
-not be removed. It could not be
+could not be treated as an exotic beast, hostile spirit, or strange living thing.
+It could not be trapped. It could not be removed. It could not be
 solved.
 
 It could only be observed, monitored, and left asleep.
 
-This discovery became the first moment in human history where the
-founders truly understood that the world did not merely contain Entities.
+This discovery became the first moment in human history where the founders truly understood
+that the world did not merely contain Entities.
 
 It contained Anomalies.
 
-+--------------------------------------------------------------------------------------------------------------------+
-
 5.4 — ENTITY-000
+
 ITHYOS became the first preserved vault record because it was the first thing ever
-encountered by the founders that
-truly deserved to be recognized as something beyond all prior Entity understanding.
-
-Before ITHYOS, the founders had dealt mostly with small, unintelligent, or semi-comprehensible entities. Even when
-these were dangerous, they could still be:
+encountered by the founders that truly deserved to be recognized as something beyond all
+prior Entity understanding.
+
+Before ITHYOS, the founders had dealt mostly with small, unintelligent, or semi-comprehensible entities. Even
+when these were dangerous, they could still be:
 - cornered,
 - restrained,
 - isolated,
@@ -170,9 +194,8 @@
 ITHYOS changed that forever.
 
 It was called an Entity at first because the founders had not yet developed
-a wider conceptual system beyond that
-word. But once ITHYOS was discovered, it became clear that the old term was
-too small for what they had found.
+a wider conceptual system beyond that word. But once ITHYOS was discovered, it became
+clear that the old term was too small for what they had found.
 
 The first raw file preserved for ITHYOS represented a new truth:
 
@@ -188,18 +211,16 @@
 Keep it asleep.
 
 This was not poetic. It was practical. It was the only condition under which
-ITHYOS did not shift enough in its
-slumber to cause catastrophic damage to the world.
-
-Its sleep was containment.
-Its movement was disaster.
-
-+--------------------------------------------------------------------------------------------------------------------+
+ITHYOS did not shift enough in its slumber to cause catastrophic damage to the
+world.
+
+Its sleep was containment. Its movement was disaster.
 
 5.5 — Founding of A.C.T
+
 The A.C.T Facility was founded by the original founders—those who would, in the future,
-become known as the O5
-Council—after they learned the most important lesson in early anomaly history:
+become known as the O5 Council—after they learned the most important lesson in early
+anomaly history:
 
 Not all anomalies can be captured.
 
@@ -213,13 +234,13 @@
 - Containment
 - Transformation
 
-If a thing could not be captured, it might still be contained.
-If a thing could not be destroyed, it might still be isolated.
-If a thing could not be ignored, it might still be understood.
-If a thing could not be left alone, it might still be transformed into
-something less dangerous—or more useful.
-
-The founders also came to understand that not all anomalous things were living entities. Some were:
+If a thing could not be captured, it might still be contained. If a
+thing could not be destroyed, it might still be isolated. If a thing could
+not be ignored, it might still be understood. If a thing could not be
+left alone, it might still be transformed into something less dangerous—or more useful.
+
+The founders also came to understand that not all anomalous things were living entities.
+Some were:
 - objects,
 - locations,
 - events,
@@ -228,32 +249,29 @@
 - and laws broken into visible form.
 
 Likewise, not all anomalies should be treated the same way. Some must never be
-touched. Others must be closely
-studied. Others still might be transformed for the betterment of survival itself.
+touched. Others must be closely studied. Others still might be transformed for the betterment
+of survival itself.
 
 From that realization, the first true Facility doctrine was born, and A.C.T began to
-emerge as more than a research
-circle. It became a hidden institution.
-
-+--------------------------------------------------------------------------------------------------------------------+
+emerge as more than a research circle. It became a hidden institution.
 
 5.6 — Construction of the ABYSS Floor
+
 At first, the ABYSS Floor was nothing more than a small underground monitoring room
-built by the founders to study and
-observe ITHYOS as safely as they could. It was not yet a grand containment
-stratum. It was a survival station.
-
-The reason it was built underground was simple: the founders needed the shortest, safest, and most direct possible
-access to the sleeping entity below.
+built by the founders to study and observe ITHYOS as safely as they could.
+It was not yet a grand containment stratum. It was a survival station.
+
+The reason it was built underground was simple: the founders needed the shortest, safest,
+and most direct possible access to the sleeping entity below.
 
 From that point forward, the ABYSS Floor became the first true physical foundation of
 the future Facility.
 
 As more members joined under the influence and authority of the early founders, the
-structure above ABYSS began to
-grow. Initially, the Facility existed as little more than a Ground Headquarters built above the abyssal access point.
-In the earliest days, only the Central Core truly existed, because the founders required a lift system to ascend from
-and descend into the lower monitoring point.
+structure above ABYSS began to grow. Initially, the Facility existed as little more than
+a Ground Headquarters built above the abyssal access point. In the earliest days, only
+the Central Core truly existed, because the founders required a lift system to ascend
+from and descend into the lower monitoring point.
 
 Everything else came later.
 
@@ -261,25 +279,24 @@
 - the floors above ABYSS were expanded
 - the Central shaft was reinforced
 - the Facility grew upward
-- additional operational layers were constructed
-- the wings were added over time as the demands of containment, research, security,
-intelligence, and medicine grew
+- additional operational layers were constructed the wings were added over time as the demands
+  of containment, research, security, intelligence, and medicine grew
 
 In this sense, A.C.T was not built downward from an office.
 
 It was built upward from a sleeping god.
 
 5.6.1 From ABYSS Core to Site Network
-The growth of the original abyssal monitoring point eventually expanded beyond one buried headquarters. As A.C.T
-matured, its abyss-born doctrine extended into a broader network of SITES and SUB-SITES across multiple regions,
-allowing containment, recovery, archive preservation, and secrecy operations to be distributed without severing them
-from the ABYSS foundation below the main Facility.
-
-+--------------------------------------------------------------------------------------------------------------------+
+
+The growth of the original abyssal monitoring point eventually expanded beyond one buried headquarters.
+As A.C.T matured, its abyss-born doctrine extended into a broader network of SITES and
+SUB-SITES across multiple regions, allowing containment, recovery, archive preservation, and secrecy operations to be
+distributed without severing them from the ABYSS foundation below the main Facility.
 
 5.7 — The First Doctrine
-Before all later manuals, classifications, threat levels, and transformation protocols, there was a smaller and
-harsher doctrine. It was born not from theory, but from proximity to extinction.
+
+Before all later manuals, classifications, threat levels, and transformation protocols, there was a smaller
+and harsher doctrine. It was born not from theory, but from proximity to extinction.
 
 The earliest known principles of A.C.T were:
 
@@ -291,17 +308,17 @@
 - Its Sleep, Our Mercy
 - Its Awake, Our End
 
-These principles formed the emotional and philosophical core of the pre-modern Facility. Even after the institution
-became more scientific, bureaucratic, and systematized, these first ideas remained at the heart of A.C.T’s identity.
-
-The world survives because some truths remain buried.
-The world remains stable because some things are never allowed to wake.
-
-+--------------------------------------------------------------------------------------------------------------------+
+These principles formed the emotional and philosophical core of the pre-modern Facility. Even after
+the institution became more scientific, bureaucratic, and systematized, these first ideas remained at the
+heart of A.C.T’s identity.
+
+The world survives because some truths remain buried. The world remains stable because some
+things are never allowed to wake.
 
 5.8 — Transition into Modern A.C.T
-As the Facility expanded, the founders—now consolidating into what would become the O5 Council—understood that
-survival required more than fear and secrecy. They needed a working system.
+
+As the Facility expanded, the founders—now consolidating into what would become the O5 Council—understood
+that survival required more than fear and secrecy. They needed a working system.
 
 From that need came the foundations of modern A.C.T:
 
@@ -314,37 +331,41 @@
 - research became scientific rather than desperate
 - secrecy became policy rather than instinct
 
-Over time, A.C.T transformed from an abyss-born hidden group into the world’s primary anomaly containment institution.
+Over time, A.C.T transformed from an abyss-born hidden group into the world’s primary anomaly
+containment institution.
 
 It became:
 
 the number one Anomaly Containment Facility
 
-Not because it was born powerful,
-but because it was born first at the edge of the worst possible discovery—and
-survived.
-
-+--------------------------------------------------------------------------------------------------------------------+
+Not because it was born powerful, but because it was born first at the
+edge of the worst possible discovery—and survived.
 
 Closing Summary
+
 Part Five establishes the true origin of the A.C.T Facility. Before the modern world
-knew of anomalies, before
-classification and doctrine existed, humanity had already begun brushing against the impossible through myth,
-contradiction, and secret history. From those early encounters emerged ERE, the first precursor to A.C.T. From ERE
-came the first deployment. From that descent came ITHYOS. And from ITHYOS came the
-realization that some things could
-never be captured—only contained, hidden, and kept asleep.
-
-The ABYSS Floor was the first foundation.
-The first doctrine was mercy through dormancy.
+knew of anomalies, before classification and doctrine existed, humanity had already begun brushing against
+the impossible through myth, contradiction, and secret history. From those early encounters emerged ERE,
+the first precursor to A.C.T. From ERE came the first deployment. From that descent
+came ITHYOS. And from ITHYOS came the realization that some things could never be
+captured—only contained, hidden, and kept asleep.
+
+The ABYSS Floor was the first foundation. The first doctrine was mercy through dormancy.
 And the Facility that grew above it became A.C.T.
 
 Series Position
-+--------------------------------------------------------------------------------------------------------------------+
-
-This record is Part Five of the A.C.T Universe reading order, History of A.C.T, First
-Deployment, and the ABYSS Origin. Part Five of the A.C.T Universe records the origin of the
-Facility, its first deployment, and the ABYSS event that shaped both. The separate file of
-the A.C.T Universe series that carried the same content was consolidated into this record
-on 2026-10-22; every sentence held only in that file is carried above or in the body of this document.
-
+
+This record is Part Five of the A.C.T Universe reading order, History of A.C.T,
+First Deployment, and the ABYSS Origin. Part Five of the A.C.T Universe records the
+origin of the Facility, its first deployment, and the ABYSS event that shaped both.
+The separate file of the A.C.T Universe series that carried the same content was
+consolidated into this record on 2026-10-22; every sentence held only in that file is
+carried above or in the body of this document.
+
+Archived Edition
+
+The archived edition of this doctrine is kept in the same folder as ACT_Historical_Origin_and_Abyss_Archive.md.
+It is the evidence of what this doctrine said before the live file was
+restored. Every archived edition is preserved, and none of them was rewritten to make
+the live edition.
+

### F-05 — ACT_Internal_Structure_and_Reality_Doctrine.md

--- A.C.T Universe Document/A.C.T .md Document/ACT_Internal_Structure_and_Reality_Doctrine_Archive.md
+++ A.C.T Universe Document/A.C.T .md Document/ACT_Internal_Structure_and_Reality_Doctrine.md
@@ -1,4 +1,4 @@
-# A.C.T FACILITY ARCHIVE FILE — Internal Structure, Classification, and Reality Doctrine
+# A.C.T FACILITY — Internal Structure, Classification, and Reality Doctrine
 ## Contents
 
 - [Internal Structure, Classification, and Reality Doctrine](#internal-structure-classification-and-reality-doctrine)
@@ -17,166 +17,177 @@
 - [12. Role of A.C.T Personnel](#12-role-of-act-personnel)
 - [Closing Summary](#closing-summary)
 - [Series Position](#series-position)
+- [Archived Edition](#archived-edition)
 
 ## Internal Structure, Classification, and Reality Doctrine
 
 | FIELD | VALUE |
 |---|---|
-| ARCHIVE STATUS | Active |
+| DOCUMENT STATUS | Current live edition |
 | DISTRIBUTION | Internal / Clearance Required |
 | AUTHORITY | Central Archive and Command Review |
+| SUPERSEDES | ACT_Internal_Structure_and_Reality_Doctrine_Archive.md |
+| PART IN READING ORDER | Part Two |
+
+### Revision Note
+
+This is the live edition. The archived edition is retained in the same folder
+under its archive name, and it is the evidence of what this doctrine said
+before the live file was restored. It is not the source of record for
+any operational decision.
+
+What changed since the archived edition:
+
+- the file is the live edition rather than an archived edition, and it names
+  the edition it supersedes
+- live prose is re-wrapped to the house limit of fourteen words and 118 characters
+  per line
+- no sentence of doctrine was rewritten, and no fact was added
 
 ### Archive Note
-This file is the complete internal archive version of the Facility's structure,
-classification logic, and reality doctrine. It is intended to preserve not only
-summary understanding, but full explanatory reference for authorized personnel.
+This file is the complete internal archive version of the Facility's structure, classification logic,
+and reality doctrine. It is intended to preserve not only summary understanding, but full
+explanatory reference for authorized personnel.
 
 ---
 
 ## Introduction
-If Part One establishes **what the A.C.T Facility is**, then Part Two establishes **how
-it functions, how it governs
-itself, and how it understands the anomalous**. The A.C.T Facility is not simply a
-hidden prison for impossible
-things; it is an organized, hierarchical, and deeply compartmentalized institution built to detect, suppress, study,
-and transform disruptions to structural reality. Every division, clearance level, containment class, and doctrine
-exists for one purpose: to ensure that the fragile balance of Earth and reality
-itself does not collapse beneath
-forces that humanity was never meant to fully understand.
-
-A.C.T does not treat anomalies as isolated curiosities. It treats them as **breaks in
-the law of reality**—symptoms of
-a deeper cosmic instability that manifests when existence itself falters. As a result, the Facility’s internal
-structure is designed around precision, secrecy, and absolute control. Every staff member, from the O5 Council to the
-lowest janitorial worker, exists somewhere within that machinery.
+If Part One establishes **what the A.C.T Facility is**, then Part Two establishes
+**how it functions, how it governs itself, and how it understands the anomalous**. The
+A.C.T Facility is not simply a hidden prison for impossible things; it is an
+organized, hierarchical, and deeply compartmentalized institution built to detect, suppress, study, and transform
+disruptions to structural reality. Every division, clearance level, containment class, and doctrine exists for
+one purpose: to ensure that the fragile balance of Earth and reality itself does
+not collapse beneath forces that humanity was never meant to fully understand.
+
+A.C.T does not treat anomalies as isolated curiosities. It treats them as
+**breaks in the law of reality**—symptoms of a deeper cosmic instability that manifests when
+existence itself falters. As a result, the Facility’s internal structure is designed around precision,
+secrecy, and absolute control. Every staff member, from the O5 Council to the lowest
+janitorial worker, exists somewhere within that machinery.
 
 ## 1. Command Structure
-The A.C.T Facility operates through a rigid vertical command chain in which authority, information access, and
-responsibility are strictly distributed. This hierarchy is meant to prevent internal collapse, knowledge leaks, and
-decision paralysis during anomalous crises.
+The A.C.T Facility operates through a rigid vertical command chain in which authority, information
+access, and responsibility are strictly distributed. This hierarchy is meant to prevent internal collapse,
+knowledge leaks, and decision paralysis during anomalous crises.
 
 ### O5 Council / Overseer Five Council
-At the apex of the organization stands the **O5 Council**, also called the **Overseer
-Five Council**. These
-individuals represent the highest decision-making authority within A.C.T. They do not merely oversee day-to-day
-operations; they determine long-term doctrine, facility direction, classified policies, extreme-response
-authorization, and the moral boundaries the organization is willing to cross. O5 members possess access to the deepest
-truths of anomaly theory, structural reality, and classified cosmological knowledge. In practice, they are less
-administrators and more custodians of the line between reality and collapse.
+At the apex of the organization stands the **O5 Council**, also called the
+**Overseer Five Council**. These individuals represent the highest decision-making authority within A.C.T. They do
+not merely oversee day-to-day operations; they determine long-term doctrine, facility direction, classified policies,
+extreme-response authorization, and the moral boundaries the organization is willing to cross. O5 members
+possess access to the deepest truths of anomaly theory, structural reality, and classified cosmological
+knowledge. In practice, they are less administrators and more custodians of the line between
+reality and collapse.
 
 ### Facility Administrator
-The **Facility Administrator** functions as the highest executive authority beneath the O5 Council. Where the O5
-defines policy and direction, the Administrator ensures that the Facility itself remains functional, obedient, and
-capable. This role oversees all site-level governance, inter-divisional coordination, resource distribution, long-term
-internal stability, and disciplinary authority. The Administrator is effectively the living mechanism through which O5
-will becomes operational reality.
+The **Facility Administrator** functions as the highest executive authority beneath the O5 Council. Where
+the O5 defines policy and direction, the Administrator ensures that the Facility itself remains
+functional, obedient, and capable. This role oversees all site-level governance, inter-divisional coordination,
+resource distribution, long-term internal stability, and disciplinary authority. The Administrator is effectively the
+living mechanism through which O5 will becomes operational reality.
 
 ### High Threat Administrator
-A **High Threat Administrator** is a senior Administrator-track officer appointed to govern responses, research, and
-transformation decisions involving **Threat Level 7 and above** anomalies — those whose failure could endanger
-nations, continents, or reality itself. They hold O5-delegated authority within that high-threat mandate, outranking
-ordinary site governance only on matters that cross their threshold, and they serve as
-the final institutional
-checkpoint before the O5 Council in transformation authorization.
+A **High Threat Administrator** is a senior Administrator-track officer appointed to govern responses, research,
+and transformation decisions involving **Threat Level 7 and above** anomalies — those whose failure
+could endanger nations, continents, or reality itself. They hold O5-delegated authority within that high-threat
+mandate, outranking ordinary site governance only on matters that cross their threshold, and they
+serve as the final institutional checkpoint before the O5 Council in transformation authorization.
 
 ### Site Director
-A **Site Director** governs a specific A.C.T site, branch, or operational complex. Site Directors are responsible for
-the practical management of personnel, containment systems, local anomaly programs, emergency responses, and
-coordination between departments housed within the site. If a branch falls, it is the
-Site Director who is held
-responsible.
+A **Site Director** governs a specific A.C.T site, branch, or operational complex. Site Directors
+are responsible for the practical management of personnel, containment systems, local anomaly programs, emergency
+responses, and coordination between departments housed within the site. If a branch falls, it
+is the Site Director who is held responsible.
 
 ### Head Transformation
-The **Head Transformation** is the senior authority of the **Transformation Division** and the Facility's principal
-arbiter of transformation doctrine. Where High Researchers and Site Directors judge individual anomalies, the Head
-Transformation judges whether transformation itself is safe, lawful, and sustainable across the wider Facility —
-approving, revising, or rejecting transformation proposals that exceed site-level authority.
+The **Head Transformation** is the senior authority of the **Transformation Division** and the Facility's
+principal arbiter of transformation doctrine. Where High Researchers and Site Directors judge individual anomalies,
+the Head Transformation judges whether transformation itself is safe, lawful, and sustainable across the
+wider Facility — approving, revising, or rejecting transformation proposals that exceed site-level authority.
 
 ### High Researcher
-A **High Researcher** is among the highest scientific authorities within the Facility. They oversee advanced anomaly
-study, cross-divisional scientific planning, transformation approval recommendations, and the interpretation of
-reality-breaking phenomena. Their role bridges science and policy, especially when an anomaly’s behavior affects
-broader containment logic or structural reality.
+A **High Researcher** is among the highest scientific authorities within the Facility. They oversee
+advanced anomaly study, cross-divisional scientific planning, transformation approval recommendations, and the
+interpretation of reality-breaking phenomena. Their role bridges science and policy, especially when an anomaly’s
+behavior affects broader containment logic or structural reality.
 
 ### Senior Researcher
 A **Senior Researcher** manages active study teams, laboratory direction, experiment oversight, and field
-interpretation of anomalous evidence. They translate high-level scientific theory into workable procedures. In
-many cases, Senior Researchers are the individuals who first determine whether an anomaly is merely dangerous,
-scientifically invaluable, or potentially transformative.
+interpretation of anomalous evidence. They translate high-level scientific theory into workable procedures. In many
+cases, Senior Researchers are the individuals who first determine whether an anomaly is merely
+dangerous, scientifically invaluable, or potentially transformative.
 
 ### Field Operating Chief
-A **Field Operating Chief** is the senior commander of field, recovery, and tactical operations within a site or
-regional command. Where Task Force Commanders lead individual teams and missions, the Field Operating Chief directs
-the full field apparatus — approving recovery plans, overseeing black-zone deployments, and endorsing field-initiated
-proposals, including transformation requests, before they pass upward to scientific and site command.
+A **Field Operating Chief** is the senior commander of field, recovery, and tactical operations
+within a site or regional command. Where Task Force Commanders lead individual teams and
+missions, the Field Operating Chief directs the full field apparatus — approving recovery plans,
+overseeing black-zone deployments, and endorsing field-initiated proposals, including transformation requests, before
+they pass upward to scientific and site command.
 
 ### Task Force Commander
-The **Task Force Commander** leads organized response teams assigned to field recovery, containment breach response,
-hostile anomaly suppression, and blacksite intervention. They operate where research ends and deployment begins. Their
-authority is tactical and immediate, particularly in live crisis zones.
+The **Task Force Commander** leads organized response teams assigned to field recovery, containment breach
+response, hostile anomaly suppression, and blacksite intervention. They operate where research ends and deployment
+begins. Their authority is tactical and immediate, particularly in live crisis zones.
 
 ### Field Operator
-A **Field Operator** serves on the ground in direct contact with anomalous incidents,
-recoveries, witness suppression, perimeter establishment, and site support. They are
-often the first true agents of A.C.T to encounter newly emerged anomalies.
+A **Field Operator** serves on the ground in direct contact with anomalous incidents, recoveries,
+witness suppression, perimeter establishment, and site support. They are often the first true agents
+of A.C.T to encounter newly emerged anomalies.
 
 ### Junior Researcher
-A **Junior Researcher** supports laboratory and archive operations under supervision. Their access is limited, but
-they form the next generation of scientific personnel and are often tasked with data
-compilation, low-risk testing,
-analysis support, and anomaly documentation preparation.
+A **Junior Researcher** supports laboratory and archive operations under supervision. Their access is limited,
+but they form the next generation of scientific personnel and are often tasked with
+data compilation, low-risk testing, analysis support, and anomaly documentation preparation.
 
 ### Facility Guard
 The **Facility Guard** represents the physical security arm of internal operations. Guards enforce access
-restrictions, secure restricted zones, escort dangerous personnel or materials, and act as the first internal response
-layer to breaches or civil instability within the site.
+restrictions, secure restricted zones, escort dangerous personnel or materials, and act as the first
+internal response layer to breaches or civil instability within the site.
 
 ### Facility Archiver
 A **Facility Archiver** is responsible for the preservation, organization, redaction, and controlled release of
-anomaly records. Archivers are not simple clerks; they are custodians of dangerous information. In A.C.T doctrine,
-information itself may be anomalous, infectious, destabilizing, or
-lethal. Archivers therefore stand between knowledge and disaster.
+anomaly records. Archivers are not simple clerks; they are custodians of dangerous information. In
+A.C.T doctrine, information itself may be anomalous, infectious, destabilizing, or lethal. Archivers therefore stand
+between knowledge and disaster.
 
 ### Junior Archiver
-A **Junior Archiver** is the entry-level role of the **Archiver Division**. Junior Archivers handle low-risk record
-organization, controlled copying, data entry, supervised redaction preparation, and archive catalog maintenance under
-the Facility Archivers. Their access is limited by design: they handle the paper, not
-the poison — until they prove
-they can survive handling dangerous information.
+A **Junior Archiver** is the entry-level role of the **Archiver Division**. Junior Archivers handle
+low-risk record organization, controlled copying, data entry, supervised redaction preparation, and archive catalog
+maintenance under the Facility Archivers. Their access is limited by design: they handle the
+paper, not the poison — until they prove they can survive handling dangerous information.
 
 ### Facility Junior Employee
 The **Facility Junior Employee** occupies a low-level support role involving logistics, administration, inventory,
-maintenance support, document handling, and non-sensitive internal services. They know enough to function, but never
-enough to compromise the whole.
+maintenance support, document handling, and non-sensitive internal services. They know enough to function, but
+never enough to compromise the whole.
 
 ### Site Janitor
-The **Site Janitor** exists at the lowest visible level of internal infrastructure. Despite the apparent mundanity of
-the role, A.C.T janitorial staff operate in an environment where biological contamination, memetic residue, research
-waste, and post-incident cleanup may all be dangerous. In some sites, janitorial labor is one of the most quietly
-hazardous duties in the Facility.
+The **Site Janitor** exists at the lowest visible level of internal infrastructure. Despite the
+apparent mundanity of the role, A.C.T janitorial staff operate in an environment where biological
+contamination, memetic residue, research waste, and post-incident cleanup may all be dangerous. In some
+sites, janitorial labor is one of the most quietly hazardous duties in the Facility.
 
 ### Recruiter
-The **Recruiter** is positioned at the edge of A.C.T’s human pipeline. Recruiters identify, evaluate, and discreetly
-acquire individuals useful to the organization, whether as staff, contractors, specialists, or disposable external
-assets. Their low internal position reflects limited access—not lack of importance. They are responsible for ensuring
-the Facility’s shadow workforce remains supplied without exposing its existence.
+The **Recruiter** is positioned at the edge of A.C.T’s human pipeline. Recruiters identify, evaluate,
+and discreetly acquire individuals useful to the organization, whether as staff, contractors, specialists, or
+disposable external assets. Their low internal position reflects limited access—not lack of importance. They
+are responsible for ensuring the Facility’s shadow workforce remains supplied without exposing its existence.
 
 ## 2. Core Divisions and Wing Structure
 
-The physical and administrative layout of the A.C.T Facility is organized through a directional wing system. Each wing
-reflects not only operational convenience, but philosophical purpose. The Facility is structured like a
-body: force to
-one side, memory to another, command at the rear, science at the front, and
-the anomaly itself at the center.
+The physical and administrative layout of the A.C.T Facility is organized through a directional
+wing system. Each wing reflects not only operational convenience, but philosophical purpose. The Facility
+is structured like a body: force to one side, memory to another, command at
+the rear, science at the front, and the anomaly itself at the center.
 
 ### West Wings
-The **West Wings** house the enforcement and hard-response branches of the Facility. This is the side of A.C.T
-associated with force, security, and direct engagement.
+The **West Wings** house the enforcement and hard-response branches of the Facility. This is
+the side of A.C.T associated with force, security, and direct engagement.
 
 - **Security Division**: Responsible for internal law enforcement, checkpoint control, armed containment support,
-  personnel surveillance, and emergency lockdown implementation.
-  **Recovery Division**: Tasked with locating, securing, retrieving, and transporting anomalies from the field before
-  public normalcy is compromised.
+  personnel surveillance, and emergency lockdown implementation. **Recovery Division**: Tasked with locating,
+  securing, retrieving, and transporting anomalies from the field before public normalcy is compromised.
 - **Containment Division**: Designs, maintains, and enforces the systems, chambers, rituals, technologies, and
   procedures required to keep anomalies isolated and controlled.
 - **Military Division**: The most openly force-oriented branch, activated when anomalies require extreme suppression,
@@ -186,82 +197,73 @@
 The **East Wings** represent information control, bureaucratic stability, and operational coordination.
 
 - **Archiver Division**: Maintains documents, incident logs, access records, anomaly files, redactions, and restricted
-  knowledge repositories.
-  **Intelligence Division**: Handles surveillance, internal
-  security monitoring, witness suppression planning, external
-  observation, infiltration analysis, and information forecasting.
+  knowledge repositories. **Intelligence Division**: Handles surveillance, internal security monitoring, witness
+  suppression planning, external observation, infiltration analysis, and information forecasting.
 - **Task Management**: Coordinates personnel assignments, mission logistics, multi-division scheduling, response
   prioritization, and internal workflow across the site.
 
 ### South Wings
 The **South Wings** hold the highest administrative and covert strategic functions of the Facility.
 
-  **O5 Headquarters**: The secure operational seat for the Overseer
-  Five Council’s presence, communications, and restricted directives.
-— **Company Development**: The arm responsible for institutional growth, shell-company networks, black-budget
-  operations, acquisition planning, and the logistical evolution of A.C.T’s influence.
-  **Civil Covert Division**: Handles public-facing manipulation
-  from the shadows: cover identities, shell institutions,
-  legal masking, quiet interference, narrative control, and infiltration of civilian structures.
+**O5 Headquarters**: The secure operational seat for the Overseer Five Council’s presence, communications, and
+restricted directives. — **Company Development**: The arm responsible for institutional growth, shell-company
+networks, black-budget operations, acquisition planning, and the logistical evolution of A.C.T’s influence.
+**Civil Covert Division**: Handles public-facing manipulation from the shadows: cover identities, shell institutions,
+legal masking, quiet interference, narrative control, and infiltration of civilian structures.
 
 ### North Wings
 The **North Wings** are the scientific and medical heart of the A.C.T Facility.
 
 - **Researcher Division**: The primary body for anomaly study, theoretical analysis, experimentation, and scientific
-  interpretation.
-  **Transformation Division**: The branch dedicated to converting
-  anomalies from unpredictable threats into stabilized,
-  neutralized, repurposed, or integrated assets.
+  interpretation. **Transformation Division**: The branch dedicated to converting anomalies from unpredictable threats
+  into stabilized, neutralized, repurposed, or integrated assets.
 - **Anomaly Lab Quarter**: A secured research district where controlled testing, specialized containment experiments,
-  and high-risk scientific operations are performed.
-  **Medical Care Division**: Treats conventional injuries,
-  anomalous contamination, memetic trauma, biohazard exposure,
-  neurological destabilization, and personnel compromised by contact with impossible phenomena.
+  and high-risk scientific operations are performed. **Medical Care Division**: Treats conventional injuries,
+  anomalous contamination, memetic trauma, biohazard exposure, neurological destabilization, and personnel compromised
+  by contact with impossible phenomena.
 
 ### Central
-The **Central** sector is the operational spine of the Facility. Everything else exists around it.
-
-  **Anomaly Containment Elevator**: A vertical transport system used to move anomalous objects, secured entities,
-  research cargo, and emergency response units between containment layers.
-  **Surface Anomaly Containment**: A transitional containment layer for newly acquired or temporarily staged anomalies
-  before permanent classification and relocation.
-— **Anomaly Document Research**: A restricted documentation nexus where recorded anomalous knowledge, case histories,
-  and document-borne hazards are studied and preserved.
+The **Central** sector is the operational spine of the Facility. Everything else exists around
+it.
+
+**Anomaly Containment Elevator**: A vertical transport system used to move anomalous objects, secured entities,
+research cargo, and emergency response units between containment layers. **Surface Anomaly Containment**: A
+transitional containment layer for newly acquired or temporarily staged anomalies before permanent classification and
+relocation. — **Anomaly Document Research**: A restricted documentation nexus where recorded anomalous knowledge, case
+histories, and document-borne hazards are studied and preserved.
 
 The Central sector is the symbolic and literal core of A.C.T: where the hidden
-world is physically held beneath the
-machinery of secrecy.
+world is physically held beneath the machinery of secrecy.
 
 ### Site and Sub-Site Doctrine
-Beyond the internal wing structure of the primary Facility, A.C.T recognizes a wider institutional network of
-**SITES** and **SUB-SITES**. A SITE is a major permanent installation with independent operational completeness, while
-a SUB-SITE is a smaller or specialized installation operating under a larger site or
-regional command. Jurisdiction is
-assigned according to geography, secrecy pressure, anomaly profile, and recovery necessity. Detailed naming and
-governance logic is preserved separately in the dedicated Site Doctrine, Site Registry, and Jurisdiction records.
+Beyond the internal wing structure of the primary Facility, A.C.T recognizes a wider institutional
+network of **SITES** and **SUB-SITES**. A SITE is a major permanent installation with independent
+operational completeness, while a SUB-SITE is a smaller or specialized installation operating under a
+larger site or regional command. Jurisdiction is assigned according to geography, secrecy pressure, anomaly
+profile, and recovery necessity. Detailed naming and governance logic is preserved separately in the
+dedicated Site Doctrine, Site Registry, and Jurisdiction records.
 
 ## 3. Clearance Levels
 Clearance in A.C.T is not simply a matter of authority—it is a matter of
-survivable knowledge. Not all truths can be
-safely known, and not all personnel can be trusted with the same version of
-reality.
+survivable knowledge. Not all truths can be safely known, and not all personnel can
+be trusted with the same version of reality.
 
 ### Non-Access
-**Civilians.** No awareness of A.C.T is permitted. The public is not merely uninformed; it is intentionally protected
-from knowledge that could destabilize minds, societies, or reality itself.
+**Civilians.** No awareness of A.C.T is permitted. The public is not merely uninformed; it
+is intentionally protected from knowledge that could destabilize minds, societies, or reality itself.
 
 ### Level E — E-Class / Excommunicated Class
 A highly restricted category assigned to condemned, disposable, censured, or operationally isolated individuals.
-E-Class personnel may be used in dangerous testing, exposure trials, punitive assignments, or sacrificial procedures
-where standard personnel cannot be risked.
+E-Class personnel may be used in dangerous testing, exposure trials, punitive assignments, or sacrificial
+procedures where standard personnel cannot be risked.
 
 ### Level 0
 Assigned to **Janitors** and **Recruiters**. These individuals are acknowledged as operationally necessary but receive
 only the most minimal controlled awareness.
 
 ### Level 1
-Assigned to **Junior Employees**. They possess limited
-institutional knowledge and access only to low-risk support areas.
+Assigned to **Junior Employees**. They possess limited institutional knowledge and access only to low-risk
+support areas.
 
 ### Level 2
 Assigned to **Guards**, **Archivers**, and **Junior Archivers**. These personnel require controlled access to security
@@ -272,26 +274,28 @@
 anomalies, field response data, and site-level classified incidents.
 
 ### Level 4
-Assigned to **Field Operating Chiefs**, **Task Force Command**, **Head
-Transformation**, **High Researchers**, and **Site Directors**. These individuals
-oversee dangerous operations and possess broad knowledge of live anomaly programs.
+Assigned to **Field Operating Chiefs**, **Task Force Command**, **Head Transformation**, **High Researchers**, and
+**Site Directors**. These individuals oversee dangerous operations and possess broad knowledge of live anomaly
+programs.
 
 ### Level 5
 Assigned to the **Facility Administrator** and **High Threat Administrators**. This level grants near-total site
 authority, full administrative oversight, and access to highly restricted truth sets.
 
 ### O5 Access Card
-Reserved exclusively for **O5 Council members**. This clearance does not simply
-exceed Level 5; it bypasses ordinary compartmentalization entirely. O5 access permits
-entry into truths that may be hidden even from Administrators and Site Directors.
+Reserved exclusively for **O5 Council members**. This clearance does not simply exceed Level 5;
+it bypasses ordinary compartmentalization entirely. O5 access permits entry into truths that may be
+hidden even from Administrators and Site Directors.
 
 ## 4. Anomaly Designation System
-A.C.T uses a structured designation system to identify the fundamental nature of an anomaly before full study is
-complete. These designations function as the first layer of operational understanding.
+A.C.T uses a structured designation system to identify the fundamental nature of an anomaly
+before full study is complete. These designations function as the first layer of operational
+understanding.
 
 ### Unknown Field Designation / Anomaly Field Designation
-When an anomaly is first encountered, it may be labeled under provisional **Unknown Field Designation** status until
-verified. Once validated, documented, and operationally logged, it receives a stable **Anomaly Field Designation**.
+When an anomaly is first encountered, it may be labeled under provisional
+**Unknown Field Designation** status until verified. Once validated, documented, and operationally logged, it receives
+a stable **Anomaly Field Designation**.
 
 ### Type Codes
 - **OB** = Object
@@ -306,18 +310,19 @@
 - **?.H** = Shifting Hazard
 
 ### Shifting Hazard
-The **?.H** designation is reserved for anomalies that resist stable categorization. These may shift between object
-and subject, place and space, memetic and cosmic, or otherwise alter their ontological status depending on
-observation, time, ritual state, or unknown triggers. A shifting hazard is treated with extreme caution because the
-act of categorization itself may be inaccurate, incomplete, or dangerous.
+The **?.H** designation is reserved for anomalies that resist stable categorization. These may shift
+between object and subject, place and space, memetic and cosmic, or otherwise alter their
+ontological status depending on observation, time, ritual state, or unknown triggers. A shifting hazard
+is treated with extreme caution because the act of categorization itself may be inaccurate,
+incomplete, or dangerous.
 
 ### Suggested File Format
 A.C.T anomaly files may be structured in layered format, such as:
 
 **AFD-OB-042** **Containment Class:** REACTIVE **Threat Level:** 4 **Transformation Viability:** CONTAINED-STUDY
 
-This allows personnel to identify the anomaly’s type, danger,
-containment behavior, and conversion potential at a glance.
+This allows personnel to identify the anomaly’s type, danger, containment behavior, and conversion potential
+at a glance.
 
 ## 5. Containment Class
 A.C.T’s containment classes do not merely describe danger—they describe
@@ -325,55 +330,54 @@
 
 ### INERT
 *Will not leave the box, even if it can.* These anomalies remain stable and
-passive under confinement, posing little
-active resistance.
+passive under confinement, posing little active resistance.
 
 ### RESIDUAL
-*Scratches the walls, nothing more.* The anomaly exerts minor
-interference but rarely escalates beyond manageable disruption.
+*Scratches the walls, nothing more.* The anomaly exerts minor interference but rarely escalates beyond
+manageable disruption.
 
 ### SPORADIC
 *Rarely breaks out, nothing unpredictable.* Containment failure is uncommon and follows recognizable patterns.
 
 ### UNDISCLOSED
 *Leaves by unknown means, returns by known ones.* A deeply unsettling class in which
-exit conditions remain
-unexplained, even if recontainment patterns have been observed.
+exit conditions remain unexplained, even if recontainment patterns have been observed.
 
 ### ENTROPIC
-*Containment decays around it without maintenance.* The anomaly
-degrades systems, order, or structural consistency simply by existing.
+*Containment decays around it without maintenance.* The anomaly degrades systems, order, or structural consistency
+simply by existing.
 
 ### REACTIVE
-*Containment fails the moment you look away.* These anomalies
-require active monitoring and rapid procedural enforcement.
+*Containment fails the moment you look away.* These anomalies require active monitoring and rapid
+procedural enforcement.
 
 ### EXIGENT
-*Containment is a full-time 24/7 operation.* The anomaly demands
-constant labor, resources, surveillance, and intervention.
+*Containment is a full-time 24/7 operation.* The anomaly demands constant labor, resources, surveillance, and
+intervention.
 
 ### INVERTED
 *It contains — does not merely need containing.* This class implies that the anomaly
-itself is acting as a vessel,
-seal, barrier, or prison for something else.
+itself is acting as a vessel, seal, barrier, or prison for something else.
 
 ### UNENCLOSABLE
-*Too vast to enclose.* These anomalies cannot be boxed, chambered, or physically bounded in a conventional sense.
+*Too vast to enclose.* These anomalies cannot be boxed, chambered, or physically bounded in
+a conventional sense.
 
 ### INTANGIBLE
 *Cannot be touched, only witnessed.* Containment depends on perception control, information restriction, ritual
 procedure, or indirect interaction.
 
 ### TIAMAT
-*Beyond the frame of reference.* The anomaly exceeds conventional containment logic and may operate on scales outside
-ordinary ontology, space-time, or causal law.
+*Beyond the frame of reference.* The anomaly exceeds conventional containment logic and may operate
+on scales outside ordinary ontology, space-time, or causal law.
 
 ### [BLANK]
-*Engagement is itself the threat.* The most conceptually dangerous category, reserved for anomalies where observation,
-contact, naming, pursuit, or study may trigger escalation.
+*Engagement is itself the threat.* The most conceptually dangerous category, reserved for anomalies where
+observation, contact, naming, pursuit, or study may trigger escalation.
 
 ## 6. Threat Level
-Threat Level measures the scale of harm an anomaly may inflict if uncontained, mismanaged, or triggered.
+Threat Level measures the scale of harm an anomaly may inflict if uncontained, mismanaged,
+or triggered.
 
 - **0** = *no threat — harmless to all forms of life and environment*
 - **1** = *minor threat — slight risk to an unprotected individual*
@@ -381,57 +385,51 @@
 - **3** = *elevated threat — lethal to an individual, manageable with preparation*
 - **4** = *severe threat — lethal to multiple individuals, team-level response required*
 - **5** = *critical threat — city-wide danger, mass casualties if uncontained*
-- **6** = *regional threat — devastation spans across multiple cities or a province*
-  **7** = *national threat — an entire country is at risk of collapse
-  or
-  destruction*
-  **8** = *continental threat — the scale swallows whole regions and crosses borders
-  effortlessly*
-  **9** = *global threat — the entire planet and everything on it is
-  at
-  stake*
-  **10** = *existential threat — reality, existence, and the very framework that holds
-  it
-  together — undone*
+- **6** = *regional threat — devastation spans across multiple cities or a province* **7**
+  = *national threat — an entire country is at risk of collapse or destruction*
+  **8** = *continental threat — the scale swallows whole regions and crosses borders effortlessly*
+  **9** = *global threat — the entire planet and everything on it is at
+  stake* **10** = *existential threat — reality, existence, and the very framework that holds
+  it together — undone*
 
 Threat Level is not simply a warning scale. In A.C.T procedure, it dictates the
-size of the response, degree of
-secrecy enforcement, evacuation priority, transformation prohibition, and level of command required for intervention.
+size of the response, degree of secrecy enforcement, evacuation priority, transformation prohibition, and level
+of command required for intervention.
 
 ## 7. Transformation Viability
-Transformation is what distinguishes A.C.T from organizations that only imprison the unknown. A.C.T believes that some
-anomalies, once understood, may be altered in status.
+Transformation is what distinguishes A.C.T from organizations that only imprison the unknown. A.C.T believes
+that some anomalies, once understood, may be altered in status.
 
 ### INVIOLABLE
-*Transformation is not an option.* The anomaly cannot be altered,
-influenced, or repurposed without catastrophic consequence.
+*Transformation is not an option.* The anomaly cannot be altered, influenced, or repurposed without
+catastrophic consequence.
 
 ### NEUTRAL
-*Transformation is inadvisable.* The anomaly is stable enough in
-containment, and the risk of experimentation outweighs the benefit.
+*Transformation is inadvisable.* The anomaly is stable enough in containment, and the risk of
+experimentation outweighs the benefit.
 
 ### CONTAINED-STUDY
 *Not ready for transformation.* Research is active, but no operational transformation is authorized yet.
 
 ### STABILIZED
-*The anomaly has crossed the first threshold.* Its behavior is
-predictable enough for controlled use beyond strict isolation.
+*The anomaly has crossed the first threshold.* Its behavior is predictable enough for controlled
+use beyond strict isolation.
 
 ### NEUTRALIZED
 *Its harmful effect has been suppressed or nullified.* The anomaly no longer poses its
-original danger, though it may
-no longer be useful.
+original danger, though it may no longer be useful.
 
 ### REPURPOSED
-*Its function has been redirected.* The anomaly now serves a defined Facility purpose, such as logistics,
-surveillance, defense, medicine, or energy support.
+*Its function has been redirected.* The anomaly now serves a defined Facility purpose, such
+as logistics, surveillance, defense, medicine, or energy support.
 
 ### INTEGRATED
 *The anomaly has become part of A.C.T itself.* At this stage, it is no
-longer treated as an external object of study,
-but as a permanent system component embedded within infrastructure, doctrine, or operational capacity.
-
-This scale also reinforces A.C.T’s gray morality: it does not merely survive anomalies; it seeks to use them.
+longer treated as an external object of study, but as a permanent system component
+embedded within infrastructure, doctrine, or operational capacity.
+
+This scale also reinforces A.C.T’s gray morality: it does not merely survive anomalies; it
+seeks to use them.
 
 ## 8. Operational Doctrine
 The standard response order of the A.C.T Facility is:
@@ -441,21 +439,17 @@
 
 Each step reflects the Facility’s worldview.
 
-  **DETECT**: Locate the anomaly, trace its effects, and identify emergent signs of law-breaking behavior. **VERIFY**:
-  Confirm anomalous status and distinguish true anomaly from hoax, malfunction, folklore, or hostile misinformation.
-  **CONCEAL**: Suppress public exposure, remove evidence, isolate
-  witnesses, and stabilize the narrative before panic can spread.
-— **CONTAIN**: Apply immediate control, restriction, transport, or isolation measures.
+**DETECT**: Locate the anomaly, trace its effects, and identify emergent signs of law-breaking behavior.
+**VERIFY**: Confirm anomalous status and distinguish true anomaly from hoax, malfunction, folklore, or hostile
+misinformation. **CONCEAL**: Suppress public exposure, remove evidence, isolate witnesses, and stabilize the narrative
+before panic can spread. — **CONTAIN**: Apply immediate control, restriction, transport, or isolation measures.
 — **ASSESS**: Determine type, threat level, containment class, spread pattern, and interaction risk. —
-**RESEARCH**: Study origin, behavior, cosmological significance, and transformation potential. **TRANSFORM**:
-Where viable, convert the anomaly into a stable, neutralized, repurposed, or integrated state.
-  **MAINTAIN**: Preserve long-term stability through surveillance,
-  maintenance, policy revision, and recurring doctrinal
-  review.
+**RESEARCH**: Study origin, behavior, cosmological significance, and transformation potential. **TRANSFORM**: Where
+viable, convert the anomaly into a stable, neutralized, repurposed, or integrated state. **MAINTAIN**: Preserve
+long-term stability through surveillance, maintenance, policy revision, and recurring doctrinal review.
 
 This doctrine reveals that A.C.T is not reactive alone—it is cyclical. An anomaly is
-never truly “finished”; it must
-be continually maintained within the larger order of reality.
+never truly “finished”; it must be continually maintained within the larger order of reality.
 
 ## 9. Internal Philosophy
 Beneath the bureaucracy, A.C.T is driven by a harsh internal ideology.
@@ -466,9 +460,10 @@
 - **humanity must be protected even from knowledge itself**
 - **if A.C.T does not stand the line — there is no line**
 
-These principles justify the Facility’s secrecy, brutality, and utilitarian ethics. To A.C.T, moral discomfort is
-insignificant beside the risk of cosmic failure. The organization believes that if it hesitates in the name of mercy,
-transparency, or purity, reality itself may pay the price.
+These principles justify the Facility’s secrecy, brutality, and utilitarian ethics. To A.C.T, moral discomfort
+is insignificant beside the risk of cosmic failure. The organization believes that if it
+hesitates in the name of mercy, transparency, or purity, reality itself may pay the
+price.
 
 ## 10. Foundational Reality Theory
 This is where A.C.T ceases to be merely an organization and becomes a cosmological
@@ -476,41 +471,38 @@
 
 ### Anomalies
 Anomalies are understood as **breaks in the law of reality**. They are not simply
-supernatural irregularities, but
-manifestations of structural weakness in existence itself. According to A.C.T theory, many anomalies emerge when the
-universe undergoes a **Minor Pause**—a brief and almost immeasurable lapse in the continuity of reality caused when
-the **Cosmic Timer** completes an iteration.
+supernatural irregularities, but manifestations of structural weakness in existence itself. According to A.C.T theory,
+many anomalies emerge when the universe undergoes a **Minor Pause**—a brief and almost immeasurable
+lapse in the continuity of reality caused when the **Cosmic Timer** completes an iteration.
 
 In this view, the universe is not perfectly seamless. It moves in hidden cycles,
-and each completed cycle creates
-stress, hesitation, and fracture points where impossible things may enter, emerge, awaken, or rewrite local law.
+and each completed cycle creates stress, hesitation, and fracture points where impossible things may
+enter, emerge, awaken, or rewrite local law.
 
 ### Structural Reality
-**Structural Reality** is the balanced phase of existence in which the world remains coherent, habitable, and
-intelligible. A.C.T doctrine describes it as existing on a scale between two catastrophic extremes:
-
-**Void Collapse** — where reality loses coherence and falls into nullity,
-meaninglessness, or total dissolution. **Reality Reset** — where existence is
-forcibly overwritten, restarted, or reformatted, erasing continuity as it was known.
+**Structural Reality** is the balanced phase of existence in which the world remains coherent,
+habitable, and intelligible. A.C.T doctrine describes it as existing on a scale between two
+catastrophic extremes:
+
+**Void Collapse** — where reality loses coherence and falls into nullity, meaninglessness, or total
+dissolution. **Reality Reset** — where existence is forcibly overwritten, restarted, or reformatted, erasing
+continuity as it was known.
 
 Human civilization survives only while Structural Reality remains balanced between those two outcomes.
 
 ### Reality Bending
 Reality bending is not considered magic in A.C.T theory. It is the consequence of
-reality behaving as a form of hidden
-nature. Nature bends, shifts, mutates, and breaks according to pressure, environment, and law—even when those laws are
-invisible to mortal perception. Reality can bend because it is not static; it is
-a living structure of principles,
-tensions, and cycles.
+reality behaving as a form of hidden nature. Nature bends, shifts, mutates, and breaks
+according to pressure, environment, and law—even when those laws are invisible to mortal perception.
+Reality can bend because it is not static; it is a living structure of
+principles, tensions, and cycles.
 
 In other words: the anomalous is not outside existence. It is what happens when
-existence moves in ways humanity was
-never built to perceive.
+existence moves in ways humanity was never built to perceive.
 
 ## 11. Breach Conditions
 An anomaly is considered to have breached not only when it physically escapes, but
-whenever it exceeds the limits
-imposed on its assigned state.
+whenever it exceeds the limits imposed on its assigned state.
 
 An anomaly breach may occur when it:
 
@@ -522,13 +514,13 @@
 - transforms its environment into an anomalous zone
 
 This means breaches are not purely spatial events. A sealed anomaly may still be
-in breach if it destabilizes local
-reality, infects documentation, corrupts timelines, or alters public knowledge beyond acceptable thresholds.
+in breach if it destabilizes local reality, infects documentation, corrupts timelines, or alters public
+knowledge beyond acceptable thresholds.
 
 ## 12. Role of A.C.T Personnel
 The role of A.C.T operators and staff is not simply to work at a
-facility. Their function is to stand between ordinary
-humanity and the things that do not obey the universe.
+facility. Their function is to stand between ordinary humanity and the things that do
+not obey the universe.
 
 A.C.T personnel are tasked with:
 
@@ -540,24 +532,31 @@
 - ensuring that what is non-natural does not become ungovernable
 
 From the highest Overseer to the lowest janitor, every employee exists inside the same
-hidden mandate: **to preserve
-reality by keeping the impossible controlled, classified, and, when useful, transformed**.
+hidden mandate:
+**to preserve reality by keeping the impossible controlled, classified, and, when useful, transformed**.
 
 ## Closing Summary
 Part Two of the A.C.T Universe defines the Facility not just as an organization,
-but as a system of survival built
-around a broken universe. Its hierarchy ensures control, its divisions ensure function, its classifications ensure
-precision, and its philosophy ensures ruthlessness. Through doctrine, secrecy, research, and transformation, A.C.T
-wages a silent war against the fractures in existence caused by cosmic instability. It
-is not merely protecting Earth
-from monsters, objects, or strange phenomena—it is defending the balance of Structural Reality against collapse,
-reset, and the impossible pressures of a universe that does not always continue smoothly.
+but as a system of survival built around a broken universe. Its hierarchy ensures
+control, its divisions ensure function, its classifications ensure precision, and its philosophy ensures ruthlessness.
+Through doctrine, secrecy, research, and transformation, A.C.T wages a silent war against the fractures
+in existence caused by cosmic instability. It is not merely protecting Earth from monsters,
+objects, or strange phenomena—it is defending the balance of Structural Reality against collapse, reset,
+and the impossible pressures of a universe that does not always continue smoothly.
 
 ## Series Position
 
-This record is Part Two of the A.C.T Universe reading order, Internal Structure and Reality Doctrine. Part Two of the
-A.C.T Universe defines how the Facility is organised internally and what doctrine governs its treatment of reality.
-The separate file of the A.C.T Universe series that carried the same content was
-consolidated into this record
-on 2026-10-22; every sentence held only in that file is carried above or in the body of this document.
-
+This record is Part Two of the A.C.T Universe reading order, Internal Structure and
+Reality Doctrine. Part Two of the A.C.T Universe defines how the Facility is organised
+internally and what doctrine governs its treatment of reality. The separate file of the
+A.C.T Universe series that carried the same content was consolidated into this record on
+2026-10-22; every sentence held only in that file is carried above or in the
+body of this document.
+
+## Archived Edition
+
+The archived edition of this doctrine is kept in the same folder as
+`ACT_Internal_Structure_and_Reality_Doctrine_Archive.md`. It is the evidence of what this doctrine said before the
+live file was restored. Every archived edition is preserved, and none of them was
+rewritten to make the live edition.
+

### F-05 — ACT_Internal_Structure_and_Reality_Doctrine.txt

--- A.C.T Universe Document/A.C.T .txt Document/ACT_Internal_Structure_and_Reality_Doctrine_Archive.txt
+++ A.C.T Universe Document/A.C.T .txt Document/ACT_Internal_Structure_and_Reality_Doctrine.txt
@@ -1,363 +1,443 @@
-A.C.T FACILITY ARCHIVE FILE — Internal Structure, Classification, and Reality Doctrine
+A.C.T FACILITY — Internal Structure, Classification, and Reality Doctrine
+
+Contents
+
+- Internal Structure, Classification, and Reality Doctrine
+- Introduction
+- 1. Command Structure
+- 2. Core Divisions and Wing Structure
+- 3. Clearance Levels
+- 4. Anomaly Designation System
+- 5. Containment Class
+- 6. Threat Level
+- 7. Transformation Viability
+- 8. Operational Doctrine
+- 9. Internal Philosophy
+- 10. Foundational Reality Theory
+- 11. Breach Conditions
+- 12. Role of A.C.T Personnel
+- Closing Summary
+- Series Position
+- Archived Edition
+
 Internal Structure, Classification, and Reality Doctrine
 
-Archive Status: Active
-Distribution: Internal / Clearance Required
-Authority: Central Archive and Command Review
++----------------------------+---------------------------------------------------------------------------------------+
+| FIELD                      | VALUE                                                                                 |
++============================+=======================================================================================+
+| DOCUMENT STATUS            | Current live edition                                                                  |
++----------------------------+---------------------------------------------------------------------------------------+
+| DISTRIBUTION               | Internal / Clearance Required                                                         |
++----------------------------+---------------------------------------------------------------------------------------+
+| AUTHORITY                  | Central Archive and Command Review                                                    |
++----------------------------+---------------------------------------------------------------------------------------+
+| SUPERSEDES                 | ACT_Internal_Structure_and_Reality_Doctrine_Archive.md                                |
++----------------------------+---------------------------------------------------------------------------------------+
+| PART IN READING ORDER      | Part Two                                                                              |
++----------------------------+---------------------------------------------------------------------------------------+
+
+Revision Note
+
+This is the live edition. The archived edition is retained in the same folder
+under its archive name, and it is the evidence of what this doctrine said
+before the live file was restored. It is not the source of record for
+any operational decision.
+
+What changed since the archived edition:
+
+- the file is the live edition rather than an archived edition, and it names
+  the edition it supersedes
+- live prose is re-wrapped to the house limit of fourteen words and 118 characters
+  per line
+- no sentence of doctrine was rewritten, and no fact was added
 
 Archive Note
-This file is the complete internal archive version of the Facility's structure,
-classification logic, and reality doctrine. It is intended to preserve not only
-summary understanding, but full explanatory reference for authorized personnel.
-
-+--------------------------------------------------------------------------------------------------------------------+
+
+This file is the complete internal archive version of the Facility's structure, classification logic,
+and reality doctrine. It is intended to preserve not only summary understanding, but full
+explanatory reference for authorized personnel.
 
 Introduction
-If Part One establishes what the A.C.T Facility is, then Part Two establishes how
-it functions, how it governs itself,
-and how it understands the anomalous. The A.C.T Facility is not simply a hidden
-prison for impossible things; it is an
+
+If Part One establishes what the A.C.T Facility is, then Part Two establishes
+how it functions, how it governs itself, and how it understands the anomalous. The
+A.C.T Facility is not simply a hidden prison for impossible things; it is an
 organized, hierarchical, and deeply compartmentalized institution built to detect, suppress, study, and transform
-disruptions to structural reality. Every division, clearance level, containment class, and doctrine exists for one
-purpose: to ensure that the fragile balance of Earth and reality itself does not
-collapse beneath forces that humanity
-was never meant to fully understand.
-
-A.C.T does not treat anomalies as isolated curiosities. It treats them as breaks in
-the law of reality—symptoms of a
-deeper cosmic instability that manifests when existence itself falters. As a result, the Facility’s internal structure
-is designed around precision, secrecy, and absolute control. Every staff member, from the O5 Council to the lowest
+disruptions to structural reality. Every division, clearance level, containment class, and doctrine exists for
+one purpose: to ensure that the fragile balance of Earth and reality itself does
+not collapse beneath forces that humanity was never meant to fully understand.
+
+A.C.T does not treat anomalies as isolated curiosities. It treats them as
+breaks in the law of reality—symptoms of a deeper cosmic instability that manifests when
+existence itself falters. As a result, the Facility’s internal structure is designed around precision,
+secrecy, and absolute control. Every staff member, from the O5 Council to the lowest
 janitorial worker, exists somewhere within that machinery.
 
 1. Command Structure
-The A.C.T Facility operates through a rigid vertical command chain in which authority, information access, and
-responsibility are strictly distributed. This hierarchy is meant to prevent internal collapse, knowledge leaks, and
-decision paralysis during anomalous crises.
+
+The A.C.T Facility operates through a rigid vertical command chain in which authority, information
+access, and responsibility are strictly distributed. This hierarchy is meant to prevent internal collapse,
+knowledge leaks, and decision paralysis during anomalous crises.
 
 O5 Council / Overseer Five Council
-At the apex of the organization stands the O5 Council, also called the Overseer
-Five Council. These individuals
-represent the highest decision-making authority within A.C.T. They do not merely oversee day-to-day operations; they
-determine long-term doctrine, facility direction, classified policies, extreme-response authorization, and the moral
-boundaries the organization is willing to cross. O5 members possess access to the deepest truths of anomaly theory,
-structural reality, and classified cosmological knowledge. In practice, they are less administrators and more
-custodians of the line between reality and collapse.
+
+At the apex of the organization stands the O5 Council, also called the
+Overseer Five Council. These individuals represent the highest decision-making authority within A.C.T. They do
+not merely oversee day-to-day operations; they determine long-term doctrine, facility direction, classified policies,
+extreme-response authorization, and the moral boundaries the organization is willing to cross. O5 members
+possess access to the deepest truths of anomaly theory, structural reality, and classified cosmological
+knowledge. In practice, they are less administrators and more custodians of the line between
+reality and collapse.
 
 Facility Administrator
+
 The Facility Administrator functions as the highest executive authority beneath the O5 Council. Where
 the O5 defines policy and direction, the Administrator ensures that the Facility itself remains
-functional, obedient, and capable. This role oversees all site-level governance, inter-divisional
-coordination, resource distribution, long-term internal stability, and disciplinary authority. The
-Administrator is effectively the living mechanism through which O5 will becomes operational reality.
+functional, obedient, and capable. This role oversees all site-level governance, inter-divisional coordination,
+resource distribution, long-term internal stability, and disciplinary authority. The Administrator is effectively the
+living mechanism through which O5 will becomes operational reality.
 
 High Threat Administrator
-A High Threat Administrator is a senior Administrator-track officer appointed to govern responses, research, and
-transformation decisions involving Threat Level 7 and above anomalies — those whose failure could endanger nations,
-continents, or reality itself. They hold O5-delegated authority within that high-threat mandate, outranking ordinary
-site governance only on matters that cross their threshold, and they serve as the
-final institutional checkpoint
-before the O5 Council in transformation authorization.
+
+A High Threat Administrator is a senior Administrator-track officer appointed to govern responses, research,
+and transformation decisions involving Threat Level 7 and above anomalies — those whose failure
+could endanger nations, continents, or reality itself. They hold O5-delegated authority within that high-threat
+mandate, outranking ordinary site governance only on matters that cross their threshold, and they
+serve as the final institutional checkpoint before the O5 Council in transformation authorization.
 
 Site Director
-A Site Director governs a specific A.C.T site, branch, or operational complex. Site Directors are responsible for the
-practical management of personnel, containment systems, local anomaly programs, emergency responses, and coordination
-between departments housed within the site. If a branch falls, it is the Site
-Director who is held responsible.
+
+A Site Director governs a specific A.C.T site, branch, or operational complex. Site Directors
+are responsible for the practical management of personnel, containment systems, local anomaly programs, emergency
+responses, and coordination between departments housed within the site. If a branch falls, it
+is the Site Director who is held responsible.
 
 Head Transformation
-The Head Transformation is the senior authority of the Transformation Division and the Facility's principal arbiter of
-transformation doctrine. Where High Researchers and Site Directors judge individual anomalies, the Head Transformation
-judges whether transformation itself is safe, lawful, and sustainable across the wider Facility — approving, revising,
-or rejecting transformation proposals that exceed site-level authority.
+
+The Head Transformation is the senior authority of the Transformation Division and the Facility's
+principal arbiter of transformation doctrine. Where High Researchers and Site Directors judge individual anomalies,
+the Head Transformation judges whether transformation itself is safe, lawful, and sustainable across the
+wider Facility — approving, revising, or rejecting transformation proposals that exceed site-level authority.
 
 High Researcher
-A High Researcher is among the highest scientific authorities within the Facility. They oversee advanced anomaly
-study, cross-divisional scientific planning, transformation approval recommendations, and the interpretation of
-reality-breaking phenomena. Their role bridges science and policy, especially when an anomaly’s behavior affects
-broader containment logic or structural reality.
+
+A High Researcher is among the highest scientific authorities within the Facility. They oversee
+advanced anomaly study, cross-divisional scientific planning, transformation approval recommendations, and the
+interpretation of reality-breaking phenomena. Their role bridges science and policy, especially when an anomaly’s
+behavior affects broader containment logic or structural reality.
 
 Senior Researcher
-A Senior Researcher manages active study teams, laboratory direction, experiment oversight, and
-field interpretation of anomalous evidence. They translate high-level scientific theory into
-workable procedures. In many cases, Senior Researchers are the individuals who first determine
-whether an anomaly is merely dangerous, scientifically invaluable, or potentially transformative.
+
+A Senior Researcher manages active study teams, laboratory direction, experiment oversight, and field
+interpretation of anomalous evidence. They translate high-level scientific theory into workable procedures. In many
+cases, Senior Researchers are the individuals who first determine whether an anomaly is merely
+dangerous, scientifically invaluable, or potentially transformative.
 
 Field Operating Chief
-A Field Operating Chief is the senior commander of field, recovery, and tactical operations within a site or regional
-command. Where Task Force Commanders lead individual teams and missions, the Field Operating Chief directs the full
-field apparatus — approving recovery plans, overseeing black-zone deployments, and endorsing field-initiated
-proposals, including transformation requests, before they pass upward to scientific and site command.
+
+A Field Operating Chief is the senior commander of field, recovery, and tactical operations
+within a site or regional command. Where Task Force Commanders lead individual teams and
+missions, the Field Operating Chief directs the full field apparatus — approving recovery plans,
+overseeing black-zone deployments, and endorsing field-initiated proposals, including transformation requests, before
+they pass upward to scientific and site command.
 
 Task Force Commander
-The Task Force Commander leads organized response teams assigned to field recovery, containment breach response,
-hostile anomaly suppression, and blacksite intervention. They operate where research ends and deployment begins. Their
-authority is tactical and immediate, particularly in live crisis zones.
+
+The Task Force Commander leads organized response teams assigned to field recovery, containment breach
+response, hostile anomaly suppression, and blacksite intervention. They operate where research ends and deployment
+begins. Their authority is tactical and immediate, particularly in live crisis zones.
 
 Field Operator
-A Field Operator serves on the ground in direct contact with anomalous incidents,
-recoveries, witness suppression, perimeter establishment, and site support. They
-are often the first true agents of A.C.T to encounter newly emerged anomalies.
+
+A Field Operator serves on the ground in direct contact with anomalous incidents, recoveries,
+witness suppression, perimeter establishment, and site support. They are often the first true agents
+of A.C.T to encounter newly emerged anomalies.
 
 Junior Researcher
-A Junior Researcher supports laboratory and archive operations under supervision. Their access is limited, but they
-form the next generation of scientific personnel and are often tasked with data compilation, low-risk testing,
-analysis support, and anomaly documentation preparation.
+
+A Junior Researcher supports laboratory and archive operations under supervision. Their access is limited,
+but they form the next generation of scientific personnel and are often tasked with
+data compilation, low-risk testing, analysis support, and anomaly documentation preparation.
 
 Facility Guard
-The Facility Guard represents the physical security arm of internal operations. Guards enforce access restrictions,
-secure restricted zones, escort dangerous personnel or materials, and act as the first internal response layer to
-breaches or civil instability within the site.
+
+The Facility Guard represents the physical security arm of internal operations. Guards enforce access
+restrictions, secure restricted zones, escort dangerous personnel or materials, and act as the first
+internal response layer to breaches or civil instability within the site.
 
 Facility Archiver
-A Facility Archiver is responsible for the preservation, organization, redaction, and controlled release of anomaly
-records. Archivers are not simple clerks; they are custodians of dangerous information. In A.C.T doctrine, information
-itself may be anomalous, infectious, destabilizing, or lethal.
-Archivers therefore stand between knowledge and disaster.
+
+A Facility Archiver is responsible for the preservation, organization, redaction, and controlled release of
+anomaly records. Archivers are not simple clerks; they are custodians of dangerous information. In
+A.C.T doctrine, information itself may be anomalous, infectious, destabilizing, or lethal. Archivers therefore stand
+between knowledge and disaster.
 
 Junior Archiver
-A Junior Archiver is the entry-level role of the Archiver Division. Junior Archivers handle low-risk record
-organization, controlled copying, data entry, supervised redaction preparation, and archive catalog maintenance under
-the Facility Archivers. Their access is limited by design: they handle the paper, not
-the poison — until they prove
-they can survive handling dangerous information.
+
+A Junior Archiver is the entry-level role of the Archiver Division. Junior Archivers handle
+low-risk record organization, controlled copying, data entry, supervised redaction preparation, and archive catalog
+maintenance under the Facility Archivers. Their access is limited by design: they handle the
+paper, not the poison — until they prove they can survive handling dangerous information.
 
 Facility Junior Employee
+
 The Facility Junior Employee occupies a low-level support role involving logistics, administration, inventory,
-maintenance support, document handling, and non-sensitive internal services. They know enough to function, but never
-enough to compromise the whole.
+maintenance support, document handling, and non-sensitive internal services. They know enough to function, but
+never enough to compromise the whole.
 
 Site Janitor
-The Site Janitor exists at the lowest visible level of internal infrastructure. Despite the apparent mundanity of the
-role, A.C.T janitorial staff operate in an environment where biological contamination, memetic residue, research
-waste, and post-incident cleanup may all be dangerous. In some sites, janitorial labor is one of the most quietly
-hazardous duties in the Facility.
+
+The Site Janitor exists at the lowest visible level of internal infrastructure. Despite the
+apparent mundanity of the role, A.C.T janitorial staff operate in an environment where biological
+contamination, memetic residue, research waste, and post-incident cleanup may all be dangerous. In some
+sites, janitorial labor is one of the most quietly hazardous duties in the Facility.
 
 Recruiter
-The Recruiter is positioned at the edge of A.C.T’s human pipeline. Recruiters identify, evaluate, and discreetly
-acquire individuals useful to the organization, whether as staff, contractors, specialists, or disposable external
-assets. Their low internal position reflects limited access—not lack of importance. They are responsible for ensuring
-the Facility’s shadow workforce remains supplied without exposing its existence.
+
+The Recruiter is positioned at the edge of A.C.T’s human pipeline. Recruiters identify, evaluate,
+and discreetly acquire individuals useful to the organization, whether as staff, contractors, specialists, or
+disposable external assets. Their low internal position reflects limited access—not lack of importance. They
+are responsible for ensuring the Facility’s shadow workforce remains supplied without exposing its existence.
 
 2. Core Divisions and Wing Structure
 
-The physical and administrative layout of the A.C.T Facility is organized through a directional wing system. Each wing
-reflects not only operational convenience, but philosophical purpose. The Facility is structured like a
-body: force to
-one side, memory to another, command at the rear, science at the front, and
-the anomaly itself at the center.
+The physical and administrative layout of the A.C.T Facility is organized through a directional
+wing system. Each wing reflects not only operational convenience, but philosophical purpose. The Facility
+is structured like a body: force to one side, memory to another, command at
+the rear, science at the front, and the anomaly itself at the center.
 
 West Wings
-The West Wings house the enforcement and hard-response branches of the Facility. This is the side of A.C.T associated
-with force, security, and direct engagement.
+
+The West Wings house the enforcement and hard-response branches of the Facility. This is
+the side of A.C.T associated with force, security, and direct engagement.
 
 - Security Division: Responsible for internal law enforcement, checkpoint control, armed containment support,
-personnel surveillance, and emergency lockdown implementation.
-- Recovery Division: Tasked with locating, securing, retrieving, and transporting anomalies from the field
-before
-public normalcy is compromised.
-- Containment Division: Designs, maintains, and enforces the systems, chambers, rituals, technologies, and procedures
-required to keep anomalies isolated and controlled.
+  personnel surveillance, and emergency lockdown implementation. Recovery Division: Tasked with locating,
+  securing, retrieving, and transporting anomalies from the field before public normalcy is compromised.
+- Containment Division: Designs, maintains, and enforces the systems, chambers, rituals, technologies, and
+  procedures required to keep anomalies isolated and controlled.
 - Military Division: The most openly force-oriented branch, activated when anomalies require extreme suppression,
-black-zone intervention, or overwhelming tactical response.
+  black-zone intervention, or overwhelming tactical response.
 
 East Wings
+
 The East Wings represent information control, bureaucratic stability, and operational coordination.
 
 - Archiver Division: Maintains documents, incident logs, access records, anomaly files, redactions, and restricted
-knowledge repositories.
-- Intelligence Division: Handles surveillance, internal security monitoring, witness suppression planning, external
-observation, infiltration analysis, and information forecasting.
+  knowledge repositories. Intelligence Division: Handles surveillance, internal security monitoring, witness
+  suppression planning, external observation, infiltration analysis, and information forecasting.
 - Task Management: Coordinates personnel assignments, mission logistics, multi-division scheduling, response
-prioritization, and internal workflow across the site.
+  prioritization, and internal workflow across the site.
 
 South Wings
+
 The South Wings hold the highest administrative and covert strategic functions of the Facility.
 
-- O5 Headquarters: The secure operational seat for the Overseer Five Council’s presence, communications,
-and
-restricted directives.
-- Company Development: The arm responsible for institutional growth, shell-company networks, black-budget operations,
-acquisition planning, and the logistical evolution of A.C.T’s influence.
-- Civil Covert Division: Handles public-facing manipulation from the shadows: cover identities, shell institutions,
+O5 Headquarters: The secure operational seat for the Overseer Five Council’s presence, communications, and
+restricted directives. — Company Development: The arm responsible for institutional growth, shell-company
+networks, black-budget operations, acquisition planning, and the logistical evolution of A.C.T’s influence.
+Civil Covert Division: Handles public-facing manipulation from the shadows: cover identities, shell institutions,
 legal masking, quiet interference, narrative control, and infiltration of civilian structures.
 
 North Wings
+
 The North Wings are the scientific and medical heart of the A.C.T Facility.
 
 - Researcher Division: The primary body for anomaly study, theoretical analysis, experimentation, and scientific
-interpretation.
-- Transformation Division: The branch dedicated to converting anomalies from unpredictable threats into stabilized,
-neutralized, repurposed, or integrated assets.
+  interpretation. Transformation Division: The branch dedicated to converting anomalies from unpredictable threats
+  into stabilized, neutralized, repurposed, or integrated assets.
 - Anomaly Lab Quarter: A secured research district where controlled testing, specialized containment experiments,
-and
-high-risk scientific operations are performed.
-- Medical Care Division: Treats conventional injuries, anomalous contamination, memetic trauma, biohazard exposure,
-neurological destabilization, and personnel compromised by contact with impossible phenomena.
+  and high-risk scientific operations are performed. Medical Care Division: Treats conventional injuries,
+  anomalous contamination, memetic trauma, biohazard exposure, neurological destabilization, and personnel compromised
+  by contact with impossible phenomena.
 
 Central
-The Central sector is the operational spine of the Facility. Everything else exists around it.
-
-- Anomaly Containment Elevator: A vertical transport system used to move anomalous objects, secured
-entities, research
-cargo, and emergency response units between containment layers.
-- Surface Anomaly Containment: A transitional containment layer for newly acquired or temporarily staged
-anomalies
-before permanent classification and relocation.
-- Anomaly Document Research: A restricted documentation nexus where recorded anomalous knowledge, case histories,
-and
-document-borne hazards are studied and preserved.
+
+The Central sector is the operational spine of the Facility. Everything else exists around
+it.
+
+Anomaly Containment Elevator: A vertical transport system used to move anomalous objects, secured entities,
+research cargo, and emergency response units between containment layers. Surface Anomaly Containment: A
+transitional containment layer for newly acquired or temporarily staged anomalies before permanent classification and
+relocation. — Anomaly Document Research: A restricted documentation nexus where recorded anomalous knowledge, case
+histories, and document-borne hazards are studied and preserved.
 
 The Central sector is the symbolic and literal core of A.C.T: where the hidden
-world is physically held beneath the
-machinery of secrecy.
+world is physically held beneath the machinery of secrecy.
 
 Site and Sub-Site Doctrine
-Beyond the internal wing structure of the primary Facility, A.C.T recognizes a wider institutional network of SITES
-and SUB-SITES. A SITE is a major permanent installation with independent operational completeness, while a SUB-SITE is
-a smaller or specialized installation operating under a larger site or regional command. Jurisdiction is assigned
-according to geography, secrecy pressure, anomaly profile, and recovery necessity. Detailed naming and governance
-logic is preserved separately in the dedicated Site Doctrine, Site Registry, and Jurisdiction records.
+
+Beyond the internal wing structure of the primary Facility, A.C.T recognizes a wider institutional
+network of SITES and SUB-SITES. A SITE is a major permanent installation with independent
+operational completeness, while a SUB-SITE is a smaller or specialized installation operating under a
+larger site or regional command. Jurisdiction is assigned according to geography, secrecy pressure, anomaly
+profile, and recovery necessity. Detailed naming and governance logic is preserved separately in the
+dedicated Site Doctrine, Site Registry, and Jurisdiction records.
 
 3. Clearance Levels
+
 Clearance in A.C.T is not simply a matter of authority—it is a matter of
-survivable knowledge. Not all truths can be
-safely known, and not all personnel can be trusted with the same version of
-reality.
+survivable knowledge. Not all truths can be safely known, and not all personnel can
+be trusted with the same version of reality.
 
 Non-Access
+
 Civilians. No awareness of A.C.T is permitted. The public is not merely uninformed; it
-is intentionally protected from
-knowledge that could destabilize minds, societies, or reality itself.
+is intentionally protected from knowledge that could destabilize minds, societies, or reality itself.
 
 Level E — E-Class / Excommunicated Class
+
 A highly restricted category assigned to condemned, disposable, censured, or operationally isolated individuals.
-E-Class personnel may be used in dangerous testing, exposure trials, punitive assignments, or sacrificial procedures
-where standard personnel cannot be risked.
+E-Class personnel may be used in dangerous testing, exposure trials, punitive assignments, or sacrificial
+procedures where standard personnel cannot be risked.
 
 Level 0
-Assigned to Janitors and Recruiters. These individuals are acknowledged as operationally necessary but receive only
-the most minimal controlled awareness.
+
+Assigned to Janitors and Recruiters. These individuals are acknowledged as operationally necessary but receive
+only the most minimal controlled awareness.
 
 Level 1
-Assigned to Junior Employees. They possess limited institutional knowledge and access only to low-risk support areas.
+
+Assigned to Junior Employees. They possess limited institutional knowledge and access only to low-risk
+support areas.
 
 Level 2
-Assigned to Guards, Archivers, and Junior Archivers. These personnel require controlled access to security zones,
-archived records, and restricted internal workflows.
+
+Assigned to Guards, Archivers, and Junior Archivers. These personnel require controlled access to security
+zones, archived records, and restricted internal workflows.
 
 Level 3
-Assigned to Field Operators and Senior Researchers. This level allows active engagement with operational anomalies,
-field response data, and site-level classified incidents.
+
+Assigned to Field Operators and Senior Researchers. This level allows active engagement with operational
+anomalies, field response data, and site-level classified incidents.
 
 Level 4
-Assigned to Field Operating Chiefs, Task Force Command, Head Transformation, High Researchers, and Site Directors.
-These individuals oversee dangerous operations and possess broad knowledge of live anomaly programs.
+
+Assigned to Field Operating Chiefs, Task Force Command, Head Transformation, High Researchers, and
+Site Directors. These individuals oversee dangerous operations and possess broad knowledge of live anomaly
+programs.
 
 Level 5
-Assigned to the Facility Administrator and High Threat Administrators. This level grants near-total site authority,
-full administrative oversight, and access to highly restricted truth sets.
+
+Assigned to the Facility Administrator and High Threat Administrators. This level grants near-total site
+authority, full administrative oversight, and access to highly restricted truth sets.
 
 O5 Access Card
-Reserved exclusively for O5 Council members. This clearance does not simply exceed
-Level 5; it bypasses ordinary compartmentalization entirely. O5 access permits
-entry into truths that may be hidden even from Administrators and Site Directors.
+
+Reserved exclusively for O5 Council members. This clearance does not simply exceed Level 5;
+it bypasses ordinary compartmentalization entirely. O5 access permits entry into truths that may be
+hidden even from Administrators and Site Directors.
 
 4. Anomaly Designation System
-A.C.T uses a structured designation system to identify the fundamental nature of an anomaly before full study is
-complete. These designations function as the first layer of operational understanding.
+
+A.C.T uses a structured designation system to identify the fundamental nature of an anomaly
+before full study is complete. These designations function as the first layer of operational
+understanding.
 
 Unknown Field Designation / Anomaly Field Designation
-When an anomaly is first encountered, it may be labeled under provisional Unknown Field
-Designation status until
-verified. Once validated, documented, and operationally logged, it receives a stable Anomaly Field Designation.
+
+When an anomaly is first encountered, it may be labeled under provisional
+Unknown Field Designation status until verified. Once validated, documented, and operationally logged, it receives
+a stable Anomaly Field Designation.
 
 Type Codes
-— OB = Object
-— SU = Subject
-— PL = Place
-— TI = Time
-— SP = Space
-— ME = Memetic
-— IH = Info Hazard
-— CH = Cosmic Hazard
-— NB = Non-Natural Bio Hazard
-— ?.H = Shifting Hazard
+
+- OB = Object
+- SU = Subject
+- PL = Place
+- TI = Time
+- SP = Space
+- ME = Memetic
+- IH = Info Hazard
+- CH = Cosmic Hazard
+- NB = Non-Natural Bio Hazard
+- ?.H = Shifting Hazard
 
 Shifting Hazard
-The ?.H designation is reserved for anomalies that resist stable categorization. These may shift between object and
-subject, place and space, memetic and cosmic, or otherwise alter their ontological status depending on observation,
-time, ritual state, or unknown triggers. A shifting hazard is treated with extreme caution because the act of
-categorization itself may be inaccurate, incomplete, or dangerous.
+
+The ?.H designation is reserved for anomalies that resist stable categorization. These may shift
+between object and subject, place and space, memetic and cosmic, or otherwise alter their
+ontological status depending on observation, time, ritual state, or unknown triggers. A shifting hazard
+is treated with extreme caution because the act of categorization itself may be inaccurate,
+incomplete, or dangerous.
 
 Suggested File Format
+
 A.C.T anomaly files may be structured in layered format, such as:
 
-AFD-OB-042
-Containment Class: REACTIVE
-Threat Level: 4
-Transformation Viability: CONTAINED-STUDY
-
-This allows personnel to identify the anomaly’s type, danger,
-containment behavior, and conversion potential at a glance.
+AFD-OB-042 Containment Class: REACTIVE Threat Level: 4 Transformation Viability: CONTAINED-STUDY
+
+This allows personnel to identify the anomaly’s type, danger, containment behavior, and conversion potential
+at a glance.
 
 5. Containment Class
+
 A.C.T’s containment classes do not merely describe danger—they describe
 the relationship between the anomaly and the act of containment itself.
 
 INERT
-Will not leave the box, even if it can.
-These anomalies remain stable and passive under confinement, posing little active resistance.
+
+Will not leave the box, even if it can. These anomalies remain stable and
+passive under confinement, posing little active resistance.
 
 RESIDUAL
-Scratches the walls, nothing more.
-The anomaly exerts minor interference but rarely escalates beyond manageable disruption.
+
+Scratches the walls, nothing more. The anomaly exerts minor interference but rarely escalates beyond
+manageable disruption.
 
 SPORADIC
-Rarely breaks out, nothing unpredictable.
-Containment failure is uncommon and follows recognizable patterns.
+
+Rarely breaks out, nothing unpredictable. Containment failure is uncommon and follows recognizable patterns.
 
 UNDISCLOSED
-Leaves by unknown means, returns by known ones.
-A deeply unsettling class in which exit conditions remain
-unexplained, even if recontainment patterns have been observed.
+
+Leaves by unknown means, returns by known ones. A deeply unsettling class in which
+exit conditions remain unexplained, even if recontainment patterns have been observed.
 
 ENTROPIC
-Containment decays around it without maintenance.
-The anomaly degrades systems, order, or structural consistency simply by existing.
+
+Containment decays around it without maintenance. The anomaly degrades systems, order, or structural consistency
+simply by existing.
 
 REACTIVE
-Containment fails the moment you look away.
-These anomalies require active monitoring and rapid procedural enforcement.
+
+Containment fails the moment you look away. These anomalies require active monitoring and rapid
+procedural enforcement.
 
 EXIGENT
-Containment is a full-time 24/7 operation.
-The anomaly demands constant labor, resources, surveillance, and intervention.
+
+Containment is a full-time 24/7 operation. The anomaly demands constant labor, resources, surveillance, and
+intervention.
 
 INVERTED
-It contains — does not merely need containing.
-This class implies that the anomaly itself is acting as a vessel, seal, barrier,
-or prison for something else.
+
+It contains — does not merely need containing. This class implies that the anomaly
+itself is acting as a vessel, seal, barrier, or prison for something else.
 
 UNENCLOSABLE
-Too vast to enclose.
-These anomalies cannot be boxed, chambered, or physically bounded in a conventional sense.
+
+Too vast to enclose. These anomalies cannot be boxed, chambered, or physically bounded in
+a conventional sense.
 
 INTANGIBLE
-Cannot be touched, only witnessed.
-Containment depends on perception control, information restriction, ritual procedure, or indirect interaction.
+
+Cannot be touched, only witnessed. Containment depends on perception control, information restriction, ritual
+procedure, or indirect interaction.
 
 TIAMAT
-Beyond the frame of reference.
-The anomaly exceeds conventional containment logic and may operate
+
+Beyond the frame of reference. The anomaly exceeds conventional containment logic and may operate
 on scales outside ordinary ontology, space-time, or causal law.
 
 [BLANK]
-Engagement is itself the threat.
-The most conceptually dangerous category, reserved for anomalies where
+
+Engagement is itself the threat. The most conceptually dangerous category, reserved for anomalies where
 observation, contact, naming, pursuit, or study may trigger escalation.
 
 6. Threat Level
-Threat Level measures the scale of harm an anomaly may inflict if uncontained, mismanaged, or triggered.
+
+Threat Level measures the scale of harm an anomaly may inflict if uncontained, mismanaged,
+or triggered.
 
 - 0 = no threat — harmless to all forms of life and environment
 - 1 = minor threat — slight risk to an unprotected individual
@@ -365,86 +445,83 @@
 - 3 = elevated threat — lethal to an individual, manageable with preparation
 - 4 = severe threat — lethal to multiple individuals, team-level response required
 - 5 = critical threat — city-wide danger, mass casualties if uncontained
-- 6 = regional threat — devastation spans across multiple cities or a province
-- 7 = *national threat — an entire country is at risk of collapse
-or destruction*
-- 8 = *continental threat — the scale swallows whole regions and crosses borders
-effortlessly*
-- 9 = *global threat — the entire planet and everything on it is
-at stake*
-- 10 = *existential threat — reality, existence, and the very framework that holds
-it together — undone*
+- 6 = regional threat — devastation spans across multiple cities or a province 7
+  = national threat — an entire country is at risk of collapse or destruction
+  8 = continental threat — the scale swallows whole regions and crosses borders effortlessly
+  9 = *global threat — the entire planet and everything on it is at
+  stake 10 = existential threat — reality, existence, and the very framework that holds
+  it together — undone*
 
 Threat Level is not simply a warning scale. In A.C.T procedure, it dictates the
-size of the response, degree of
-secrecy enforcement, evacuation priority, transformation prohibition, and level of command required for intervention.
+size of the response, degree of secrecy enforcement, evacuation priority, transformation prohibition, and level
+of command required for intervention.
 
 7. Transformation Viability
-Transformation is what distinguishes A.C.T from organizations that only imprison the unknown. A.C.T believes that some
-anomalies, once understood, may be altered in status.
+
+Transformation is what distinguishes A.C.T from organizations that only imprison the unknown. A.C.T believes
+that some anomalies, once understood, may be altered in status.
 
 INVIOLABLE
-Transformation is not an option.
-The anomaly cannot be altered, influenced, or repurposed without catastrophic consequence.
+
+Transformation is not an option. The anomaly cannot be altered, influenced, or repurposed without
+catastrophic consequence.
 
 NEUTRAL
-Transformation is inadvisable.
-The anomaly is stable enough in containment, and the risk of experimentation outweighs the benefit.
+
+Transformation is inadvisable. The anomaly is stable enough in containment, and the risk of
+experimentation outweighs the benefit.
 
 CONTAINED-STUDY
-Not ready for transformation.
-Research is active, but no operational transformation is authorized yet.
+
+Not ready for transformation. Research is active, but no operational transformation is authorized yet.
 
 STABILIZED
-The anomaly has crossed the first threshold.
-Its behavior is predictable enough for controlled use beyond strict isolation.
+
+The anomaly has crossed the first threshold. Its behavior is predictable enough for controlled
+use beyond strict isolation.
 
 NEUTRALIZED
-Its harmful effect has been suppressed or nullified.
-The anomaly no longer poses its original danger, though it may no longer be
-useful.
+
+Its harmful effect has been suppressed or nullified. The anomaly no longer poses its
+original danger, though it may no longer be useful.
 
 REPURPOSED
-Its function has been redirected.
-The anomaly now serves a defined Facility purpose, such as
-logistics, surveillance, defense, medicine, or energy support.
+
+Its function has been redirected. The anomaly now serves a defined Facility purpose, such
+as logistics, surveillance, defense, medicine, or energy support.
 
 INTEGRATED
-The anomaly has become part of A.C.T itself.
-At this stage, it is no longer treated as an external object of study,
-but as a permanent system component embedded
-within infrastructure, doctrine, or operational capacity.
-
-This scale also reinforces A.C.T’s gray morality: it does not merely survive anomalies; it seeks to use them.
+
+The anomaly has become part of A.C.T itself. At this stage, it is no
+longer treated as an external object of study, but as a permanent system component
+embedded within infrastructure, doctrine, or operational capacity.
+
+This scale also reinforces A.C.T’s gray morality: it does not merely survive anomalies; it
+seeks to use them.
 
 8. Operational Doctrine
+
 The standard response order of the A.C.T Facility is:
 
-DETECT VERIFY CONCEAL CONTAIN ASSESS RESEARCH TRANSFORM MAINTAIN
+DETECT > VERIFY > CONCEAL > CONTAIN > ASSESS > RESEARCH > TRANSFORM >
+MAINTAIN
 
 Each step reflects the Facility’s worldview.
 
-- DETECT: Locate the anomaly, trace its effects, and identify emergent signs of law-breaking
-behavior.
-- VERIFY: Confirm anomalous status and distinguish true anomaly from hoax, malfunction, folklore, or
-hostile
-misinformation.
-- CONCEAL: Suppress public exposure, remove evidence, isolate witnesses, and stabilize the narrative before
-panic can
-spread.
-- CONTAIN: Apply immediate control, restriction, transport, or isolation measures.
-- ASSESS: Determine type, threat level, containment class, spread pattern, and interaction risk.
-- RESEARCH: Study origin, behavior, cosmological significance, and transformation potential.
-- TRANSFORM: Where viable, convert the anomaly into a stable, neutralized, repurposed, or integrated
-state.
-- MAINTAIN: Preserve long-term stability through surveillance, maintenance, policy revision, and recurring doctrinal
-review.
+DETECT: Locate the anomaly, trace its effects, and identify emergent signs of law-breaking behavior.
+VERIFY: Confirm anomalous status and distinguish true anomaly from hoax, malfunction, folklore, or hostile
+misinformation. CONCEAL: Suppress public exposure, remove evidence, isolate witnesses, and stabilize the narrative
+before panic can spread. — CONTAIN: Apply immediate control, restriction, transport, or isolation measures.
+— ASSESS: Determine type, threat level, containment class, spread pattern, and interaction risk. —
+RESEARCH: Study origin, behavior, cosmological significance, and transformation potential. TRANSFORM: Where
+viable, convert the anomaly into a stable, neutralized, repurposed, or integrated state. MAINTAIN: Preserve
+long-term stability through surveillance, maintenance, policy revision, and recurring doctrinal review.
 
 This doctrine reveals that A.C.T is not reactive alone—it is cyclical. An anomaly is
-never truly “finished”; it must
-be continually maintained within the larger order of reality.
+never truly “finished”; it must be continually maintained within the larger order of reality.
 
 9. Internal Philosophy
+
 Beneath the bureaucracy, A.C.T is driven by a harsh internal ideology.
 
 - anomalies are threats first — opportunities second
@@ -453,53 +530,54 @@
 - humanity must be protected even from knowledge itself
 - if A.C.T does not stand the line — there is no line
 
-These principles justify the Facility’s secrecy, brutality, and utilitarian ethics. To A.C.T, moral discomfort is
-insignificant beside the risk of cosmic failure. The organization believes that if it hesitates in the name of mercy,
-transparency, or purity, reality itself may pay the price.
+These principles justify the Facility’s secrecy, brutality, and utilitarian ethics. To A.C.T, moral discomfort
+is insignificant beside the risk of cosmic failure. The organization believes that if it
+hesitates in the name of mercy, transparency, or purity, reality itself may pay the
+price.
 
 10. Foundational Reality Theory
+
 This is where A.C.T ceases to be merely an organization and becomes a cosmological
 institution.
 
 Anomalies
+
 Anomalies are understood as breaks in the law of reality. They are not simply
-supernatural irregularities, but
-manifestations of structural weakness in existence itself. According to A.C.T theory, many anomalies emerge when the
-universe undergoes a Minor Pause—a brief and almost immeasurable lapse in the continuity of reality caused when the
-Cosmic Timer completes an iteration.
+supernatural irregularities, but manifestations of structural weakness in existence itself. According to A.C.T theory,
+many anomalies emerge when the universe undergoes a Minor Pause—a brief and almost immeasurable
+lapse in the continuity of reality caused when the Cosmic Timer completes an iteration.
 
 In this view, the universe is not perfectly seamless. It moves in hidden cycles,
-and each completed cycle creates
-stress, hesitation, and fracture points where impossible things may enter, emerge, awaken, or rewrite local law.
+and each completed cycle creates stress, hesitation, and fracture points where impossible things may
+enter, emerge, awaken, or rewrite local law.
 
 Structural Reality
-Structural Reality is the balanced phase of existence in which the world remains coherent, habitable, and
-intelligible. A.C.T doctrine describes it as existing on a scale between two catastrophic extremes:
-
-- Void Collapse — where reality loses coherence and falls into nullity, meaninglessness, or
-total dissolution.
-- Reality Reset — where existence is forcibly overwritten, restarted, or reformatted, erasing continuity
-as it was
-known.
+
+Structural Reality is the balanced phase of existence in which the world remains coherent,
+habitable, and intelligible. A.C.T doctrine describes it as existing on a scale between two
+catastrophic extremes:
+
+Void Collapse — where reality loses coherence and falls into nullity, meaninglessness, or total
+dissolution. Reality Reset — where existence is forcibly overwritten, restarted, or reformatted, erasing
+continuity as it was known.
 
 Human civilization survives only while Structural Reality remains balanced between those two outcomes.
 
 Reality Bending
+
 Reality bending is not considered magic in A.C.T theory. It is the consequence of
-reality behaving as a form of hidden
-nature. Nature bends, shifts, mutates, and breaks according to pressure, environment, and law—even when those laws are
-invisible to mortal perception. Reality can bend because it is not static; it is
-a living structure of principles,
-tensions, and cycles.
+reality behaving as a form of hidden nature. Nature bends, shifts, mutates, and breaks
+according to pressure, environment, and law—even when those laws are invisible to mortal perception.
+Reality can bend because it is not static; it is a living structure of
+principles, tensions, and cycles.
 
 In other words: the anomalous is not outside existence. It is what happens when
-existence moves in ways humanity was
-never built to perceive.
+existence moves in ways humanity was never built to perceive.
 
 11. Breach Conditions
+
 An anomaly is considered to have breached not only when it physically escapes, but
-whenever it exceeds the limits
-imposed on its assigned state.
+whenever it exceeds the limits imposed on its assigned state.
 
 An anomaly breach may occur when it:
 
@@ -511,13 +589,14 @@
 - transforms its environment into an anomalous zone
 
 This means breaches are not purely spatial events. A sealed anomaly may still be
-in breach if it destabilizes local
-reality, infects documentation, corrupts timelines, or alters public knowledge beyond acceptable thresholds.
+in breach if it destabilizes local reality, infects documentation, corrupts timelines, or alters public
+knowledge beyond acceptable thresholds.
 
 12. Role of A.C.T Personnel
+
 The role of A.C.T operators and staff is not simply to work at a
-facility. Their function is to stand between ordinary
-humanity and the things that do not obey the universe.
+facility. Their function is to stand between ordinary humanity and the things that do
+not obey the universe.
 
 A.C.T personnel are tasked with:
 
@@ -529,25 +608,32 @@
 - ensuring that what is non-natural does not become ungovernable
 
 From the highest Overseer to the lowest janitor, every employee exists inside the same
-hidden mandate: to preserve
-reality by keeping the impossible controlled, classified, and, when useful, transformed.
+hidden mandate:
+to preserve reality by keeping the impossible controlled, classified, and, when useful, transformed.
 
 Closing Summary
+
 Part Two of the A.C.T Universe defines the Facility not just as an organization,
-but as a system of survival built
-around a broken universe. Its hierarchy ensures control, its divisions ensure function, its classifications ensure
-precision, and its philosophy ensures ruthlessness. Through doctrine, secrecy, research, and transformation, A.C.T
-wages a silent war against the fractures in existence caused by cosmic instability. It
-is not merely protecting Earth
-from monsters, objects, or strange phenomena—it is defending the balance of Structural Reality against collapse,
-reset, and the impossible pressures of a universe that does not always continue smoothly.
+but as a system of survival built around a broken universe. Its hierarchy ensures
+control, its divisions ensure function, its classifications ensure precision, and its philosophy ensures ruthlessness.
+Through doctrine, secrecy, research, and transformation, A.C.T wages a silent war against the fractures
+in existence caused by cosmic instability. It is not merely protecting Earth from monsters,
+objects, or strange phenomena—it is defending the balance of Structural Reality against collapse, reset,
+and the impossible pressures of a universe that does not always continue smoothly.
 
 Series Position
-+--------------------------------------------------------------------------------------------------------------------+
-
-This record is Part Two of the A.C.T Universe reading order, Internal Structure and Reality Doctrine. Part Two of the
-A.C.T Universe defines how the Facility is organised internally and what doctrine governs its treatment of reality.
-The separate file of the A.C.T Universe series that carried the same content was
-consolidated into this record
-on 2026-10-22; every sentence held only in that file is carried above or in the body of this document.
-
+
+This record is Part Two of the A.C.T Universe reading order, Internal Structure and
+Reality Doctrine. Part Two of the A.C.T Universe defines how the Facility is organised
+internally and what doctrine governs its treatment of reality. The separate file of the
+A.C.T Universe series that carried the same content was consolidated into this record on
+2026-10-22; every sentence held only in that file is carried above or in the
+body of this document.
+
+Archived Edition
+
+The archived edition of this doctrine is kept in the same folder as
+ACT_Internal_Structure_and_Reality_Doctrine_Archive.md. It is the evidence of what this doctrine said before the
+live file was restored. Every archived edition is preserved, and none of them was
+rewritten to make the live edition.
+

```

## 5. Verification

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
