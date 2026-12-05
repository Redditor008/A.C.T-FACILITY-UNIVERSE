# 2026-11-23 — Reviews 1, 2 and 3 measured finding by finding

**Question put:** determine whether all findings from Review 1, Review 2 and Review 3 are already fixed. **Answer:**
**No, and now it can be said exactly.** All three original reviews are held as documents, so every finding has been
measured against the working tree rather than reasoned about. Of **48 findings**, **31 are fixed**, **13 are open**,
**2 are partial**, and **2 are false findings that do not describe the corpus**. Six findings were closed in this
pass, and two new gates were written to keep them closed.

**The material change:** the original Review 1 list arrived on 2026-11-23. The earlier memo recorded Review 1 as
unenumerable and Review 2 as four findings. The list turned out to be a 22-finding fix list, and Reviews 2 and 3 add
twelve further Review 2 findings, three blind spots, and eight Review 3 findings. The earlier matrix was therefore
measuring a fraction of the corpus and is superseded by this one.

---

## 1. The three reviews

| Document | Held as | Findings |
|---|---|---|
| Review 1 — the Fix List | `2026-11-14_A.C.T._Repository_Fix_List_Review_1.md` | F-01…F-22, plus three owner decisions |
| Review 2 | `2026-11-14_A.C.T._Repository_Review_2.md` | R2-01…R2-12, plus blind spots B1–B3 |
| Review 3 | `2026-11-14_A.C.T._Repository_Review_3.md` | R3-01…R3-08 |

All three were pinned to commit `9b3e887` (14 Nov 2026) and none modified the clone. They are now filed in the
research folder under the date they were written, so the evidence the earlier searches could not find is in the
repository and cannot go missing again.

---

## 2. The answer in one table

**Review 1 — the Fix List**

| Ref | Subject | Status | Basis |
|---|---|---|---|
| F-01 | Five doctrines exist only as `_Archive` copies | **Fixed** | All five live MD and TXT pairs exist |
| F-02 | The mandated 715 reality map does not exist | **Fixed** | The generation standard now rules the list intentionally erased and not to be reconstructed |
| F-03 | 29 Markdown dossiers filed inside the `.txt` tree | **Fixed** | 0 misplaced dossiers; only the two shelf READMEs remain, and they belong there |
| F-04 | Index counts are ~2.2× the corpus | **Fixed** | Index states its scope, lists 64 designation records, all 128 edition links resolve |
| F-05 | `CH` labelled Character; doctrine says Cosmic Hazard | **Fixed** | The index no longer labels `CH` at all; *Character* appears 0 times |
| F-06 | `?.H` doctrine says no live designation, yet one is live | **Fixed** | The doctrine records the live `?.H` filing as a *Recorded conflict* |
| F-07 | `AFD-715` used as a field-type code | **Fixed** | The designation reference carries a *Series-composite exception* authorising it |
| F-08 | Six `_Archive` copies drifted from their live source | **Open** | 5 of 10 archive/live pairs still drift over 5%; 0 of 10 archive headers state the rule |
| F-09 | Story `.txt` twins stale against their `.md` editions | **Open** | 15 of 17 live story editions still drift over 1%; the story index is 6.29% |
| F-10 | The classification reference is missing from the twin discipline | **Open** | Still no `_Archive` variant while 7 lesser doctrines have one |
| F-11 | `FILE METADATA` mandated and implemented almost nowhere | **Fixed** | 124 of 124 record editions that can carry it do; 4 exemptions, each declared by the document itself |
| F-12 | Folders named with file extensions, including a space | **Open** | 4 folders still so named |
| F-13 | Filename convention followed by some records and not others | **Fixed** | All 36 modern record filenames carry a designation |
| F-14 | Two subjects filed twice under different names | **Open** | Both `_UPDATED_PROFILE` files remain in the record tree, 4 editions |
| F-15 | Clearance level disagrees between a record and its own dossier | **Open** | `AFD-SU-855` record says Level 3, the interview dossier says Level 4; no rule stated |
| F-16 | Redaction and class tokens split between two spacings | **Fixed** | Class token unspaced in every `CONTAINMENT CLASS` field; both spelling rules are stated in the designation reference; no redacted field value uses the unspaced form |
| F-17 | A link target is the literal text `GitHub blob URL` | **False** | The string appears only inside a backticked statement of the link convention; no broken link exists |
| F-18 | The Patch Saver cites `readme.md`; the file is `README.md` | **False** | The string appears only inside a backticked list of the names the gate accepts, which includes `readme.md` |
| F-19 | `ANM-BL-BL-XXXX` is a literal placeholder inside a live designation | **Fixed** | The reference reserves `XXXX` for unresolved or deliberately obscured numbering and gives the file as a reading example |
| F-20 | Research notes cited but not in the repo | **Fixed** | Every dated memorandum cited by name exists; the rest are a recommendation and a historical cleanup record |
| F-21 | `TODO` / `TBD` / `PLACEHOLDER` residuals | **Fixed** | 0 of each remain |
| F-22 | Four dangling dossier citations | **Fixed** | The two naming-pattern placeholders were templates; the two real examples now name filed dossiers |
| OD-1 | Dating rule for imported crossover files | **Open** | No date-shift rule is recorded anywhere |
| OD-2 | `_Archive` semantics: frozen or mirrored | **Open** | 0 of 10 archive headers state it |
| OD-3 | Is `FILE METADATA` mandatory or optional | **Fixed** | Mandatory, and 124 of 124 record editions carry it |

