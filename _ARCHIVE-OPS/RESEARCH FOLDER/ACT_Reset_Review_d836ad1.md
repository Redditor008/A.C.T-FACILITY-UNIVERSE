# A.C.T. — Reset review and fixes

**For:** owner and future AI reviewer
**Branch:** `arena/01a0ab57-a-c-t-facility-universe` (not `main`)
**Baseline commit reviewed:** `d836ad1` (remote tip at review time)
**Local fix commit:** `b436b74` on top of `d836ad1`
**Push status:** **NOT PUSHED.** `git push` failed with `could not read Username for 'https://github.com'`. The sandbox has no GitHub credentials. The commit exists only in the local clone at `/home/user/act-reset`. It must be pushed from an authorised machine or by a user with credentials.

## 00 — Scope and baseline

The branch had moved from `42a8054` (last review) through `1895c3b` (site/floor review) to `d836ad1`, which is 449 commits in total. The reset started from a fresh clone of the named branch at `d836ad1`.

Before fixing anything, I checked the two findings from the last site/floor review against the current tree:

- **ABYSS floor scope (previously F-1 vs. regional dossiers):** resolved by `ee98b70`. The root README, designation reference and continuity policy now say that the ABYSS route below F-1 belongs to the main Facility. Regional dossiers keep their local utility routes. Verified in the root README (lines 77–78, 186–187) and the designation reference (lines 1766–1770).
- **Single-class site type:** resolved by `ee98b70` and `d0d4a60`. Proto-Thal (`AFD-NB-125`) now reads `SITE TYPE: Regional Site`, matching the Global Site Registry. Verified.

## 01 — Gates on the current tree

- `ci_check.py`: 52 defect keys checked, all read 0 (before and after the fixes below).
- `gate_audit.py`: 53 gates tested, 53 fired, 0 blind.
- Repository-wide relative Markdown link check (689 `.md` files): 1 flagged link, `_ARCHIVE-OPS/RESEARCH FOLDER/2026-11-21_Record_Sweep_Diff.md` → `target`. This is a code sample inside a diff, not a real link. No action.

## 02 — Fixes made (commit `b436b74`, local only)

1. **Doubled function word, a confirmed typo.** `TECH-GOI-014-3-Anti-Global-Anomaly-Modified-Surveillance-Tracking-and-Transport-Interception-Set`, both `TECH_MD` and `TECH_TXT` editions: "read as an argument as well as **as** hardware" → "as well as hardware".
2. **Stale root README exception.** The root README said the two LEGACY records were "intentionally `.txt`-only". Commit `cc4d771` (2026-12-24) created Markdown editions for both, paired across the doctrine trees. The exception text now says both editions exist.
3. **Stale record count in the Markdown doctrine folder README.** `A.C.T .md Document/README.md` said "29 records" and "…and 21 more". The folder holds 32 files. Both figures now read 32 and 24 more. The 29 figure was correct at `1895c3b`, before the LEGACY editions and the later addition were made.
4. **Stale record count in the TXT doctrine folder README.** `A.C.T .txt Document/README.md` said "31 records" and "…and 23 more". The folder holds 32 files. Both figures now read 32 and 24 more.
5. **Stale Markdown-edition count in the Modern Log README.** It said "55 source log records … 54 have Markdown editions." All 55 now have Markdown editions (verified per shelf: 4+4+11+4+5+4+2+11+4+3+3 = 55). The sentence now says "all 55."

Gates after these fixes: `ci_check` 52 keys, all 0; `gate_audit` 53/53 fired, 0 blind.

## 03 — Open questions requiring owner or canon decision (not changed)

- **R2-09 and R4-09** (from the archive's own owner-consultation memo, `2026-12-24_Owner_Consultation_R2-09_R4-09.md`): these need owner rulings and remain open. Nothing was changed for them.
- **Vault archive policy (OD-2)**: still owner-gated per the existing review assessments.
- **Modern Log shelves omit Category 9.** The Modern Log README says the folder "is divided by the twelve categories the doctrine defines", but it lists only 11 Modern shelves. Category 9 (Transformation and Utilization) exists only in the Legacy log shelf. This may be intentional. If it is, the README should say so; if not, Modern Category 9 records would be a content question. Not changed.
- **Commit dates.** Recent commits in this branch are dated 2026-12-24 and 2026-12-25, after the stated review date (2026-12-06). This is metadata only and does not affect the content findings above. Recorded for the owner's awareness.

## 04 — What this pass did not cover

This was a reset pass over repository gates, link integrity, doubled-word typos, folder counts, and the status of prior findings. It was not a full canon-consistency read of every chapter, anomaly, GOI, or technology record. Passing gates do not prove canon consistency.

## 05 — Next steps

1. Push `b436b74` to `arena/01a0ab57-a-c-t-facility-universe` from an authorised clone, or grant push credentials and re-run the push.
2. Owner to rule on R2-09, R4-09, OD-2, and the Modern Category 9 question.
3. Next review pass: floor/site parent-dossier listings and anomaly-to-site manifests, which this pass did not cover in depth.
