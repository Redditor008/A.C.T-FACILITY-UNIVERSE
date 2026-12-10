# A.C.T. — Fresh review of 42a8054: assessment, repair and the extended matrix

**Audience:** owner and another AI reviewer **Branch:** `arena/01a0ab57-a-c-t-facility-universe` **Commit reviewed:**
`42a805469466fc86dd433fd69112e846895b5a66` **Review date:** 2026-12-06 **Companion memo:**
`2026-12-06_Review_4_Proofreading_Continuity_Assessment.md` — the four-review matrix this one extends
**Source review:** `ACT_Fresh_Review_42a8054.md`, a bounded first pass, review and report only

## 1 — What the fresh review found

The review reports four findings against `42a8054`, and all four reproduce against the current checkout. None of them
is stale. Two of its cautions were also right and are preserved here rather than acted on.

The first caution: the current `ANOMALY_RECORD_INDEX.md` is a primary-record index with its own scope note and
clickable record links, and it already gives ANM its formal meaning. The finding is in the landing README beside it,
not in the index, and the index was not touched.

The second caution: the live `AFD-?.H-404` filing is a documented conflict. The designation reference records that no
live designation carries a primary `?.H` segment and then records a record that does. That conflict was not resolved
here, because it is not the review's to resolve and because the doctrine says so.

The review also made three claims it declined to make. It did not verify a generator for the story index, it did not
replace a word count with an unqualified whitespace count, and it did not treat "ABYSS Floor" as a numbered-floor
contradiction. Each of those cautions was correct, and each shaped the repair below.

## 2 — F1: the landing page taught one grammar for three prefixes (R5-01, fixed)

The landing page listed `AFD`, `UFD` and `ANM`, and then said of all three that the segment after the prefix is the
type code, listing `.H`. The doctrine does not say that. In a `UFD` or `AFD` designation the segment after the prefix
is the field type code; in an `ANM` designation the two letter segments are the Fracture Containment Index and the
Fracture Sub-Threat Index, and the registry number is written with four digits rather than three. A reader who took
the landing page at its word would have read `ANM-BL-BL-XXXX` as a field-type filing.

The reserved shifting-hazard code was also truncated. It is `?.H`, and the question mark is the code.

The page now carries the two grammars separately, keeps `?.H` intact, links to the designation reference, and names
the live `AFD-?.H-404` filing as a conflict it does not resolve. The root README's one-line summary was corrected to
the same effect: it now says that the segment is a type code in `AFD` and `UFD` and that the two `ANM` segments are
not type codes at all.

Nothing was renamed, no designation was changed, and the doctrine's recorded conflict was left exactly as it stood.

## 3 — F2: the story index compared two numbers that were both wrong (R5-02, fixed)

The index said of itself that it was "Generated from the contents of this folder, so it cannot drift from what is
actually here." No generator exists. There is no story-index builder anywhere in the tree, in `.py`, `.sh` or in the
workflow files, and the claim of generation is the reason the figures were allowed to go stale unnoticed: a generated
file cannot drift, so nobody checked.

The quoted pair was the manuscript at 24,546 words and the dossier at 24,275, and the index then said of the dossier
that it was longer than the manuscript. The displayed dossier figure was 271 lower than the manuscript figure, and the
comparison said the smaller number was the longer document. Both halves were wrong.

**The counting convention was recoverable, and this is the part that matters.** At commit `4c45035`, the commit that
last corrected these figures, the manuscript and the dossier measured **24,546** and **24,275** whitespace-separated
words in their Markdown editions. The quoted pair was exactly the archive's own measure of the two files. So the
convention was never ambiguous: it is the whitespace-token count of the Markdown edition, which is the measure
`corpus_numbers.py` uses when it sets a document against its plain-text twin. What had gone stale was the manuscript
figure, which was 202 words high because the manuscript was edited after the index was corrected.

Measured now, in the same way: the manuscript is **24,344** words and the dossier is **24,271**. The dossier is
therefore **73 words shorter** than the story it sits beside, and the index's comparison was the wrong way round. The
dossier's own header carried the same stale pair in a third form — "At 24,219 words it is longer than the 24,062-word
story" — and that was corrected too.

Correcting the dossier's header moved the dossier's own count by four words, because the header is part of the file it
describes. The figures were therefore fixed as a pair: the header was rewritten first, the dossier re-measured, and
the index then quoted the measurement.

The claim of generation is gone. The index now says it is maintained by hand, states the counting convention, and
explains that the dossier comes last because it is apparatus rather than narrative — which is the reason that was
always true, and is now true on the measurement rather than on a figure that was wrong.

