# 2026-12-06 — the core-universe proofreading and continuity review, assessed against the working tree

**Question put:** read the new proofreading and continuity preview independently, reproduce every observation against
the current checkout, preserve intentional ambiguity and institutional misinformation, and separate confirmed defects
from open questions. **Answer:** the preview is
**mostly sound, and two of its six confirmed findings are already wrong about the corpus**. Its automated figures are
stale, one of its two ITHYOS observations is not a defect at all, one of its two ITHYOS observations is a different
defect than it describes, and it missed two real defects that the same files contain. Four fixes were applied. Five
questions are left for the owner, because each of them would change canon hierarchy, archive drift, title authority or
in-world voice.

**The measurement:** **73 findings** across all seven reviews — **51 fixed, 17 open, 2 partial, 2 false, 1 stale**.
The first 48 are Reviews 1, 2 and 3 and they did not move: 31 fixed, 13 open, 2 partial, 2 false. Review 4 adds 15
findings: 11 fixed, 3 open, 1 stale. The fresh review of `42a8054` adds 5: 5 fixed, 0 open. Its assessment is
`2026-12-06_Fresh_Review_42a8054_Assessment.md`. The site and floor review of `1895c3b` adds 2: 2 fixed, 0 open. Its
assessment is `2026-12-07_Site_and_Floor_Review_Assessment.md`. The History BOOK layout pass adds 3: 2 fixed, 1 open.
Its assessment is `2026-12-08_History_Book_Layout_Assessment.md`.

**Two of the five questions this memo originally put to the owner were not questions.** The corpus answered both, and
the answers were sitting in files the preview never opened. That is recorded in section 2.7 rather than quietly
dropped, because a finding escalated to the owner that the corpus had already settled is a finding this pass got
wrong, and the correction is part of the result.

---

## 1. The review, and what has changed underneath it

The preview is filed as `2026-12-06_A.C.T._Core_Proofreading_Continuity_Review.md`, byte-identical to the copy
supplied. It was pinned to commit `9b3e887` and it edits nothing. It is a targeted first pass: it sampled records
rather than proofreading the corpus end to end, and it says so.

**Its automated section is stale, and that is not a defect.** It reports 40 tracked defect keys and 39 tested gates.
The instruments in the tree now carry 46 keys and 47 gates, and every one of them reads zero or fires. The preview's
figures describe an older snapshot of the tooling. This is recorded as **R4-15 — stale**, and it is the only finding
in the set that is stale rather than open or closed.

**Its own caveat is the part that matters**, and it was taken seriously: *"a passing audit does not prove every
cross-reference or fact is correct."* The policy's code-fenced paths are not covered by any link gate in the suite, so
every path the continuity policy names was resolved against the filesystem directly, one at a time.

---

## 2. The review's six confirmed findings

### 2.1 Part-series directories — confirmed, and fixed (R4-01)

The policy named `A.C.T Universe Document/A.C.T .md Document/Part/` and `.../A.C.T .txt Document/PART/`. Neither
exists. **The preview was right to say the answer was not simply "the series does not exist."**

The series does exist — in the repository's own history. The previous layout held seven Markdown Part files and their
plain-text twins:

| Part file | Now carried by |
|---|---|
| `ACT_Universe_Part_1_Overview` | `ACT_Facility_Archive_Overview.md` |
| `ACT_Universe_Part_1_Overview_Document` | `ACT_Facility_Archive_Overview.md` |
| `ACT_Universe_Part_2_Internal_Structure_and_Reality_Doctrine` | `ACT_Internal_Structure_and_Reality_Doctrine.md` |
| `ACT_Universe_Part_3_Anomaly_Classification_Manual_and_File_Standard` | `ACT_Anomaly_Classification_Manual.md` |
| `ACT_Universe_Part_4_GOI_Registry_Rival_Powers_and_External_Threat_Doctrine` | `ACT_GOI_Registry_and_External_Threat_Doctrine.md` |
| `ACT_Universe_Part_5_History_of_ACT_First_Deployment_and_the_ABYSS_Origin` | `ACT_Historical_Origin_and_Abyss.md` |
| `ACT_Universe_Part_6_Facility_Divisions_Personnel_Roles_and_Operational_Life` | `ACT_Divisions_Personnel_and_Operational_Life.md` |

The correspondence is not a guess. Each old Part file's body was measured for containment in the file that now carries
its subject: **100%, 77%, 98%, 99%, 94%, 98% and 99%** of the paragraphs, respectively. The series was consolidated
into the root doctrine files during the move to the current layout, and the policy was never updated to say so.

