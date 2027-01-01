# Review 9 Assessment — The Tip Review (ACT_Review_13c426c.md) — 2026-12-29

The owner uploaded a third reviewer document, pinned to `13c426c` — the exact tip at upload
time — with a new standing instruction attached: every fix, update and push must be logged
in a reviewer-facing handoff file. The review is filed verbatim; this memo is the pass's
assessment; the action log is `_ARCHIVE-OPS/REVIEWER_HANDOFF.md`.

## Verification before repair

Every mechanical claim reproduced in this tree before anything was touched: 484 + 63 = 547
`blob/main/` links in the two shelf READMEs, all dead; the two stale log-record links in
the log-categories doctrine; the small-number wording on the anomaly landing page; the root
README's 29/legacy-only figures; the Haunting-Terror site-type and containment-site values;
the MEW-Stars dossier's `UFD-NB-990` target with no record anywhere. One correction to the
review's own reading: it said all 236 working-branch absolute links resolve — verified true
(branch-aware parse), and the first conversion attempt of this pass briefly broke two links
by mishandling the branch ref's slash; caught by the pre-commit sweep and repaired before
anything was committed. The sweep now reads 234 blob links, zero dead, corpus-wide.

## The six findings fixed (R9-01, R9-02, R9-04, R9-05, R9-06, R9-07)

As logged in the handoff file: the 547 links converted to relative in the house style; the
two log-categories links re-pointed at the re-filed Markdown editions; the landing-page
wording updated; the root README counts converged to the paired thirty-two; the canonical
label replaced by the twin-pair rule derived from the corpus (root README mirror rule,
converter direction, the txt tree's own "plain-text half" phrasing) with the owner-override
condition recorded; and the reviewer's unpushed Haunting-Terror fixes reproduced, twins
regenerated through the converter.

## The two findings carried to the owner (R9-03, R9-08)

- **R9-03 (`UFD-NB-990`).** The corpus adds one fact the review did not have: Review 3
  already examined this designation and held the UFD grammar correct — unfiled means no
  record yet. The owner chooses among write / retarget / state-unfiled.
- **R9-08.** Thorne (trapped-since-1992 vs active-duty-2001), the out-of-registry
  site-type vocabulary (Primary Facility ×9, Mobile manifestation ×3, In-Place ×2), and
  Legacy free-text containment (22 of 51 lines). All owner rulings; the evidence is
  recorded in the detector.

## The instruments

- `corpus_numbers.py`: two new keys — `README_ABSOLUTE_LINKS_DEAD` (branch-aware absolute
  blob link check for READMEs) and `CORPUS_MD_DEAD_LINKS` (corpus-wide relative and blob
  link resolution for every non-ops Markdown edition). The class of defect both review
  passes found by hand is now standing-gated.
- `ci_check.py`: 54 keys enforced, all zero.
- `gate_audit.py`: 55 tests, 55 fired, zero blind — the two new mutation tests prove both
  gates fire.
- `measure_review_findings.py`: Review 9 registered (R9-01…R9-08). Ledger: 87 findings,
  82 fixed, 3 false, 2 open, 0 partial, 0 stale.
- `REVIEWER_HANDOFF.md`: created per the owner's instruction; the rule is recorded in the
  operations README beside the other standing instructions.

## Verification

`ci_check.py` reads fifty-four defect keys, all zero. `gate_audit.py` tests fifty-five
gates, fifty-five fired, zero blind. `measure_review_00.py` reads four findings, four
fixed. `git diff --check` is clean. One pass, one commit, pushed immediately per the
Always Push rule.

## Postscript, same day — the handoff made clickable

The owner added the style rule: every file mention in
[`REVIEWER_HANDOFF.md`](../REVIEWER_HANDOFF.md) is an embed link, `[mention](path)`, so the
other reviewer can click through. The handoff was rewritten with thirty-five embed links on
every instrument, review document, edited record and dossier it mentions. One conversion
lesson is recorded: GitHub resolves Markdown links relative to the file, not the repository
root, so the links are written file-relative (for example `tools/ci_check.py` from inside
`_ARCHIVE-OPS/`, `../README.md` for the root README); the first draft's root-relative links
were caught by the link sweep and converted before they could ship. The Always Push rule
was reaffirmed a third time and the standing rule text in
[`_ARCHIVE-OPS/README.md`](../README.md) carries both the reaffirmation and the style rule.
Commits: `03e48e7` (handoff rewrite and Patch Saver entry) and this postscript's commit.
Both pushed immediately.

## Postscript 2 — git links only, never arena links

The owner added the link rule: a link is always a git link - a relative repository path, or
an immutable GitHub commit link - never a link embedding the arena session branch ref. The
corpus still carried 234 such links: two in each Class Reference edition, one hundred in
the master index, one hundred thirty in the record index. All are now relative links in the
house style, and the conversion mapped targets through the layout rename, which repaired
record-index links that had been silently dead since [`RESEARCH FOLDER/`] became
[`_ARCHIVE-OPS/RESEARCH FOLDER/`]. The sweep reads zero arena-ref links and zero dead
relative links corpus-wide. The handoff log's commit mentions are now immutable commit
links, and `ARENA_BRANCH_LINKS` stands as the fifty-fifth CI key with a mutation test
proving it fires on the ref, not the path.

## Postscript 3 — merge-proof links

The owner asked whether the embed links keep working after a merge with any branch. The
answer was proven, then gated. origin/main is an ancestor of the working branch, so a merge
into main is a fast-forward whose tree is exactly the tree the link sweeps already read
zero on; file-relative links are position-based and commit links are ref-independent, so no
link in the corpus depends on any branch name. `BRANCH_REF_LINKS` — the fifty-sixth CI key
— enforces the invariant corpus-wide: an absolute link may point only at a full commit
hash, and the gate audit's fifty-seventh test proves the key fires on a branch-ref link
even when its target exists. One operational note recorded: a squash merge drops commit
hashes from the merged branch's first-parent history, so merges should be merge commits or
rebases to keep the handoff's commit links in the merged history.
