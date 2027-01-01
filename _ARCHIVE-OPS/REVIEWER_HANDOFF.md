# Reviewer Handoff Log

This file exists so that any reviewer — the owner's other AI reviewer, a future agent, or
the owner — can read what was done, in order, without reconstructing it from git history.
The owner's standing instruction, given with the upload of `ACT_Review_13c426c.md`: **every
fix, every update and every push gets an entry here.** One entry per action, newest last,
with the commit it landed in. The Patch Saver remains the long-form pass ledger; this file
is the short, factual, reviewer-facing action log.

## How to read this file

- Each entry: date, what was done, where, and the commit. Nothing here is interpretation —
  the finding instruments in `_ARCHIVE-OPS/tools/` are the evidence, and every claim in an
  entry can be re-measured by running them.
- The two finding ledgers: `measure_review_findings.py` (the owner-uploaded reviews) and
  `measure_review_00.py` (the archive's own audit). Run either with `python3` from the repo
  root.
- The uploaded review documents live verbatim in `_ARCHIVE-OPS/RESEARCH FOLDER/`.

## State at the time this log was created

- Remote tip before this pass: `13c426c`. Ledgers: 79 findings (76 FIXED / 3 FALSE / 0
  OPEN), Review 00 4/4 FIXED, ci_check 52 keys all zero, gate_audit 53/53 fired 0 blind.
- The other reviewer's local-only commits (`b436b74`, `ddb9630`) were never pushed; their
  fixes were reproduced here and are measured.

---

## 2026-12-29 — Review 9 pass (the tip review, ACT_Review_13c426c.md)

**Fix — R9-01 (F1), 547 dead absolute links.** `A.C.T Technology Document/TECH_MD/README.md`
(484 links) and `A.C.T GOI Document/GOI_MD/README.md` (63) linked `blob/main/` — a ref
whose layout no longer exists anywhere. All 547 converted to relative links computed from
each README's folder; all resolve. Commit: this pass's commit.

**Update — new CI keys.** `corpus_numbers.py` gains `README_ABSOLUTE_LINKS_DEAD` (absolute
blob links in READMEs must name paths that exist; branch-aware parse) and
`CORPUS_MD_DEAD_LINKS` (every non-ops Markdown edition resolves its relative links; its
blob links must exist). `ci_check.py` now enforces 54 keys; `gate_audit.py` gained two
mutation tests (now 55 tests, all fired, 0 blind). Both gates proven able to fire.

**Fix — R9-02 (F2), two dead links.** `ACT_Anomaly_Log_Categories_In_World_Explanation.md`
linked its two Legacy dossier examples to `Anomaly Legacy 01 txt/Log/` with `.md`
extensions — dead since Review 00 re-filed the collection. Both now relative, pointing at
`Anomaly Legacy 01 md/Log/`, both resolve. Same commit.

**Fix — R9-04 (F4), landing-page wording.** `A.C.T Anomaly Document/README.md` described
`Anomaly Legacy 01 md/` as "a small number of legacy-era files"; now "Markdown editions of
the legacy-era records and their Log". Same commit.

**Fix — R9-05 (F5), root README counts.** Tree line `(29 doctrine records)` → 32; family
table "29 doctrine records" → 32; txt row "Plain-text twins of all 29, plus 2 legacy-only
records" → "Plain-text twins of all 32, every record paired". Both doctrine trees hold 32
paired records. Same commit.

**Fix — R9-06 (F6), canonical label.** `A.C.T Anomaly Document/README.md` called the TXT
shelf "canonical" in two places. Derived from the corpus (root README's mirror rule; the
converter generates txt from md; the txt tree's own README calls itself the plain-text
half) and replaced with the twin-pair wording: equal editions, edits mirrored to both. If
the owner rules one edition the reference text, this wording changes. Same commit.

**Fix — R9-07 (F7), Haunting-Terror (the reviewer's unpushed `ddb9630` reproduced).**
`Haunting-Terror-AFD-PL-384.md` + txt twin: `SITE TYPE: Relay Site …` → `SITE TYPE:
Sub-Site / Seasonal phenomenon monitoring field` (the registry class of ACT-SUB-01-US-W);
the perimeter audit + txt twin: `CONTAINMENT SITE: Site-Sub-01-US-W — Glass Orchard Relay`
→ `ACT-SUB-01-US-W — Glass Orchard Relay` (the `Site-Sub-[REDACTED]` form is reserved for
redacted names; this installation is not redacted). Twins regenerated through the house
converter. Same commit.

**Update — finding ledger.** `measure_review_findings.py` gains Review 9 (R9-01 through
R9-09 space reserved; R9-01…R9-08 active). Ledger after this pass: **87 findings: 82
FIXED, 3 FALSE, 2 OPEN (R9-03, R9-08), 0 PARTIAL, 0 STALE.**

**Update — this handoff log created** per the owner's instruction; the standing rule is
recorded in `_ARCHIVE-OPS/README.md` beside the other owner shorthand. Same commit.

**Push —** the pass is committed and pushed to `arena/01a0ab57-a-c-t-facility-universe`;
the hash is the parent of this file's own commit plus this commit. Verify with
`git rev-parse HEAD origin/arena/01a0ab57-a-c-t-facility-universe` — they must agree.

## Open items carried to the owner (awaiting rulings; nothing changed for them)

- **R9-03 / F3 — `UFD-NB-990`.** The MEW-Stars action-incident dossier names
  `TARGET ANOMALY: UFD-NB-990 (5-meter, 3-Headed Crocodilian)`; no record exists. The
  corpus holds a reading: Review 3 already held the UFD grammar correct — unfiled means no
  record yet. Owner chooses: write the record (new canon), retarget the log, or state in
  the log that the target is unfiled.
- **R9-08 / F8 — three vocabulary/canon questions.** Aris Thorne (trapped since 1992 in
  the White Grave dossier and Soul Pendant record vs returned to active duty 2001 in his
  biography); site-type vocabulary outside the five registry classes (Primary Facility ×9,
  Mobile manifestation ×3, In-Place ×2); Legacy free-text containment (22 of 51 CONTAINMENT
  SITE lines, including In-Place / Siena Estate Annex (Italy), not a registered
  installation).
- **Default branch.** `main` still holds the pre-rename layout. Whether to bring it up to
  date is the owner's decision.