*Corrected 2026-12-06.* These figures were first measured before this pass's own repairs to the two doctrine files
they depend on, and they were quoted rather than computed. The measurement is now live — the instrument resolves the
last commit that still held the Part directory and measures each file against its successor — so the two figures that
moved, the Anomaly Classification Manual and the GOI Registry doctrine, moved because those files were edited, not
because the measure was wrong. See `2026-12-06_Fresh_Review_42a8054_Assessment.md`, section 8.

**Fixed.** Section 2.2 of the policy, in both editions, now states that no Part folder is filed, names the six files
the material now lives in, gives the one-to-one correspondence in prose, and says where a Part document written in
future belongs. It also separates the thing from its namesake: the Complete Designation and Class Reference carries
numbered divisions `PART I` to `PART IV`, which are **sections of one file**, not a series of files, and are a
different thing from the Part series.

### 2.2 ITHYOS measurements — half confirmed, half already explained (R4-02, R4-14)

The preview reported that the source records and their archive copies differ in evidentiary precision, and asked
whether the weaker estimate is intentional drift, warning against silent normalisation.
**The warning was right, and one of the two pairs needs nothing at all.**

**The modern pair is not a defect (R4-02, fixed).** The live record resolves the archive's `F-xxxx` to `F-1` and says,
in its own text, that *"the shorthand F-xxxx is used in drafts where the precise floor has not been declassified."*
The live record is a strict superset of its archive: it adds `BOX CLASS: Unclose`, `SITE TYPE` and
`JURISDICTIONAL AUTHORITY`, and it explains the archive's floor shorthand in place. That is documented drift, not
drift that went unnoticed, and the archive keeps its value as evidence of the pre-declaration state. The control that
settles it is the intake record: its live file and its own archive state the measurement in the same words.
**Nothing was normalised.**

**The vault pair is the one thing nothing explains (R4-14, open, owner decision).** Three formulations of the ENTITY's
measurement exist in the corpus. Thirteen files carry the precise one, with the measured-up-to and minimum-total
distinction. The superseded one is "estimated at approximately 10 kilometers".
**Four files carry it, and all four are archive editions**: the vault and modern archive pairs, in both editions. The
vault archive is the archivist's later rehousing of the raw vault document. It adds the archive wrapper, a
`Classification Era` line and an explanatory note, and in the same pass it **simplifies** the measurement sentence. A
snapshot preserves wording; a rehousing may rewrite it. Both formulations say the same thing about the world — about
ten kilometres, partial, inferred and uncertain — so this is not a contradiction. But the archive declares nothing,
and section 2.3 of the continuity policy holds that unplanned drift is a maintenance issue until Central Archive
declares the drift intentional.

**This cannot be closed without OD-2.** The unmade owner decision from Review 1 is whether archives are *frozen* or
*mirrored*. The modern pair already answers part of it: the archive is demonstrably **not** a mirror, because it omits
three fields the live file carries. If archives are frozen snapshots, the vault archive's simplification is a
legitimate earlier editorial state. If Central Archive intends archives to mirror their sources, the vault archive
needs its sentence aligned — and so would the modern archive's missing fields.
**The owner is asked to settle OD-2, and R4-14 closes with it.** Nothing was normalised in the meantime.

### 2.3 ITHYOS title status — the corpus answers it (R4-03, closed)

`Title II: ITHYOS, The World-Sleeper` and, five lines later, `Unauthorized Interpretive Title: The World-Sleeper`.
Present in all four editions of the vault record. The preview's caution was right — a title can be recorded as an
alias while it remains unauthorized — but the preview read the record in isolation, and the corpus is not silent about
the title.

**Three things settle it, and none of them is in the record the preview quoted.**

1. **The doctrine quotes the title block verbatim.** The Anomaly Classification Manual, in both editions, prints
   `Title I: The Slumbering Serpent God` and `Title II: ITHYOS, The World-Sleeper` — once for the vault record
   `ENTITY-000` and once for the modern record `AFD-CH-000` — and calls the vault document *"the historical beginning
   of A.C.T anomaly doctrine."* The Complete Designation and Class Reference quotes the same compound title in prose,
   in both editions. The compound title is the corpus's own, quoted three times by the governing doctrine.
2. **The compound is the house pattern, not an ITHYOS quirk.** Three subjects carry a `NAME, GLOSS` Title II:
   `NEMNOLIA, THE GOLDEN VEIL`, `KAZUMI MORI, THE TEMPLE-KEPT FOX`, and `ITHYOS, THE WORLD-SLEEPER`. The four modern
   and intake editions carry the identical title pair as the vault record and carry **no** unauthorised flag at all.
3. **The flag is doing a job, and only that document uses it.** `Unauthorized Interpretive Title` appears in the
   pre-anomaly-era vault record and nowhere else in the corpus. That record is the one that has to settle what the
   entity was called before there was a naming doctrine, so it catalogues every name — provisional, recovered,
   unauthorised — where a modern record simply states the title.

