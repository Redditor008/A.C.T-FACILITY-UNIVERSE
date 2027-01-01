# Reviewer Handoff Log

This file exists so that any reviewer — the owner's other AI reviewer, a future agent, or
the owner — can read what was done, in order, without reconstructing it from git history.
The owner's standing instructions:

- Given 2026-12-28 with [`ACT_Review_13c426c.md`](RESEARCH%20FOLDER/ACT_Review_13c426c.md):
  **every fix, every update and every push gets an entry here.** One entry per action,
  newest last, with its commit. A pass is not complete until its entries are written and
  pushed — the Always Push rule applies to this log as to every other.
- Given 2026-12-29: **every file mentioned in this log is an embed link** in the
  `[mention](path)` style, pointing at the file as it sits in the repository, so a reviewer
  can click the mention and read the file. Folder mentions link to the folder.

## How to read this file

- Each entry: date, what was done, where, and the commit. Nothing here is interpretation —
  the finding instruments [`measure_review_findings.py`](tools/measure_review_findings.py)
  and [`measure_review_00.py`](tools/measure_review_00.py) are the evidence,
  and every claim in an entry can be re-measured by running them from the repository root.
- The long-form pass ledger is [`Technology_Phase_Patch_Saver.md`](PATCH%20SAVER/Technology_Phase_Patch_Saver.md);
  dated assessments live in [`RESEARCH FOLDER/`](RESEARCH%20FOLDER).
- The uploaded review documents are kept verbatim:
  [`ACT_Review_13c426c.md`](RESEARCH%20FOLDER/ACT_Review_13c426c.md),
  [`ACT_Reset_Review_d836ad1.md`](RESEARCH%20FOLDER/ACT_Reset_Review_d836ad1.md),
  [`ACT_Site_Floor_Review_1895c3b.md`](RESEARCH%20FOLDER/ACT_Site_Floor_Review_1895c3b.md),
  [`ACT_Fresh_Review_42a8054.md`](RESEARCH%20FOLDER/ACT_Fresh_Review_42a8054.md).

## State at the time this log was created

- Remote tip before this pass: [`13c426c`](https://github.com/Redditor008/A.C.T-FACILITY-UNIVERSE/commit/13c426c082e2c6dcc07e06d80376ccb1d98313d7). Ledgers: 79 findings (76 FIXED / 3 FALSE / 0
  OPEN), Review 00 4/4 FIXED, ci_check 52 keys all zero, gate_audit 53/53 fired 0 blind.
- The other reviewer's local-only commits (`b436b74`, `ddb9630`) were never pushed; their
  fixes were reproduced here and are measured.

---

## 2026-12-29 — Review 9 pass (the tip review, [ACT_Review_13c426c.md](RESEARCH%20FOLDER/ACT_Review_13c426c.md))

**Fix — R9-01 (F1), 547 dead absolute links.** [`A.C.T Technology Document/TECH_MD/README.md`](../A.C.T%20Universe%20Document/A.C.T%20Technology%20Document/TECH_MD/README.md)
(484 links) and [`A.C.T GOI Document/GOI_MD/README.md`](../A.C.T%20Universe%20Document/A.C.T%20GOI%20Document/GOI_MD/README.md)
(63) linked `blob/main/` — a ref whose layout no longer exists anywhere. All 547 converted
to relative links computed from each README's folder; all resolve. Commit: this entry's
commit.

**Update — new CI keys.** [`corpus_numbers.py`](tools/corpus_numbers.py) gains
`README_ABSOLUTE_LINKS_DEAD` (absolute blob links in READMEs must name paths that exist;
branch-aware parse) and `CORPUS_MD_DEAD_LINKS` (every non-ops Markdown edition resolves its
relative links; its blob links must exist). [`ci_check.py`](tools/ci_check.py)
now enforces 54 keys; [`gate_audit.py`](tools/gate_audit.py) gained two
mutation tests (now 55 tests, all fired, 0 blind). Both gates proven able to fire. Same
commit.

