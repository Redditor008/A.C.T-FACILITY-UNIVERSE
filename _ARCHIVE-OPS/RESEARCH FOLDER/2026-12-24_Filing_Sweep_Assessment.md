# 2026-12-24 — the filing sweep: four findings closed by putting files where the house says they live

**Question put:** clear the mechanical findings the fix list marked as needing no canon ruling — F-12, F-14, F-15,
R3-07 — renaming, re-filing and correcting rather than inventing. **Answer:** all four are fixed. **73 findings now
measure 56 fixed, 12 open, 2 partial, 2 false, 1 stale.** No record's wording changed except the one clearance value
the F-15 finding named, and the new home folders carry READMEs so the gates that count folders still read zero.

---

## 1. F-12 — no folder is named with a file extension

Four folders carried extensions in their names, following the shape the Modern tree had already abandoned:

- `Anomaly Legacy 01.md` → `Anomaly Legacy 01 md`
- `Anomaly Legacy 01 .txt` → `Anomaly Legacy 01 txt`
- `ITHYOS .md` → `ITHYOS md`
- `ITHYOS .txt` → `ITHYOS txt`

Twenty-seven files referenced the old names — folder READMEs, the log-shelf READMEs inside the Legacy txt tree, the
anomaly record index, the log-categories doctrine, the continuity policy and its twin, the root README, and three
tools that hardcode the collection roots (`md_to_txt.py`'s pairing map, `gate_audit.py`'s injection paths,
`measure_review_findings.py`'s ITHYOS and Legacy paths). All twenty-seven were rewritten, in raw and URL-encoded
forms. The review memos and the Patch Saver's historical entries were deliberately left spelling the old names,
because they are the record of what the tree was called when they were written.

## 2. F-14 — the two 2026 subject profiles leave the record tree

`HIGENMARU_KORIN_2026_UPDATED_PROFILE` and `KAZUMI_MORI_2026_UPDATED_PROFILE`, both editions, moved from the modern
record folders to `A.C.T Universe Document/Personnel Records/` — the home Review 2 gave them. No corpus file linked
to them; the Personnel Records README now lists all four files and says why they are there.

## 3. R3-07 — the MEW ephemera have their own shelf

The three recovered MAGICAL MEW artefacts, both editions, moved to a new
`A.C.T Universe Document/Stories and Ephemera/` folder — again the home Review 2 prescribed for the ephemera class.
The primary record and the four log dossiers of AFD-SU-283 stay exactly where they were: records about an anomaly
belong in the record tree, ephemera that surround it do not. The new folder carries a README, so
`FOLDERS_WITHOUT_README`, `THIN_READMES` and `README_DEAD_ENDS` all still read zero. The Modern md README's count
and narrative were updated to say what left and when.

## 4. F-15 — one clearance value, corrected to its record

The depth-cognition interview dossier of AFD-SU-855 carried `CLEARANCE REQUIRED: Level 4 / Artificial Cognition
Desk` against its record's and its sibling dossier's `Level 3`. The corpus convention is equality: 36 record-dossier
pairs carry the same level and 10 differ, so the minority line was brought to the record. The dossier now reads
Level 3 in both editions, and the log-categories doctrine now states the rule in its own section 3: the dossier
repeats its record's clearance level, with the producing desk after it.

**Recorded for the owner:** if the intended doctrine is that some dossiers sit one level above their record, the
finding's own instrument cannot express it — its fixed state is agreement plus a stated rule — and one line
restores Level 4 while the doctrine sentence changes with it. The nine other level-differing pairs in the corpus
are outside this finding's scope and were left alone.

## 5. The verification run

| Instrument | Result | Exit |
|---|---|---|
| `measure_review_findings.py` | 73 findings: 56 fixed, 12 open, 2 partial, 2 false, 1 stale; F-12, F-14, F-15 and R3-07 read fixed | 0 |
| `ci_check.py` | 49 defect keys checked, all read 0 | 0 |
| `gate_audit.py` | 50 gates tested, 50 fired, 0 blind | 0 |
| `validate_goi_register.py` | 0 problems | 0 |
| `validate_crosswalk_links.py` | 0 unresolved | 0 |
| `normalize_list_markers.py --check` | 0 mixed blocks, 0 marker lines to fix | 0 |
| `corpus_numbers.py` | `FOLDERS_WITHOUT_README 0`, `THIN_READMES 0`, `README_DEAD_ENDS 0` | 0 |
| `git diff --check` | clean | 0 |

## 6. Scope note

- The nine other record/dossier level differences in the corpus are measured, not repaired; they predate this pass
  and closing them is a ruling on which direction the exception runs.
- The remaining non-record files Review 2 listed — the tales, the diary, the songs, the legacy list, the blank
  record — stay in the modern record folder. Moving them was R2-07's finding, R2-07 reads fixed, and this pass did
  not reopen it.
- The four extension-named folders were renamed, not merged; every file inside kept its relative path.

---

*Written 2026-12-24. Sources: Review 2's filing plan for the profiles and the ephemera; the pairing map in
`md_to_txt.py`; and the instruments under `_ARCHIVE-OPS/tools/`.*