So the reader is not left guessing. The title of record is the compound, the doctrine says so, and the vault record's
extra line records that the gloss may not stand alone as the entity's name.
**There is no contradiction, no title- authority question, and nothing was changed.**

### 2.4 Modern Markdown anomaly editions — confirmed, and fixed (R4-04)

The policy's anomaly listing named the modern plain-text shelf and not the modern Markdown shelf. Confirmed.

**Fixed.** Section 2.4 of both editions now names `Anomaly Modern md/` and states the relationship: the two shelves
are the same records in different editions, not two canons, and **pairing is not assumed complete**. That last clause
matters, because it is what the corpus actually is — see R4-13 below.

### 2.5 "A AATSL installation" — confirmed, and fixed (R4-05)

Confirmed in both editions of the staging-lock record, which also carries the plain-text twin. **Fixed** to "An AATSL
installation" in both. The preview's alternative, "an installation of the AATSL system", was not used: the record
already treats AATSL as an initialism elsewhere, and the minimal correction keeps the sentence's register.

### 2.6 Out-of-world production language — confirmed, and much broader than reported (R4-06, open, owner decision)

The preview raised two records as examples of an Archive Note that sounds like repository production history rather
than a Facility fact. **The pattern is not two outliers.** The phrase appears in **92 of 244** technology records and
in **92** plain-text twins. It is a house convention across the shelf, and fixing the two examples would have left the
same voice in ninety more records.

The preview itself classes this as an editorial voice question rather than a canon error, and that is how it is
recorded. **Nothing was changed.** The owner decides whether the technology records are wholly in-world. If they are,
the fix is an archive-relevant introduction for all 92, and the ordinal in each line — "the one-hundred-twenty-fifth
main A.C.T technology" — has to be checked against what it was counting before it is asserted as a chronology. If the
repository wants a mixed editorial voice, the sentence stays and the finding closes as a decision rather than a
defect.

---

## 2.7 Two findings that were not questions at all

This memo's first draft put five questions to the owner. Two of them were answered by the corpus, in files the preview
never opened, and this pass had not looked. Both are recorded here rather than quietly dropped.

**R4-03, the ITHYOS title.** The Anomaly Classification Manual quotes the vault record's title block verbatim and
calls that document the beginning of A.C.T anomaly doctrine. Section 2.3 has the three pieces of evidence. The
compound title is canonical, the modern records carry it unflagged, and the unauthorised-gloss line is unique to the
one pre-doctrine vault document that has a reason to catalogue names. **No owner ruling was needed.**

**R4-13, the unpaired log dossier.** The Markdown Log shelf README states the 55-and-54 counts. The exception is
documented in the shelf that would otherwise look incomplete.
**No owner ruling was needed, and nothing was authored.**

The lesson is worth stating plainly, because it is the same lesson the review itself taught:
**a record read in isolation is not the corpus.** The preview read the vault record without the classification manual,
and the Log shelf without its README. Both readings produced a real observation and a wrong conclusion, and both
conclusions were this pass's, not the preview's. The instrument now measures these closures rather than asserting them
— R4-03 checks that the doctrine quotes the title pair, that the modern editions carry it unflagged, and that the flag
is used only by the vault record; R4-13 checks the shelf README's stated counts against the shelf.

---

## 3. The five connections the preview checked

| Ref | Connection | Result |
|---|---|---|
| R4-07 | NEMNOLIA → amnestics → technology | **Coherent.** The bloom record, the 004-series amnestic archive and the refined sap record all name `AFD-NB-004` and the same derivation. |
| R4-08 | NEMNOLIA → main story | **A preserved mystery.** The legacy bloom record keeps its detection and verification dates restricted and its discovery location redacted, so the story's clue ahead of the official discovery contradicts nothing. |
| R4-09 | Water Jug → NEMNOLIA → Site-04 → 1952 | **Open question. Not a proven conflict.** See 3.1. |
| R4-10 | ABYSS terminology | **The three terms coexist, and the corpus says so itself.** See 3.2. |
| R4-11 | Lullaby Works | **No contradiction.** The record states its positive alignment and, in the same breath, that alignment is not a declaration of safety, which is what the root README's distinction between alignment and adversarial status requires. |

### 3.1 The Site-04 question — what the records actually say (R4-09, open, one fact to confirm)

The preview was careful and was right to be careful: *"Open question, not a proven conflict."* The evidence in the
current checkout is as follows.

- The water jug record states that during the Great Drought of 1952 the jug maintained
  **the primary NEMNOLIA bloom at Site-04** when local water lines failed.
- The legacy bloom record states `LOCATION: [ REDACTED BIOLOGICAL SITE ]` and
  `CONTAINMENT SITE: Primary Facility / North Wings / Bio-Containment Cultivation Chamber`. The discovery site is
  redacted; the North Wings are where the bloom is held now, not where it was found.