**Fix — R9-02 (F2), two dead links.** [`ACT_Anomaly_Log_Categories_In_World_Explanation.md`](../A.C.T%20Universe%20Document/A.C.T%20.md%20Document/ACT_Anomaly_Log_Categories_In_World_Explanation.md)
linked its two Legacy dossier examples to `Anomaly Legacy 01 txt/Log/` with `.md`
extensions — dead since Review 00 re-filed the collection. Both now relative, pointing at
`Anomaly Legacy 01 md/Log/`, both resolve. Same commit.

**Fix — R9-04 (F4), landing-page wording.** [`A.C.T Anomaly Document/README.md`](../A.C.T%20Universe%20Document/A.C.T%20Anomaly%20Document/README.md)
described `Anomaly Legacy 01 md/` as "a small number of legacy-era files"; now "Markdown
editions of the legacy-era records and their Log". Same commit.

**Fix — R9-05 (F5), root README counts.** The root [`README.md`](../README.md) tree line
`(29 doctrine records)` → 32; family table "29 doctrine records" → 32; txt row "Plain-text
twins of all 29, plus 2 legacy-only records" → "Plain-text twins of all 32, every record
paired". Both doctrine trees hold 32 paired records. Same commit.

**Fix — R9-06 (F6), canonical label.** [`A.C.T Anomaly Document/README.md`](../A.C.T%20Universe%20Document/A.C.T%20Anomaly%20Document/README.md)
called the TXT shelf "canonical" in two places. Derived from the corpus (the root
[`README.md`](../README.md) mirror rule; the converter direction in
[`md_to_txt.py`](tools/md_to_txt.py); the txt tree's own "plain-text half"
phrasing) and replaced with the twin-pair wording: equal editions, edits mirrored to both.
If the owner rules one edition the reference text, this wording changes. Same commit.