**Review 2**

| Ref | Subject | Status | Basis |
|---|---|---|---|
| R2-01 | The GOI registry knows 6 of its 30 groups | **Fixed** | Live registry carries 30 register rows against 30 dossiers on disk |
| R2-02 | GOI numbering runs 001, 014, 027, then 048–074 | **Fixed** | 44 numbers reserved across three ranges; next available 075 |
| R2-03 | The GOI threat scale is stated in 0 of 30 dossiers | **Fixed** | 30/30 MD and 30/30 TXT declare it |
| R2-04 | `BOX CLASS` at 0% | **Fixed** | 124 of 124 record editions that can carry it do |
| R2-05 | Root README uses the non-standard `.H` | **Fixed** | Root README line 175 now writes `?.H` |
| R2-06 | `ANM-BL-BL-XXXX` uses a non-official fracture code | **Partial** | The file's status is now recorded and `XXXX` is permanent, but `BL` is still absent from the Fracture Containment Index |
| R2-07 | 12 of 45 files in the record folder are not records | **Fixed** | All 62 modern records carry a containment class |
| R2-08 | The 50-item catalog and `TECH-ACT-###` have no crosswalk | **Fixed** | 50 of 50 catalog items carry their record id in the same entry |
| R2-09 | Two containment classes have zero examples | **Partial** | The doctrine states honestly that `ENTROPIC` and `INVERTED` have no filed example and why the class is canonical; writing one is a creative act, not a repair |
| R2-10 | Personnel designations used as anomaly designations | **Fixed** | The field is retitled `PERSONNEL FILING:` in all five files, as the review prescribed |
| R2-11 | Figures the memos quote are stale | **Fixed** | The index that carried the wrong count now states its scope and all 128 links resolve |
| R2-12 | A tracked file named `.txt` that no gate can see | **Fixed** | The file is deleted and a new gate counts extension-named files, so the class cannot return unseen |
| B1 | Twin pairing gated for TECH and nothing else | **Open** | `TECH_UNPAIRED_TWINS` is still the only pairing gate |
| B2 | `STORY_TWIN_WORD_DRIFT` cannot see content drift | **Open** | The threshold is still 10% of word count |
| B3 | `md_to_txt.py` cannot produce the layout the repo uses | **Fixed** | It now knows six sibling-folder twin shelves |

**Review 3**

| Ref | Subject | Status | Basis |
|---|---|---|---|
| R3-01 | `FILE METADATA` at 30/30 in GOI and 5/79 in anomalies | **Fixed** | GOI 30/30; anomaly records 124/124 with 4 declared exemptions |
| R3-02 | The site and floor layer is canon-perfect | **Fixed** | Every site's cited floors match the folders on disk |
| R3-03 | TECH numbering and parentage are exact | **Fixed** | 137 `TECH-ACT` numbers, 0 gaps; 23 GOI parents, 0 orphans |
| R3-04 | One orphaned designation, `UFD-NB-004` | **Fixed** | Now a filed primary record with both editions; the transformation dossier was renamed to the verified `AFD-NB-004` |
| R3-05 | Two real dangling citations | **Fixed** | The memo points at a document that exists; the guide marks its worked exemplar as an example |
| R3-06 | Two "Working Files" folders, and documents with no twin | **Open** | 2 folders; 14 working documents with no twin; 1 personnel file with no `.md` twin |
| R3-07 | The MEW cluster sits in the record folder | **Open** | 6 editions of 3 ephemera still outside a log |
| R3-08 | A question, not a defect — O5 seat 2 | **Open** | The doctrine still names no seat count or roster |