**This is now gated.** `STORY_INDEX_WORD_COUNTS` parses every comma-grouped word count out of the index and out of the
dossier's header and compares them with the measured counts. A figure that no longer matches the file it describes
fails the build instead of waiting to be noticed.

## 4 — F3: the reading order was not clickable (R5-03, fixed)

The reading-order table gave its eight entries as backticked paths, so the map a newcomer is told to open first was
the one page where the entries were inert, while the parent README beside it offered clickable paths.

All eight are relative Markdown links now, in the same form the parent README uses, and all eight resolve.
`STORY_INDEX_LINKS` gates them, so a rename in the story folder cannot break the map quietly.

## 5 — F4: the Brazil dossiers (R5-04, fixed)

Two defects, both reproduced.

The Hollow Canopy dossier read `perimeter- defined`, a compound broken by a space. The Markdown edition reads
`perimeter-defined`. The plain-text twin was not broken the same way: it wrapped the compound across a line boundary,
so the file was semantically correct and visually wrong. The twin was re-wrapped so the compound stays whole, which
changes no word and keeps the plain-text edition a faithful rendering.

The two Brazil dossiers opened lists with a hyphen bullet and continued them with em dashes. Markdown does not treat
an em dash as a bullet, so the reader saw one list item and then a paragraph where the rest of the list should be.

**The named examples understated the scope, and the defect was not Markdown-only.** The same shape was sitting in
**223 list blocks across 116 files** — 120 in Markdown editions and 97 in plain-text editions — and the plain-text
twins carried the same source markers. This was a source defect that both editions inherited, not a converter
artefact.

The sweep that closed it is bounded and mechanical: one list, one marker. Where a list block mixes markers, the
minority markers are rewritten to the hyphen bullet, which is the archive's dominant list form and the only one
Markdown recognises. 531 marker lines in 116 files were rewritten. Nothing else was touched — no wording, no wrapping,
no ordering.

**Lists that use one marker throughout were left alone.** A file that writes its whole list with em dashes — the
technology index, the OPEN QUESTIONS chapters of the technology records, the definition lists in the designation
reference — is that file's established form, and rewriting it would be rewriting the archive's voice rather than
repairing a defect. The defect is the *mix*: inside one list the reader cannot tell which lines are items.

`MIXED_LIST_MARKERS` gates the result and reads 0.

## 6 — What the review did not report, and what the corpus holds

### 6.1 A list that lost its markers entirely (R5-05, closed)

The review repaired lists whose marker was the wrong glyph. It did not report the other half of the damage: lists
whose marker is gone altogether, so every entry after the first is absorbed into it as a continuation line.

One instance was read by hand and is verified: the opening list of signs in the History BOOK, at lines 3057 to 3070.
It has six entries and three markers, so it renders as three bullets followed by a run-on paragraph.

The class as a whole **cannot be counted by pattern**, and no figure for it is claimed. A scan for list items that
absorb a second sentence returns 1,835 hits across 512 files, and nearly all of them are ordinary items whose text
runs to more than one sentence. A second scan, over the tree of the session base commit, finds 522 candidate lines
across 134 files whose text was a hyphen bullet at the base and carries no marker now — and most of those are not
defects either, because a heading that was once a bullet and a field-header table both read the same way.

**It is now closed.** The History BOOK's list of signs was repaired on the same evidence that settled the marker
sweep: the base commit carries all six entries as hyphen bullets, so the six markers the list now has are the ones the
author wrote, and the list is a list again. The chapter around it was not re-laid-out and no sentence was changed. The
wider class remains uncounted and is recorded rather than claimed.

### 6.2 Two instruments that quoted figures they had not measured

**The Part-containment proof.** The R4-01 message said each old Part file's body was "86% to 100%" contained in the
file that now carries its subject. That range was hardcoded in the message and was not what the measurement returned.
The measurement is now live: the instrument resolves the last commit that still held the Part directory, measures each
file against its successor, and quotes what it finds — **77% to 100%**. The Review 4 memo's per-file figures were also
measured before that pass's own repairs to the two doctrine files they depend on, and are corrected in section 8.

**The review's own tool counts.** The R4-15 message hardcoded "46 keys and 47 gates". It now reads both figures out of
the live instruments — 49 keys and 50 gates — so the finding describes the tree it is run against.

## 7 — The matrix, extended

The four-review matrix in the Review 4 assessment becomes a five-review matrix. The instrument carries
**68 findings across five reviews: 47 fixed, 16 open, 2 partial, 2 false, 1 stale**.