- Site-04's own dossier **never names NEMNOLIA**. It describes a reserve grown out of remote field enclosures around
  anomalies that could not be moved, and it lists "expansion of enclosure sector capacity for incoming biological
  transfers" as a projected priority.

**One reading fits every record**: the bloom grew at Site-04 and was later brought to the Primary Facility.
**No record states that transfer**, the discovery site is redacted, and nothing says how many blooms there are — the
refined sap record refers to a *source bloom batch code*, which is consistent with one plant harvested repeatedly and
with several plants alike.

**Nothing was changed and no connective history was invented.** The owner is asked to confirm placement, number of
blooms and chronology. If the answer is that the bloom was at Site-04 and was relocated, the two records can be
linked; if it is that the water jug's note names a different plant, the jug note needs no change at all and the
redaction is doing its job.

### 3.2 ABYSS terminology — the corpus already resolves it (R4-10)

The preview asked that the historical term not be renamed automatically, and that is the right instinct.
**No rename happened**, and nothing needed to change, because three separate documents already agree:

- The root README states that the ABYSS is **below** the numbered floor system, that floors run from `F-1` upward, and
  that below `F-1` only the ABYSS access route continues.
- The junior handbook calls it the *Abyssal Floor* and the historical archive calls it the *ABYSS Floor* — informal
  and historical names for the same stratum.
- The modern ITHYOS record defines it in its own text as *"a non-standard terminal containment stratum beneath F-1"*.

The preview's condition — that the terms can coexist if "Floor" is a historical or informal name rather than a
numbered floor — is satisfied by the corpus itself. No clarification was written, because the clarification already
exists.

---

## 4. Two further findings the preview did not report

### 4.1 A third dead path in the same policy (R4-12, fixed)

The preview found the two dead Part paths in the policy and checked other path listings.
**A third dead path sits in the same file, in section 2.12**: both editions pointed at
`A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/STORY/`, a folder that has never existed.

**Fixed.** The non-core tales are filed at the top level of the four anomaly shelves, not in a folder of their own —
`The Long Commute to Nowhere` names itself a side tale and `The Countess of Horn` presents itself as a secret
chronicle. Section 2.12 now lists the four shelves, says so in prose, and records that the folder it used to name was
never there.

**After the fix, every repository path the policy names — 21 of them, in both editions — resolves.** That is measured
by the instrument, not asserted here.

### 4.2 The one unpaired modern log dossier is already accounted for (R4-13, closed)

In the modern tree, **54 of 55 log dossiers are paired** across the two shelves. One is not: the `[BLANK]`
communication and internal correspondence dossier for `ANM-BL-BL-XXXX` exists in the plain-text shelf and has no
Markdown edition. Its primary record is paired in both shelves.

**The corpus already records this.** The Markdown Log shelf README states that there are *55 source log records across
11 shelves; 54 have Markdown editions*, and the shelf's eleven per-category counts match the plain-text shelf exactly.
The unpaired record is the exception the README already accounts for. It is a documented state, not a gap, and it was
never a question.

The legacy shelf is a different matter and **not** a gap either: it holds 29 log dossiers with no Markdown edition at
all, and that is exactly how the root README describes the shelves — anomaly records live in the modern plain-text
shelf and the two legacy folders, and the modern Markdown shelf holds the *modern* Markdown editions.

**Nothing was authored.** Writing a Markdown edition of a sovereign-anomaly dossier whose every substantive field is
`[ BLANK ]` is a content addition, not a mechanical repair, and it would add a designation to a shelf README that
currently names only categories. The exception is already on the record.

This one was briefly reported as a defect. It is not: the README had already accounted for it, and this pass had not
read the README. Section 2.7 records the correction.

---

## 5. The complete matrix

### 5.1 The shape of it

| Status | Reviews 1–3 | Review 4 | Fresh review | Site review | Total |
|---|---|---|---|---|---|
| Fixed | 31 | 11 | 5 | 2 | **49** |
| Open | 13 | 3 | 0 | 0 | **16** |
| Partial | 2 | 0 | 0 | 0 | **2** |
| False | 2 | 0 | 0 | 0 | **2** |
| Stale | 0 | 1 | 0 | 0 | **1** |
| **Total** | **48** | **15** | **5** | **2** | **70** |

### 5.2 Every open finding, and what each one would take

**Owner decisions — three from this preview, three carried over.**