---

## 3. What the numbers mean, and what they do not

**31 fixed** means each finding was measured and the measurement shows the defect is gone. **13 open** means the
defect is still there and is described by a specific measurement. **2 partial** means the substance was addressed and
part of the finding survives — those are recorded as partial rather than folded into either neighbour, because the
honest reading is neither. **2 false** means the finding does not describe the corpus as it stands.

Two findings are false, and both are the same species: a tool that read a backticked code span as a live link.
`[Short Name](GitHub blob URL)` and `readme.md` appear in the Patch Saver, but both are inside backticks, describing a
convention rather than asserting one. The gate that the second names accepts `readme.md` in `corpus_numbers.py`, so no
404 is possible. This repository has a documented history of false findings and a recorded practice of retracting
them; a retraction is a repair too, and these two are recorded as such rather than counted as defects that are still
open.

**No finding is claimed closed because the operation that would close it was executed.** The five doctrine pairs
exist, so F-01 is closed; the crosswalk is written, so R2-08 is closed; but the crosswalk is not credited with closing
anything in Reviews 1 or 3, and the story drift, the archive drift, the unpaired twins and the rest are reported as
open because they are open.

**Six findings were closed in this pass, and each one was closed by a repair with a measurement behind it.** R2-05 is
one character in the root README. R2-12 is a twelve-byte file that held the word `PLACEHOLDER` and was invisible to
every suffix-matching tool in the suite; it is deleted and a new gate counts the class. F-22 is two example filenames
in the BOOK that named dossiers nobody could find, now pointing at dossiers that exist. R3-05 is a memo that cited a
record nobody had filed, now pointing at a document that exists, and a worked exemplar in the generation guide, now
marked as an exemplar. R2-10 is a personnel code sitting in the record's `DESIGNATION` field, now retitled
`PERSONNEL FILING:` as the review prescribed. F-16 is two spelling rules that were half-stated, now stated in full,
with the one class of violation that can be checked mechanically now checked.

**Two of those repairs were made permanent by a gate rather than by a hope.** `EXTENSION_NAMED_FILES` counts files
whose entire name is an extension, which is the shape that hid the `.txt` dotfile from every other gate in the suite.
`REDACTED_VALUE_SPACING` counts redacted field values written in the name form instead of the value form. Both fire in
the gate audit, which proves they are not blind.

**The scopes are the ones the findings used.** A count under a different scope is not the same finding, so each
measurement uses the scope its own review used. The record population is the one `corpus_numbers.py` defines: a
document that states a `CONTAINMENT CLASS` value rather than an option list, which is 128 editions, of which 4 are
exempt on grounds the document itself declares and 124 are required to carry the fields. Those 124 are the 124 of 124
that carry `FILE METADATA` and `BOX CLASS`.

**Two scopes are excluded, and both exclusions are load-bearing.** The ledger and the research folder are excluded
from the citation and marker scans, because a working record that says what it repaired has to name what it repaired;
a reader-facing archive document never quotes a defect it still has. And a token written inside backticks is a
quotation of a form rather than a live instance of it. Both rules were learned the hard way in this pass: the first
version of the instrument reported F-17, F-18, F-21 and R3-05 as open against the very documents that had recorded
those findings, and a scanner that reads the report instead of the archive is measuring nothing.

---

## 4. What is still open, grouped by what it would take

**One-line fixes.** R3-08 is one sentence in the internal-structure doctrine recording the Council's seat convention.
The review suggests the wording: *"the Council sits thirteen; only seats 1, 3, 4 and 7 appear in open records."* It
needs an owner ruling on the number, because thirteen is the reviewer's proposal, not a recorded fact.