| Status | Reviews 1–3 | Review 4 | Fresh review | Total |
|---|---|---|---|---|
| Fixed | 31 | 11 | 5 | **47** |
| Open | 13 | 3 | 0 | **16** |
| Partial | 2 | 0 | 0 | **2** |
| False | 2 | 0 | 0 | **2** |
| Stale | 0 | 1 | 0 | **1** |
| **Total** | **48** | **15** | **5** | **68** |

*Extended 2026-12-07.* The site and floor review of `1895c3b` adds a sixth review and two findings, both fixed, so the
instrument now carries **70 findings across six reviews: 49 fixed, 16 open, 2 partial, 2 false, 1 stale**. The Review
4 assessment holds the extended matrix in place and its section 5.6 carries the two findings, so there is one
authoritative matrix and not two. Its assessment is `2026-12-07_Site_and_Floor_Review_Assessment.md`.

*Extended 2026-12-08.* The History BOOK layout pass adds a seventh review and three findings, two fixed and one open,
so the instrument now carries **73 findings across seven reviews: 51 fixed, 17 open, 2 partial, 2 false, 1 stale**.
The Review 4 assessment holds the extended matrix in place and its section 5.7 carries the three findings, so there is
one authoritative matrix and not two. Its assessment is `2026-12-08_History_Book_Layout_Assessment.md`.

R5-05 was the one new open finding, and it has since been closed on the repository's own history; the Review 4
assessment carries the repair in section 5.5. Every other change in this pass moved a finding from open to fixed, or
corrected a figure that was quoted rather than measured.

### 7.1 What is still open

The owner-gated items are unchanged and still need the owner's word: **R4-06** (production language in 92 archive
notes), **R4-09** (whether the 1952 Site-04 bloom is the plant now held in the Primary Facility's North Wings),
**R4-14** (the vault archive's simplified measurement, which closes with **OD-2**), **OD-1** (the dating rule for
imported crossover files), **OD-2** (whether archives are frozen or mirrored), and **B1** (pairing gates outside the
technology tree). With them: **F-08**, **F-09**, **F-10**, **F-12**, **F-14**, **F-15**, **R3-06**, **R3-07** and
**R3-08**.

None of them is a canon question this pass could have answered, and none was touched.

## 8 — Corrections to the Review 4 memo

Two figures in that memo were measured before this pass's own repairs changed the files they were measured against, or
were quoted rather than measured. Both are corrected here and in that memo.

| Figure | As it stood | As measured now |
|---|---|---|
| Part-file containment, per file | 100%, 77%, 96%, 86%, 94%, 98%, 99% | 100%, 77%, 98%, 99%, 94%, 98%, 99% |
| The range the R4-01 message quoted | "86% to 100%", hardcoded | 77% to 100%, measured |
| Instrument size | 46 keys, 47 gates | 49 keys, 50 gates |
| Findings measured | 63 | 68 |

The per-file figures moved for two files only. The Anomaly Classification Manual and the GOI Registry doctrine were
both edited by the Review 4 repairs themselves, so the share of the old Part files they now carry rose. The measure is
against the live tree, so it is expected to move when the live tree moves; it is now computed rather than remembered,
which is the point.

## 9 — The instruments

| Instrument | What it reads now |
|---|---|
| `measure_review_findings.py` | 73 findings measured: 51 fixed, 17 open, 2 partial, 2 false, 1 stale |
| `ci_check.py` | 49 defect keys checked, all zero |
| `gate_audit.py` | 50 gates tested, 50 fired, 0 blind |
| `corpus_numbers.py` | `MIXED_LIST_MARKERS` 0, `STORY_INDEX_WORD_COUNTS` 0, `STORY_INDEX_LINKS` 0 |
| `normalize_list_markers.py` | 0 mixed list blocks remain, byte-stable on a second run |

Three gates were added this pass, and each one was proved to fire by injecting the defect it claims to catch.

| Gate | The defect it now catches |
|---|---|
| `MIXED_LIST_MARKERS` | A list that opens with a hyphen bullet and continues with em dashes |
| `STORY_INDEX_WORD_COUNTS` | A quoted word count that no longer matches the file it describes |
| `STORY_INDEX_LINKS` | A reading-order entry that points at a file which is not there |

## 10 — What this pass does not claim

It does not claim the corpus is clean. Sixteen findings are open across five reviews, and each of them is recorded
rather than repaired.

It does not claim the fresh review was wrong about the corpus. All four of its findings reproduce, and each of its
three cautions was the right call.

It does not claim the four reviews between them cover the archive. Each was a bounded pass. The fresh review says so
itself, and the class in section 6.1 is an example of a defect that a bounded pass can read past. The class is still
uncounted; the instance named there has been closed.

It does not change any canon. No designation, no site, no date and no record state was altered. The one live conflict
in the archive, `AFD-?.H-404`, is exactly where the doctrine left it.