**Fix — R9-07 (F7), Haunting-Terror (the reviewer's unpushed `ddb9630` reproduced).**
[`Haunting-Terror-AFD-PL-384.md`](../A.C.T%20Universe%20Document/A.C.T%20Anomaly%20Document/Anomaly%20Modern%20md/Haunting-Terror-AFD-PL-384.md)
and its [txt twin](../A.C.T%20Universe%20Document/A.C.T%20Anomaly%20Document/Anomaly%20Modern%20txt/Haunting-Terror-AFD-PL-384.txt):
`SITE TYPE: Relay Site …` → `SITE TYPE: Sub-Site / Seasonal phenomenon monitoring field`
(the registry class of ACT-SUB-01-US-W). The [perimeter audit](../A.C.T%20Universe%20Document/A.C.T%20Anomaly%20Document/Anomaly%20Modern%20md/Log/05-Exploration-and-Survey/Haunting-Terror-Perimeter-Audit-AFD-PL-384.md)
and its [txt twin](../A.C.T%20Universe%20Document/A.C.T%20Anomaly%20Document/Anomaly%20Modern%20txt/Log/05-Exploration-and-Survey/Haunting-Terror-Perimeter-Audit-AFD-PL-384.txt):
`CONTAINMENT SITE: Site-Sub-01-US-W — Glass Orchard Relay` → `ACT-SUB-01-US-W — Glass
Orchard Relay` (the `Site-Sub-[REDACTED]` form is reserved for redacted names; this
installation is not redacted). Twins regenerated through the house converter
[`md_to_txt.py`](tools/md_to_txt.py). Same commit.

**Update — finding ledger.** [`measure_review_findings.py`](tools/measure_review_findings.py)
gains Review 9 (R9-01 through R9-08). Ledger after this pass: **87 findings: 82 FIXED, 3
FALSE, 2 OPEN (R9-03, R9-08), 0 PARTIAL, 0 STALE.** Same commit.

**Update — this handoff log created** per the owner's instruction; the standing rule is
recorded in [`_ARCHIVE-OPS/README.md`](README.md) beside the other owner
shorthand. Same commit.

**Push —** committed as [`5a82269`](https://github.com/Redditor008/A.C.T-FACILITY-UNIVERSE/commit/5a82269488e777eba5deec126b969a9d5472850f) and pushed to `arena/01a0ab57-a-c-t-facility-universe`.
Verify with `git rev-parse HEAD origin/arena/01a0ab57-a-c-t-facility-universe` — they
agree.

## 2026-12-29 — Handoff embed-link rule (second entry, same day)

**Rule recorded.** The owner instructed: always push (third reaffirmation, after
2026-12-24 and 2026-12-28), and every file mentioned in this log becomes an embed link in
the `[mention](path)` style, pointing at the file in the tree. This file was rewritten so
every file mention above is clickable, the rule is recorded in
[`_ARCHIVE-OPS/README.md`](README.md), and future entries follow the same
style. No universe content changed in this entry. Commit: the commit carrying this entry —
check it with
`git log --oneline -- _ARCHIVE-OPS/REVIEWER_HANDOFF.md`. Pushed immediately per the Always
Push rule.

## Open items carried to the owner (awaiting rulings; nothing changed for them)

- **R9-03 / F3 — `UFD-NB-990`.** The [MEW-Stars action-incident dossier](../A.C.T%20Universe%20Document/A.C.T%20Anomaly%20Document/Anomaly%20Modern%20md/Log/04-Incident-and-Breach/Magical-Doll-MEW-Stars-Action-Incident-Dossier-AFD-SU-283.md)
  names `TARGET ANOMALY: UFD-NB-990 (5-meter, 3-Headed Crocodilian)`; no record exists. The
  corpus holds a reading: Review 3 already held the UFD grammar correct — unfiled means no
  record yet. Owner chooses: write the record (new canon), retarget the log, or state in
  the log that the target is unfiled.
- **R9-08 / F8 — three vocabulary/canon questions.** Aris Thorne (trapped since 1992 in the
  [White Grave dossier](../A.C.T%20Universe%20Document/A.C.T%20.md%20Document/Site%20Dossier/ACT-SITE-02-RU-N-White-Grave-Station.md)
  and the [Soul Pendant record](../A.C.T%20Universe%20Document/A.C.T%20Anomaly%20Document/Anomaly%20Modern%20md/Soul-Pendant-AFD-OB-412.md)
  vs returned to active duty 2001 in his [biography](../A.C.T%20Universe%20Document/Personnel%20Records/Personnel-Biography-Senior-Researcher-Aris-Thorne.md));
  site-type vocabulary outside the five registry classes (Primary Facility ×9, Mobile
  manifestation ×3, In-Place ×2); Legacy free-text containment (22 of 51 CONTAINMENT SITE
  lines, including In-Place / Siena Estate Annex (Italy), not a registered installation).
- **Default branch.** `main` still holds the pre-rename layout. Whether to bring it up to
  date is the owner's decision.

**Amendment, same entry.** The rule wording in [`_ARCHIVE-OPS/README.md`](README.md) was
adjusted so its inline example names a real file — the repository's own README link gate
[`ci_check.py`](tools/ci_check.py) matches link syntax even inside inline code, and the
example originally named a placeholder target, which tripped `README_BROKEN_LINKS` at
[`dfce997`](https://github.com/Redditor008/A.C.T-FACILITY-UNIVERSE/commit/dfce9974916ac7a37a2b1bffa4d9f01ebd446b4a). Caught, corrected, gates verified green before this commit. Lesson recorded: run
the gates before the commit, not after.

## 2026-12-29 — Git links only, never arena links (third entry, same day)

**Rule recorded.** The owner instructed: when a link is written, it is a git link — a
relative repository path, or an immutable commit link on GitHub like
[`13c426c`](https://github.com/Redditor008/A.C.T-FACILITY-UNIVERSE/commit/13c426c082e2c6dcc07e06d80376ccb1d98313d7)
— never a link that embeds the `arena/` session branch ref, which dies with the session.
Commit mentions in this log are now clickable commit links; the rule is recorded in
[`_ARCHIVE-OPS/README.md`](README.md).

**Fix — 234 arena-ref links converted to relative.** Four corpus files still carried
absolute GitHub links pinned to `blob/arena/…` from before the layout rename:
[`ACT_Complete_Designation_and_Class_Reference.md`](A.C.T%20Universe%20Document/A.C.T%20.md%20Document/ACT_Complete_Designation_and_Class_Reference.md)
(2), its [archive edition](A.C.T%20Universe%20Document/A.C.T%20.md%20Document/ACT_Complete_Designation_and_Class_Reference_Archive.md)
(2), the [master index](A.C.T%20Universe%20Document/A.C.T%20.md%20Document/ACT_Technological_Master_Index_50.md)
(100), and the [record index](A.C.T%20Universe%20Document/A.C.T%20Anomaly%20Document/ANOMALY_RECORD_INDEX.md)
(130). All 234 are now relative links in the house style, and all resolve — the sweep reads
zero arena-ref links and zero dead links corpus-wide. The [master index](A.C.T%20Universe%20Document/A.C.T%20.md%20Document/ACT_Technological_Master_Index_50.md)
conversion also surfaced and repaired links the rename had silently broken: the
[record index](A.C.T%20Universe%20Document/A.C.T%20Anomaly%20Document/ANOMALY_RECORD_INDEX.md)
had pointed at `RESEARCH FOLDER/` at the repository root, which moved to
[`_ARCHIVE-OPS/RESEARCH FOLDER/`](_ARCHIVE-OPS/RESEARCH%20FOLDER/); the conversion mapped
every target through the rename, so all 130 resolve at their current homes.

**Update — new CI key.** [`corpus_numbers.py`](tools/corpus_numbers.py) gains
`ARENA_BRANCH_LINKS` — zero absolute links may embed the arena ref anywhere in the
repository, corpus and operations alike. [`ci_check.py`](tools/ci_check.py) now enforces
55 keys; [`gate_audit.py`](tools/gate_audit.py) gained a mutation test (56 tests, all
fired, 0 blind) proving the key fires when an arena link is injected even though its
target exists — the defect is the ref, not the path.

**Push —** a pass's own commit cannot link itself, so each entry links its predecessor:
this entry follows [`7580039`](https://github.com/Redditor008/A.C.T-FACILITY-UNIVERSE/commit/758003929dca861dcebf7a5f995fc93e8fc35fbd)
and its own hash will be linked from the next entry. Verify the push with
`git rev-parse HEAD origin/arena/01a0ab57-a-c-t-facility-universe` — they must agree.

## 2026-12-29 — Merge-proof links (fourth entry, same day)

**Rule recorded.** The owner asked whether the embed links keep working after the working
branch merges with any branch. The answer, now enforced: yes — by design and by gate.

**Proof.** The links in this log are of two kinds only, and neither depends on a branch:
file-relative links resolve wherever the file lands in whatever tree is being viewed, and
commit links point at immutable commit hashes. Verified against the remote:
`origin/main` is an ancestor of this branch, so a merge into `main` is a fast-forward —
`main`'s tree becomes exactly this tree, on which the corpus-wide sweep already reads zero
dead links. For any other target branch the invariant holds by construction, and the new
key makes it a gate rather than a promise: [`BRANCH_REF_LINKS`](tools/corpus_numbers.py) —
the fifty-sixth CI key — counts absolute `blob/` or `tree/` links whose ref is not a full
40-hex commit hash, across every Markdown file, corpus and operations alike; it reads zero,
and [`gate_audit.py`](tools/gate_audit.py)'s fifty-seventh test proves it fires when a
`blob/main` link is injected even though the target exists (main moves; a commit hash does
not).

**One caveat the owner should know.** A merge made with a merge commit keeps every commit
hash in the merged branch's history. A squash merge does not — the squashed branch's
commits leave its first-parent history — though GitHub still resolves their commit pages
through the pull request. Prefer a merge commit (or rebase) so the commit links in this
log stay in the merged history.

**Push —** this entry follows
[`e6bd2f0`](https://github.com/Redditor008/A.C.T-FACILITY-UNIVERSE/commit/e6bd2f046f405357ffad768769dbfe45d6d98b4d);
its own hash will be linked from the next entry. Verify with `git rev-parse HEAD
origin/arena/01a0ab57-a-c-t-facility-universe` — they must agree.

**Amendment, same entry — reset #6 struck during this pass.** The sandbox rewound HEAD to
the old base while the worktree kept its files; the first pass commit landed on the wrong
parent (one commit showing all 1,940 layout-diff files) and the remote correctly rejected
the push. Recovery took one fetch and one soft reset: the remote still held
[`e6bd2f0`](https://github.com/Redditor008/A.C.T-FACILITY-UNIVERSE/commit/e6bd2f046f405357ffad768769dbfe45d6d98b4d)
with the complete history, the staged diff against it was exactly this entry's seven files,
and the true child
[`bc6e56f`](https://github.com/Redditor008/A.C.T-FACILITY-UNIVERSE/commit/bc6e56f7535eb4a44ddfc8ca4527184bcbe41dbc)
was pushed fast-forward. Lesson recorded: a fetch and a merge-base check can both succeed
while HEAD is wrong — only `git rev-parse HEAD origin/…` before every commit detects the
rewind, and the sixth strike is the Always Push rule proven again.

## 2026-12-29 — Home README expanded and redone (fifth entry, same day)

**Fix/Update — the front page rebuilt.** The root [`README.md`](../README.md) was expanded
from 228 to 326 lines and restructured: the Start Here table grew from seven doors to
thirteen (story index, record index, classification manual, designation reference, site
registry, GOI document); a new **The Archive in Numbers** section states the counted
figures — 32 paired doctrine records, 10 site dossiers, 46 floors, 3 forms, 40 + 55 modern
records, 27 + 29 legacy records, 242 technology records (137 `TECH-ACT`, 105 `TECH-GOI`),
30 GOI dossiers plus three working files, 12 chapters + epilogue — every figure verified
against the tree by count before writing; a new **Designation Grammar** section gathers the
`AFD`/`UFD`/`ANM`, GOI, technology and site grammars in one place; a new **The Backstage**
section introduces [`_ARCHIVE-OPS/`](_ARCHIVE-OPS/) with embed links to its README, the
[Patch Saver](PATCH%20SAVER/Technology_Phase_Patch_Saver.md), the
[Research Folder](RESEARCH%20FOLDER/), this handoff, the story rules and the
[tools](tools/); the repository map was corrected — it had omitted
[`REVIEWER_HANDOFF.md`](REVIEWER_HANDOFF.md), the story rules and the
[tools](tools/) — and the contributor rules gained the link discipline (relative or
immutable-commit links only, never a branch ref) and the run-the-gates-before-commit rule
naming [`ci_check.py`](tools/ci_check.py) and [`gate_audit.py`](tools/gate_audit.py).

**Protected strings.** The root README is load-bearing: five finding detectors read it
(`R2-05`, `R4-10`, `R5-01`, `R8-02`, `R9-05` in
[`measure_review_findings.py`](tools/measure_review_findings.py)), so the redo preserved
every required phrase — the `?.H` canonical form, the scoped ABYSS-floor phrasing with
"main Facility", the fracture grammar, the LEGACY records' "exist in both editions"
paragraph, and the 32-doctrine count strings — and the measurement run confirms all five
detectors still read FIXED, with the ledger unchanged at 87 findings: 82 FIXED, 3 FALSE,
2 OPEN.

**Verification before commit.** All 22 links resolve and none are absolute; the
link sweep and [`ci_check.py`](tools/ci_check.py) read 56 keys at zero before the commit
was made, per the lesson recorded earlier this pass.

**Push —** this entry follows
[`cde44c7`](https://github.com/Redditor008/A.C.T-FACILITY-UNIVERSE/commit/cde44c7c083ad92a2dbc686da4f24f7069327e11);
its own hash will be linked from the next entry. Verify with `git rev-parse HEAD
origin/arena/01a0ab57-a-c-t-facility-universe` — they must agree.
