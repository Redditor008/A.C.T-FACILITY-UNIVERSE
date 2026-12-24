# A.C.T. — Fresh start: GitHub preview, proofreading and continuity review

**Audience:** owner and another AI reviewer  
**Branch:** `arena/01a0ab57-a-c-t-facility-universe` — NOT `main`  
**Commit reviewed:** `42a805469466fc86dd433fd69112e846895b5a66`  
**Review date:** 2026-12-06  
**Mode:** review and report only. No repository files edited, committed or pushed.

## 00 — Baseline and scope

The owner confirmed that the previous AI had not pushed its work. I fetched the named branch after the push and reset my local review checkout to its current tip, `42a8054`. This is a fresh review of that tree; the earlier reports pinned to `9b3e887` are historical and must not be treated as current findings.

This is a **bounded first pass**, not an exhaustive proofreading or a guarantee that all records connect. I inspected the root README, anomaly landing page and primary-record index, doctrine designation reference, continuity policy, story entry and index, sampled NEMNOLIA cross-references and existing Review 4 assessment, and Site-04/SUB-04 dossier excerpts. I ran the two repository checks listed below. I did not exhaustively read all chapters, floor dossiers, anomalies, GOIs or technologies.

## 01 — What the current tree already resolves

- The Part-series path issue is addressed: `ACT MAIN STORY/05-ACT_Continuity_Policy.md:61-98` explains consolidation and points to the root doctrine records.
- The modern Markdown shelf is named in the continuity policy; the AATSL article reads “An AATSL” in `TECH_MD/TECH-ACT-125-Ascending-Authorization-Transformation-Staging-Lock-System.md:81`.
- The current `A.C.T Anomaly Document/ANOMALY_RECORD_INDEX.md` is a primary-record index with explicit scope and clickable record links. My earlier round-two claims that this index displayed the old incorrect type-code table and lacked links do **not** apply to this commit. Do not repeat them.
- The Review 4 assessment records that ITHYOS title authority and the unpaired modern log edition were resolved from the corpus, while the ITHYOS vault archive treatment, technology voice, and the NEMNOLIA/Site-04 relationship still require the stated decision or confirmation. See `_ARCHIVE-OPS/RESEARCH FOLDER/2026-12-06_Review_4_Proofreading_Continuity_Assessment.md:287-298`. This review does not overturn that analysis.

## 02 — Findings in this checkout

### F1 — Anomaly landing page teaches the wrong grammar for ANM; `?.H` is truncated
**Status:** confirmed documentation issue. **Priority:** medium.

- `A.C.T Universe Document/A.C.T Anomaly Document/README.md:27-38` presents `AFD`, `UFD` and `ANM`, then says the segment after the prefix is the type code, listing `.H`.
- `A.C.T Universe Document/A.C.T .md Document/ACT_Complete_Designation_and_Class_Reference.md:90-107,457-465` distinguishes two structures: in UFD/AFD the first segment is a field type; in ANM the two segments are fracture containment and sub-threat codes. The code for the shifting hazard is `?.H`, per the reference lines 428-435 and root `README.md:172-175`; the landing page drops the question mark.
- This is a reader-facing explanation problem, not a claim that the ANM records themselves are misfiled. The reference also records a separate, already documented live-`?.H` conflict at lines 441-449; do not silently resolve that issue as part of this correction.
- **Recommended action:** distinguish AFD/UFD grammar from ANM grammar and link to the reference, preserve `?.H` exactly, and verify the acronym wording against the doctrine. Root README's shorthand and the anomaly index's formal meanings can coexist as summaries, but distinguish them if editing.

### F2 — Story index makes a self-contradictory length comparison
**Status:** confirmed arithmetic/editorial error. **Priority:** low.

- `A.C.T Universe Document/ACT MAIN STORY/00-Story-Index.md:12` calls the manuscript 24,546 words; line 19 calls the dossier 24,275 words and says the dossier is longer. The displayed dossier figure is 271 lower.
- Line 3 says the index is generated and cannot drift. I did not verify a generator or the word-count convention, so these counts should not be replaced with an unqualified whitespace count.
- **Recommended action:** identify the generator and its intended counting unit; regenerate both measurements and comparison, or remove the comparison until validated. If generation is not maintained, qualify the no-drift claim.

