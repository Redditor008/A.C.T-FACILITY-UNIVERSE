# Review 8 Assessment — The Reset Review (ACT_Reset_Review_d836ad1.md) — 2026-12-28

The owner uploaded a new review: a reset pass by another reviewer, pinned to `d836ad1` —
the exact commit this branch carried at upload time. Its local fix commit (`b436b74`) never
reached the remote, so this pass reproduced each of its verified fixes here from the
review's own descriptions, measured every finding with the standard instrument, and settled
the one open question the review left, from the corpus. The review itself is filed
verbatim in this folder beside the other review sources.

## What the review got right, verified before anything was touched

Every one of its five fix claims was reproduced as a real defect in this tree before
repair: the doubled function word in TECH-GOI-014-3 (both editions), the root README's
stale claim that the LEGACY records were intentionally txt-only (cc4d771 made that false
when it authored their Markdown editions), the md and txt doctrine folder READMEs stating
29/21-more and 31/23-more against 32 files on disk, and the Modern Log README claiming 54
of 55 dossiers had Markdown editions. Its shelf arithmetic — 4+4+11+4+5+4+2+11+4+3+3 = 55
— checks exactly. Its gate readings match ours (52 keys all zero, 53 gates fired, zero
blind), and its one flagged link, `→ target` in the record sweep diff, is a code sample
inside a diff rendering of this archive's own converter docstring; no action, as it ruled.

## The six findings, measured

- **R8-01 (FIXED).** The doubled word is gone from both editions; the plain-text twin was
  regenerated through the house converter, not hand-edited, at widest 118 and zero markup.
- **R8-02 (FIXED).** The root README's exceptions paragraph now says the two LEGACY
  records exist in both editions and names where each lives.
- **R8-03 (FIXED).** The md doctrine folder README states 32 records, 8 listed, and 24
  more — figures the script reproduces against the files on disk.
- **R8-04 (FIXED).** The txt doctrine folder README states the same figures for its shelf.
- **R8-05 (FIXED).** The Modern Log README now says all 55 source log records have
  Markdown editions, which the shelf counts and the pairing gate both prove.
- **R8-06 (FIXED).** The review's open question — Modern shelves omit Category 9 — is
  settled by the records, not by owner ruling: the doctrine defines twelve categories
  including Category 9, Transformation and Utilization, and no Modern log dossier claims
  it; the three Category 9 records belong to Legacy anomalies. The eleven-shelf Modern
  layout is correct by absence, and the README now says exactly that instead of implying a
  shelf that cannot exist. This is the honest-README repair the review itself suggested
  for the intentional case.

All six are registered in `measure_review_findings.py` as Review 8 (R8-01 through R8-06),
with each detector carrying its evidence. The ledger now reads seventy-nine findings:
seventy-six fixed, three false, zero open, zero partial, zero stale.

## The review's other observations, dispositioned

- **R2-09, R4-09, OD-2 listed as open.** Stale at its own baseline: the owner rulings were
  executed in `d698aa7`, which `d836ad1` contains, and the findings instrument reads them
  FIXED under the recorded rulings (the un-written-type flags stand in both Class
  References; the jug's Site-04 note is confirmed canon). The reviewer read the
  consultation memo but did not run the findings instrument.
- **Commit dates after the 2026-12-06 review date.** Metadata only, as the review says;
  no content finding, no action.
- **What the pass did not cover** — full canon-consistency reading — stands as recorded.
  The gates prove structure and pairing, not canon.

## Verification

`ci_check.py` reads fifty-two defect keys, all zero. `gate_audit.py` tests fifty-three
gates, fifty-three fired, zero blind. `measure_review_00.py` reads four findings, four
fixed. `git diff --check` is clean. This pass's push is the one the reset reviewer could
not make from its sandbox.

## The fourth reset, and a new recovery variant

The sandbox reset struck during this pass's commit: HEAD itself was rewound to the session
base, so the first commit recorded a nineteen-hundred-file phantom cascade against the old
layout and the push was rejected as non-fast-forward. The mess commit's tree was exactly
the intended state (the true tip plus this pass's changes), so the recovery was a fetch
followed by `git reset --soft` onto the fetched tip - HEAD moved, index and worktree
untouched - which reduced the staged diff to the ten files this pass actually changed.
Recommitted as `feb7944` and pushed fast-forward. The recorded lesson now has three
variants: `--mixed` for an index-only rewind, `--hard` for a re-materialized tree, and
`--soft` for a rewound HEAD whose tree is already correct.