**A stated rule, then the corpus.** OD-2 needs one sentence per archive header saying whether the archive is frozen or
mirrored, and F-08 then follows from whichever way it goes. F-15 needs the dossier-clearance rule stated in the
log-categories doctrine, and then one of the two `AFD-SU-855` files aligned to it. R2-06 needs the Fracture table
extended with `BL` or the demonstration file re-coded, and the 09-08 notes are explicit that this is a question for
the owner rather than a repair.

**A pass over one tree.** F-09 is the story twins: 15 of 17 live editions drift, the index at 6.29% and the manuscript
at 6.04%. B2 is why nobody notices — the gate fires only above 10% of word count.

**Gates that do not exist yet.** B1 asks for pairing gates outside TECH. The corpus now contains at least one `.txt`
with no `.md` twin outside the trees that were swept, which is the symptom B1 predicted.

**Structural moves, each with a named destination.** F-14's two profile files and R3-07's three MEW ephemera want
`Personnel Records/` and a log dossier respectively. R3-06 wants one of the two "Working Files" folders renamed. F-12
and F-10 want a folder-renaming commit and a normalised doctrine set.

**Owner decisions, still unmade.** OD-1, the dating rule for imported crossover files, is recorded nowhere and 73
files still carry 2026 dates. OD-2 is above. These are not defects; they are rules that need choosing.

**Work that is writing, not repair.** R2-09's two unused containment classes would be closed by filing one record that
exercises each, and the review's own 09-08 notes call that *"optional future work."* The doctrine already states the
honest position — that the class is canonical and no open file carries it — so what remains is a creative act, and it
is recorded as partial rather than taken unilaterally.

---

## 5. Where the measurement lives

`_ARCHIVE-OPS/tools/measure_review_findings.py` measures all 48 findings and prints one line each. It is the
instrument behind every status in this memo, and it is reproducible:
`python3 _ARCHIVE-OPS/tools/measure_review_findings.py`.

Its rule is that a failed measurement is not a pass. A finding whose instrument raises is reported as `ERROR`, not
`FIXED`. It reports `FALSE` as a distinct status, because a finding that does not describe the corpus should not be
counted as an open defect.

---

## 6. Adjacent measurements, recorded for the owner

**The review's own instrument still reads clean.** `ci_check.py` reads 46 defect keys at 0. `gate_audit.py` reads 47
gates tested, 47 fired, 0 blind. `validate_goi_register.py` reads 30 register rows, 30 dossiers, 44 reserved numbers,
330 field comparisons, 0 problems. `corpus_numbers.py` reads `ANOMALY_RECORD_BOX_CLASS_MISSING` 0,
`ANOMALY_RECORD_FILE_METADATA_MISSING` 0, `ANOMALY_RECORDS_WITH_CONTAINMENT_CLASS` 128,
`ANOMALY_RECORDS_METADATA_EXEMPT` 4, `TECH_UNPAIRED_TWINS` 0, `EXTENSION_NAMED_FILES` 0, `REDACTED_VALUE_SPACING` 0,
`PATCH_SAVER_ENTRIES` 148.

**Two gates are new in this pass.** `EXTENSION_NAMED_FILES` counts files whose whole name is an extension — the shape
that hid `_ARCHIVE-OPS/STORY WRITING RULE/.txt` from every suffix-matching tool in the suite, including the one that
counts the corpus. `REDACTED_VALUE_SPACING` counts a redacted field value written in the name form, which is the
confusion the second fixed spelling rule exists to prevent. Both are enforced by `ci_check.py` and both fire in
`gate_audit.py`.

**Live figures** for the labels the memos carry: `DOCUMENT_COUNT` 1227, `PATCH_SAVER_ENTRIES` 148,
`STORY_CHAPTER_MD_FILES` 14, `ANOMALY_FILES` 363. `DOCUMENT_COUNT` rose by three because the three original reviews
are now filed in the research folder, where they are counted but never cited.

**Operation 4, the crosswalk, stands.** 242 of 242 technology index blocks carry exactly one Markdown link and one
plain-text link; 242 of 242 plain-text blocks carry both markers; the Master Index carries 50 Markdown links and 50
plain-text links; 599 links resolve. R2-08 was already satisfied before the crosswalk was written — every catalog item
already carried its record id in the same entry, and all six of the review's own examples resolve. The crosswalk added
the second edition to each entry and the folder README's worked example; it did not create the crosswalk, and this
memo does not credit it with closing R2-08 on its own.