### F3 — Main story index's reading-order entries are not links
**Status:** confirmed GitHub navigation issue. **Priority:** low.

- `A.C.T Universe Document/ACT MAIN STORY/00-Story-Index.md:10-19` gives eight reading-order paths in backticks. These render as code text rather than clickable links, despite the parent story README directing readers to this index.
- **Recommended action:** use verified relative Markdown links. The parent README already offers clickable paths; this finding concerns the reading-order table itself, not a broken target.

### F4 — Proofreading and list rendering in the Brazil site dossiers
**Status:** confirmed text/Markdown issues. **Priority:** low.

- `A.C.T Universe Document/A.C.T .md Document/Site Dossier/ACT-SUB-04-BR-C-Hollow-Canopy-Enclosure.md:91-95` has `perimeter- defined`. The TXT twin at lines 107-109 wraps `perimeter-` at a line boundary and has the intact compound `perimeter-defined` elsewhere at line 184. Correct the Markdown compound; preserve the TXT twin's allowed wrapping and check its semantics.
- The same Markdown file at lines 104-110 and `ACT-SITE-04-BR-C-Verde-Null-Bio-Reserve.md:128-136` start lists with hyphens but continue with lines beginning with em dashes, which are not Markdown list markers. They will not render as separate list items.
- **Recommended action:** fix the compound and use real Markdown list markers for the latter entries; compare twins without imposing Markdown syntax on TXT.

## 03 — Logic checks and unresolved questions

- **Designation logic:** the doctrine clearly differentiates ordinary UFD/AFD field-type segments from ANM fracture indices. The primary anomaly index at lines 26-34 correctly labels ANM as a fracture-state record; F1 is in the adjacent landing README, not the index.
- **Site relationship:** the global registry describes SUB-04 as reporting to Site-04, and the sampled Hollow Canopy dossier describes the same relationship. The sampled Site-04 F-3 dossier places F-3 above F-2 and below F-4. These are local consistency checks, not a site-wide floor-stack audit.
- **NEMNOLIA:** the existing Review 4 assessment section 3.1 records the 1952 Site-04 bloom, the present Primary Facility/North Wings containment, and the absence of a documented transfer. Whether it is the same bloom remains a question to confirm. No transfer or extra plant should be invented.
- **ABYSS:** the prior assessment points to the ITHYOS modern record's explanation of the non-standard terminal stratum beneath F-1. Do not treat “ABYSS Floor” by itself as a numbered-floor contradiction.
- **Archive drift:** the existing report leaves the vault-archive treatment dependent on owner decision OD-2. Do not normalize ITHYOS archive language or assume the entire corpus uses one snapshot policy.

## 04 — Checks actually run

At `42a8054`, from the repository root:

- `python3 _ARCHIVE-OPS/tools/ci_check.py` — **46 defect keys checked; all read zero.**
- `python3 _ARCHIVE-OPS/tools/gate_audit.py` — **47 tests, 47 fired, 0 blind.**
- `git status --short` after checking — no tracked changes reported.

The checks verify the specific gates implemented by the repository. They do **not** prove that all canon, prose, paths outside their scope, or rendered navigation are correct. For context, the root README's 29 root Markdown doctrine records and 242 `TECH-*.md` individual records also matched a simple filename count; the technology directory additionally contains a README and template, neither counted as a technology record.

## 05 — Suggested next pass for another AI

1. Confirm the current branch tip again; reproduce F1–F4 before any edits.
2. Repair the landing-page grammar by checking the current doctrine, not by reverting the improved primary-record index to its older structure.
3. Check story-index generation and counts, then resolve F2 and F3 together if appropriate.
4. Correct F4 and check the paired TXT and applicable archive copies according to the actual edition policy.
5. Run applicable automated checks again and inspect rendered GitHub Markdown. Keep owner-gated questions open until answered.
6. Continue a systematic, bounded review of story chronology, anomaly-to-log links, classification examples, sites/floor stacks, and GOI/technology cross-references; label each claim confirmed, already documented, editorial, or unresolved.