| Ref | Subject | What the ruling decides |
|---|---|---|
| R4-06 | Production language in 92 archive notes | Whether the technology records are wholly in-world. Decides 184 lines in 184 files. |
| R4-14 | The vault archive's simplified measurement | Whether archives are frozen or mirrored — this is **OD-2**, and it closes with it. |
| R4-09 | The water jug's Site-04 bloom | One fact, not three: whether the 1952 Site-04 bloom is the plant now held in the Primary Facility's North Wings. The corpus redacts the discovery site, so no amount of reading will close it. |
| OD-1 | The dating rule for imported crossover files | Still unmade. 73 files carry 2026 dates. |
| OD-2 | Whether archives are frozen or mirrored | Still unmade. It gates **F-08**, **F-10** and now **R4-14**. |
| B1 | Pairing gates outside the technology tree | Still unmade. |

**R4-09 is a fact to confirm rather than a decision to make.** The bloom's discovery site is redacted and its
detection and verification dates are restricted, so it is one question with one answer.

**Findings that need work, not a ruling.** F-09 and B2 are the story twins — 15 of 17 live editions drift, the index
at 6.29% and the manuscript at 6.04%, and the gate only fires above 10% of word count. F-12 and F-10 want folder
renames. F-14's two profile files and R3-07's three MEW ephemera want `Personnel Records/` and a log dossier. R3-06
wants one of the two Working Files folders renamed. F-15 needs the clearance rule stated in the log-categories
doctrine and then one of the two disagreeing dossiers aligned to it. **R5-05** was the fresh review's: a list in the
History BOOK had lost the marker on four of its six entries. It was confirmed by hand and left open while the class it
belongs to could not be counted. It is now closed — see section 5.5.

**Partial.** R2-06 needs the Fracture table extended with `BL` or the demonstration file re-coded, and the notes are
explicit that this is a question for the owner. R2-09's two unused containment classes would be closed by filing one
record that exercises each, which is a creative act and is recorded as such rather than taken unilaterally.

**False.** F-17 and F-18 are the same species: a scanner that read a backticked code span as a live link. Both are
recorded as retractions.

**Stale.** R4-15 is the preview's own automated counts. The instruments have grown; the corpus has not regressed.

### 5.3 What was fixed in this pass

Four repairs, each in both editions where an edition exists, each with a measurement behind it:

1. **R4-05** — the article in the staging-lock technology record and its plain-text twin.
2. **R4-01** — section 2.2 of the continuity policy, both editions: the Part series' consolidation, the six files it
   lives in, and the distinction from the `PART I`–`PART IV` divisions.
3. **R4-04** — section 2.4 of the continuity policy, both editions: the modern Markdown shelf, and the rule that
   pairing is not assumed complete.
4. **R4-12** — section 2.12 of the continuity policy, both editions: the dead `STORY/` path, replaced by the four
   shelves where the tales are actually filed.

Two findings were closed **by measurement rather than by repair**, and nothing in the archive was changed for either,
because there was nothing to change. R4-03 is closed because the doctrine quotes the vault record's title block and
calls it the beginning of A.C.T anomaly doctrine. R4-13 is closed because the Markdown Log shelf README states the 55-
and-54 counts that account for the one unpaired dossier. The instrument measures both closures, so neither can quietly
reopen.

One backstage repair, with no effect on the corpus: the 2026-11-23 status memo carried three stale figures in its
narrative — "25 fixed / 19 open" in section 3, "nineteen findings are open" in section 7, and "14 of the 19" in the
tree breakdown — left over from the draft before the six repairs closed. They now read 31, 13 and 10 of the 13, which
agree with that memo's own header and verification table.

### 5.4 What was deliberately preserved

| Preserved | Where | Why |
|---|---|---|
| Intentional institutional misinformation | The legacy bloom record's restricted detection and verification dates and redacted discovery site | The story's clue ahead of the official discovery depends on it. |
| Archive drift | The modern ITHYOS archive's `F-xxxx` and weaker measurement | The live record documents the declassification in its own text; the archive is evidence of the pre-declaration state. |
| Narrative mystery | The water jug's Site-04 note | No record contradicts it; no record corroborates it either. |
| The vault record's title block | All four ITHYOS vault editions | The corpus settles it (section 2.3), so there was nothing to correct. |
| The out-of-world voice | 92 technology archive notes | An editorial voice decision, not a canon error. |
| Historical naming | "ABYSS Floor", "Abyssal Floor" | The corpus already defines the relationship, in the README's own words. |

---

### 5.5 The marker sweep, and the false positives the history found in it

The list-marker sweep repaired **223 mixed list blocks over 531 marker lines in 116 files**: every list that opened
with a hyphen bullet and continued with an em dash, which Markdown renders as one real item followed by a paragraph.
The corpus now reads zero mixed blocks across 1,193 files.

A sweep that rewrites 531 lines by pattern needs to be checked against something stronger than a pattern. The
repository keeps its own history, and the history records what the author wrote before a later pass introduced the em
dashes. So every converted line was looked up by its text in the tree of the session base commit, the last commit
before this branch's own work began. `adjudicate_markers.py` does exactly that and reproduces the verdict:

| Verdict | Lines | Meaning |
|---|---|---|
| RESTORED | 502 | The same text was a hyphen bullet at the base, so the sweep put back the marker the author had written. |
| BASE-EM-DASH | 0 | The base itself carried the em dash. There were none. |
| NOT-AT-BASE | 29 | The text was not a bullet line at the base, so the base cannot settle it and the line is read by hand. |

Twenty-seven of the twenty-nine hand-read lines were genuine list items — the carriage list in the Infinity Train
record, the correction events in the Goat Man record, the special-skills list in the Aris Thorne biography, the
sub-site network in the anomaly-generation guide, the compound reference list in the History BOOK, and the lifecycle
and hazard-tag lists in the anomaly-classification archive and its plain-text twin. Two were false positives, and both
were repaired:

- **The Designation and Class Reference, plain-text edition.** The em dash there was a separator inside a single
  bullet — `Sealed — closed by authority and not to be opened without higher clearance` — and the sweep had turned it
  into a second bullet, which broke the sentence. The bullet is now wrapped so the separator never opens a line.
- **The GOI folder README.** The em dash separated a link from its description. It is now an indented continuation of
  the link bullet, which is the form the same list already used two items below it, and the two entries that had lost
  their bullets entirely during the rewrite were given them back.

Four further repairs came out of the same reading:

1. **R5-05** — the History BOOK's opening list of signs is a list of six marked entries again, not three bullets
   followed by a run-on paragraph.
2. **The anomaly-classification archive, Markdown edition** — the Registry Band block is six bullets. Five of its six
   entries had lost their markers and the sixth had been left as an em dash, so the block rendered as one paragraph.
3. **The anomaly-classification archive, plain-text edition** — the lifecycle list is seven bullets, with `EXPLAINED`
   split out of the end of the `NEUTRALIZED` line where the wrap had run it together.
4. **The story archive, Markdown edition** — the third central mystery question is an explicit bullet, so the Markdown
   edition and its plain-text twin now both carry seven questions.

Two parity items were settled as well. The live GOI doctrine's "this prevents A.C.T from confusing" list was a single
bullet with an em dash in the middle of it — an artefact of the archive's em dash before the sweep restored the
archive's own two-item form. The live edition now reads as the archive reads, and its plain-text twin was rebuilt from
it. The Abyssal Archive Dossier's plain-text edition had no word-count header where the Markdown edition carries one;
it now carries the same note, naming the same two measured figures.

**The class R5-05 belongs to is still not counted, and no figure is claimed for it.** A line whose marker was dropped
is indistinguishable from a wrapped continuation, so a pattern scan over the base tree finds 522 candidates across 134
files — and most of them are not defects at all: headings that were once bullets, and field-header tables. The three
instances named here were read by hand and repaired by hand. The wider class is recorded, not measured.

**It is not confined to other files, and this pass did not pretend to close it.** The History BOOK and the
anomaly-classification archive each hold further lists whose markers were dropped by the same later wrap, in the same
chapters as the lists repaired above, and they are left as they are. A precise scan against the base commit finds
them, but it also finds headings that were once bullets, so the count is not a defect count and the repair is not a
finishing touch to this one: it is a separate pass with its own evidence, and the instances that were named here are
the instances that were read.

### 5.6 The site and floor review of `1895c3b` (R6-01, R6-02)

A sixth review came in against `1895c3b`. It was a bounded pass over the five regional sites, the four numbered
sub-sites, the 46 Markdown floor dossiers and the anomaly-to-site connections, and it reported two findings: a
universal floor rule that contradicted the regional floor dossiers, and a repeated site-type label in the anomaly
metadata. It was report-only and it stopped short of changing anything. Its assessment is
`2026-12-07_Site_and_Floor_Review_Assessment.md`.

**R6-01 — the ABYSS rule below F-1 belongs to the main Facility, and it now says so.** The root README and the
designation reference stated that below `F-1` only the ABYSS access route continues, with no site-specific exception,
while four of the nine F-1 floor dossiers say in terms that there is no abyssal access beneath their installation and
describe permafrost, utility routing, island geology or deep-earth sensor arrays instead. The controlling doctrine had
already settled the scope. The breach-response rule in the Anomaly Classification Manual defines F-1 as the deepest
numbered floor of the main Facility, and the historical doctrine places the ABYSS foundation below the main Facility.
The general statement was the wrong side of the record, and the review was right to refuse to decide the question from
the dossiers alone.

Four live statements were narrowed to the main Facility, each in its Markdown edition and in its plain-text twin: the
root README, the universe README, the continuity policy and the designation reference. Each now says that below F-1
the ABYSS access route continues at the main Facility, and that another installation has its own local sub-F-1 works.
Nothing was added to the regional dossiers, no ABYSS route was invented beneath a numbered installation, and no local
utility, permafrost, geological or sensor infrastructure was touched. The ITHYOS seismic dossier was left alone: it is
a Primary Facility record and its ABYSS mentions are already correctly scoped.