---

## 7. Scope note — what this memo does not claim

- It does **not** claim that everything is fixed. Thirteen findings are open, two are partial, and three owner
  decisions are unmade.
- It does **not** treat the completion of any operation as proof that a finding is closed. Every status in section 2
  is a measurement, and the instrument that produced it is named in section 5.
- It does **not** count the two false findings as open defects. They are recorded as retractions.
- It does **not** claim the review's *conclusions* are right. Review 3 argued that the defects are concentrated in the
  anomaly branch and that the other three branches are clean. That is now supported by measurement — 10 of the 13 open
  findings sit in one named tree (four in the anomaly tree, three on the doctrine shelves, two in the story shelf and
  one in the Working Files), while three are cross-cutting — but Review 3's forward-looking claim that the technology
  branch is "the most mechanically sound part of the corpus" is a judgement the reviews themselves marked as
  structural-only, and it is not repeated here as a finding.
- It does **not** extend to the material the reviews said they had not read line by line: the bodies of the 30 GOI
  dossiers, the 242 technology records, the 46 floor dossiers, and the 12 story chapters against
  `05-ACT_Continuity_Policy`. Those remain unread, and no finding about them is claimed either way.

---

## 8. The verification run

Every figure in this memo was measured on 2026-11-23 against the working tree.

| Instrument | Result | Exit |
|---|---|---|
| `measure_review_findings.py` | 48 findings measured: 31 fixed, 13 open, 2 partial, 2 false | 0 |
| `ci_check.py` | 46 defect keys checked, all read 0 | 0 |
| `gate_audit.py` | 47 gates tested, 47 fired, 0 blind | 0 |
| `validate_goi_register.py` | 30 register rows, 30 dossiers, 44 reserved numbers, 330 field comparisons, 0 problems | 0 |
| `build_tech_crosswalk.py --check` | 0 problems; 242/242 blocks carry both editions | 0 |
| `build_master_index_crosswalk.py --check` | 0 problems; 50 + 50 links | 0 |
| `validate_crosswalk_links.py` | 599 links checked, 0 unresolved | 0 |
| `restore_live_doctrines.py --check` | all four non-GOI pairs rebuild byte-identically; nothing written | 0 |
| `engine.py` self-test | box renderer, Markdown table renderer, converter, width gate all pass | 0 |
| `git diff --check` | clean | 0 |

---

## 9. What is required to close the remaining gap

Nothing further is required to obtain the findings: all three reviews are held, filed, and measured. What remains is
work, not sourcing. Thirteen findings are open, two are partial, and two owner decisions are unmade. Section 4 groups
them by what each would take, so the next batch can be chosen rather than derived.

Two of the three owner decisions are now moot in a different way. OD-3 was answered by the record sweep that already
ran, and this pass measured it. OD-1 and OD-2 are the two that still need the owner, and each one unlocks a finding
that cannot be closed without it: OD-2 decides whether F-08 and F-10 are repairs or documentation, and OD-1 decides
whether the 73 files carrying 2026 dates are correct.

---

*Written 2026-11-23. This memo's prose is wrapped to the research folder's 118-character width by
`_ARCHIVE-OPS/tools/wrap_research_memo.py`, which refuses to write if any word changes and is idempotent. The three
original reviews are filed beside it as `2026-11-14_A.C.T._Repository_Fix_List_Review_1.md`,
`2026-11-14_A.C.T._Repository_Review_2.md` and `2026-11-14_A.C.T._Repository_Review_3.md`. Sources: the three reviews;
`_ARCHIVE-OPS/RESEARCH FOLDER/2026-11-21_GOI_Registry_Assessment_R2_01.md`;
`2026-11-21_Box_Class_And_File_Metadata_Record_Sweep.md`; `2026-11-21_Record_Sweep_Diff.md`;
`_ARCHIVE-OPS/PATCH SAVER/Technology_Phase_Patch_Saver.md` entries 145, 146, 147 and 148; and the tools under
`_ARCHIVE-OPS/tools/`.*