**R6-02 — `SITE TYPE` is one exclusive registry class, and the records now follow the registry.** The Global Site
Registry assigns Regional Site to all five numbered installations, and no Primary Site installation is registered at
all, so the classes are exclusive and a record's `SITE TYPE` is the class of the installation named in its own
`CONTAINMENT SITE` field. Every live record that named a numbered regional site and called it a Primary Site was
wrong: **29 modern records and 10 legacy records per edition, 78 records in all** across the four anomaly editions.
Each was corrected to `Regional Site`, with its containment specialisation untouched and its containment designation,
box class and prose left exactly as they were.

The class definitions themselves were not rewritten, because the review did not put them in question. What was
repaired was the prose that could mislead a later pass: the designation reference, the site doctrine, the site
registry standard and the Global Site Registry now state that the classes are exclusive and that the five numbered
installations are Regional Sites, and the passages that called the numbered sites "primary SITES" now say "numbered
SITES" or "parent SITE". The anomaly-generation guide, which is where an AI writing a new record reads its vocabulary,
now says that `SITE TYPE` holds one class, that it is the class of the installation named in `CONTAINMENT SITE`, and
that a numbered SITE is never a Primary Site.

**The instrumentation carries both, and both were proved to fire.** `R6-01` reads the four live floor statements
sentence by sentence and fails if any of them states the ABYSS rule without the main Facility in the same sentence,
and it fails if a floor dossier claims an ABYSS access route of its own. `R6-02` parses the registry rather than a
remembered list, then checks every live `SITE TYPE` field against the class of the installation its own
`CONTAINMENT SITE` names. Each was proved by reintroducing the defect it catches and watching the finding go back to
`OPEN`.

**A second sweep closed the guard-rail gaps the first pass left.** The first pass repaired the documents that describe
the site network. A follow-up sweep found five documents a record is actually written from that did not carry the
single-class rule and could still produce the stale label: the Anomaly Classification Manual's section on site
integration in anomaly files, both anomaly record templates, the site doctrine's Site Type field specification and the
History BOOK's Site Categories section. All five now state it, each in its own vocabulary, and `R6-02` reads all five
and fails if any of them stops. The archived classification manual was left alone, because it is evidence.

### 5.7 The History BOOK, laid out as a book (R7-01, R7-02, R7-03)

A seventh pass was asked to make the explicit `BOOK` file read as a book where that is supportable, and to repair
three named defects in it: the Book V heading that was broken across two lines in the contents and in the body, the
seven letter-suffixed numbers the contents named that no heading in the body carried, and the closing inventory that
had lost five of its thirty-four bullets. Its assessment is `2026-12-08_History_Book_Layout_Assessment.md`.

**The substance needed no work and did not get any.** The book was read end to end first: it already had a title
statement, a compiler's preface, a reader's orientation, a contents, eight Books, fifty chapters and a closing
assessment, and its doctrine is intact. The pass changed its arrangement. The root README's rule that the BOOK is
Markdown-only was left exactly as it was, and no plain-text twin was created.

**R7-01 — the contents is now an index of the book it sits in.** The Book V title is one heading in the contents and
one in the body. The numbers the contents named are in the body: `16A` and `16B`, `22A` to `22E`, `26A` to `26F`,
`27A` and `46A`, with `28A` already a chapter. Where one contents entry had named a group of headings, each heading in
the group took the next number of the same series, because the book already numbers its subsections with letters. The
contents was rebuilt as a linked, nested list, and every link resolves to a heading that is in the file.

**R7-02 — no list in the book has lost an item.** Measuring the closing inventory turned up eighty list items across
the book that had lost their marker to a re-wrapping pass and were read as continuation lines of the item above them.
The wings, the jurisdiction types, the operational doctrine sequence, the threat scale, the fracture index, the box
categories, the log-category selection rule, the site categories and the closing inventory are lists again. The
evidence for what each item was is the compiled source volume held in the repository history, and every affected block
of text in the book today is word for word the block that volume carried. The wording did not move: 24,094 words
before the repair, 24,094 after, and the two sequences are identical once the markers are set aside.

**R7-03 — the same defect is in the rest of the corpus, and it is measured rather than repaired.** The same
measurement over the whole corpus finds 573 list items across 55 files that lost their marker, every one of them
provable by the same test. Nothing outside the History BOOK was repaired in this pass: each of those files has a
plain-text twin, so a repair there is a repair of two files and a re-read of both. That is a separate piece of work,
and it is carried as an open finding rather than folded into a pass that was asked to lay out one book.

**Both new guards were proved to fire.** A marker was stripped from the Recovery Division entry and `R7-02` named it;
the Book V title was split across two lines again and `R7-01` named the heading and the link that stopped resolving.
Both were restored.

---

## 6. The verification run

Every figure in this memo was measured on 2026-12-06 against the working tree.

| Instrument | Result | Exit |
|---|---|---|
| `measure_review_findings.py` | 73 findings measured: 51 fixed, 17 open, 2 partial, 2 false, 1 stale | 0 |
| `ci_check.py` | 49 defect keys checked, all read 0 | 0 |
| `gate_audit.py` | 50 gates tested, 50 fired, 0 blind | 0 |
| `validate_goi_register.py` | 30 register rows, 30 dossiers, 44 reserved numbers, 330 field comparisons, 0 problems | 0 |
| `build_tech_crosswalk.py` | 242/242 technology blocks carry both editions; byte-stable rerun | 0 |
| `build_master_index_crosswalk.py` | 50/50 Master Index entries carry both editions; byte-stable rerun | 0 |
| `validate_crosswalk_links.py` | 599 links checked, 0 unresolved | 0 |
| `git diff --check` | clean | 0 |

**The instrument grew with the review.** Fifteen new measurements were added to `measure_review_findings.py`, and two
of them read the repository's history rather than its files: `part_consolidation_proved()` retrieves each old Part
file from `git` and measures how much of its body the file that now carries its subject contains, which is what turned
"the Part series was consolidated" from a guess into a measurement. It returns *unprovable* rather than *failed* if
the history ever stops holding those files.

*Extended 2026-12-06.* The instrument now carries **19** measurements added by the two reviews, and
`part_consolidation_proved()` resolves the last commit that still held the Part directory rather than reading `HEAD`,
because the Part files are no longer in the tree and the proof had gone unmeasurable. It quotes the containment range
it measures instead of a remembered one.

*Extended 2026-12-07.* The site and floor review adds **2** measurements, `R6-01` and `R6-02`, and both read the
corpus rather than a remembered list. `R6-01` reads the four live floor statements sentence by sentence and fails if
any of them states the ABYSS rule without naming the main Facility in the same sentence, and it fails if any floor
dossier claims an ABYSS access route beneath its own installation. `R6-02` parses the Global Site Registry for the
class of each numbered installation and then checks every live `SITE TYPE` field against the class of the installation
named in that record's own `CONTAINMENT SITE` field. The measure of the ABYSS scope is at sentence level on purpose:
at paragraph level a sentence that says only the ABYSS route continues would have passed as long as some other
sentence in the same paragraph mentioned the main Facility, which is the form the defect took.

**One scope rule was learned the hard way again.** The first version of the policy-path check treated every fenced
block as a list of paths, and so reported the policy's prose fences — "Site Dossier collection, Central Archive" — as
dead pointers. A fenced entry is a path only when it opens with a real root of the tree. The corrected check resolves
**21** paths and reports zero missing.

---

## 7. Scope note — what this memo does not claim

- It does **not** claim the corpus is now clean. Seventeen findings are open across the seven reviews, three of them
  from this preview.
- It does **not** claim every question it put to the owner was a real question. Two of the five were answered by the
  corpus itself, in section 2.7, and the correction is recorded rather than dropped.
- It does **not** claim the preview is wrong about the corpus. Five of its six confirmed findings reproduce, and two
  of its connection checks are recorded as coherent with the corpus's own reasoning.
- It does **not** claim the vault archive's measurement is an error. It records the one divergence in the ITHYOS set
  that nothing explains, and leaves it for the archive-semantics ruling.
- It does **not** invent connective history for the NEMNOLIA question. It reports what each record says, what a
  reading that fits all of them would have to mean, and that no record states it.
- It does **not** claim the Part series is gone. It was measured out of the repository history, mapped to the files
  that carry its material, and that mapping is now in the policy.
- It does **not** extend to material neither the preview nor this pass read line by line: the bodies of the 30 GOI
  dossiers, the 242 technology records, the 46 floor dossiers and the 12 story chapters against the continuity policy.

---

*Written 2026-12-06. This memo's prose is wrapped to the research folder's 118-character width by
`_ARCHIVE-OPS/tools/wrap_research_memo.py`, which refuses to write if any word changes and is idempotent. The preview
is filed beside it as `2026-12-06_A.C.T._Core_Proofreading_Continuity_Review.md`. Sources: the preview itself; the
repository history of the previous layout; `A.C.T Universe Document/ACT MAIN STORY/05-ACT_Continuity_Policy.md` and
its plain-text twin; `A.C.T Universe Document/A.C.T Anomaly Document/ITHYOS Document/`; the Site-04 dossier; the
legacy bloom record; the modern water jug record; and the tools under `_ARCHIVE-OPS/tools/`.*
