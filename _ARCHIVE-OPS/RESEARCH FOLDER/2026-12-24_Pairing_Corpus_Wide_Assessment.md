# 2026-12-24 — pairing made corpus-wide: B1 and R3-06 closed, the missing editions written

**Question put:** extend twin pairing outside the technology tree (B1) and clear the working-file and twin gaps
R3-06 measured, without inventing a word. **Answer:** both findings read *fixed*. A corpus pairing gate now
stands beside the technology one, the two working folders were disambiguated and every working file keeps its
plain-text twin beside it, and the four documents that had only one edition now have both. **73 findings measure
58 fixed, 10 open, 2 partial, 2 false, 1 stale.**

---

## 1. The corpus pairing gate

`CORPUS_UNPAIRED_TWINS` joins `TECH_UNPAIRED_TWINS` in `corpus_numbers.py`, is enforced by `ci_check.py` (now 50
defect keys) and is proved to fire by `gate_audit.py` (now 51 gates, 51 fired, 0 blind) by deleting a GOI
plain-text twin. It reads every content file in the six paired collections — GOI, the doctrine tree, the modern
anomaly tree, ITHYOS, the Legacy trees and the story folder — the way `md_to_txt.py` resolves twins: a mirrored
tree for the collections, siblings beside the source for the story. READMEs are navigation and are exempt.
Working folders are exempt here because R3-06's own detector pairs them.

The measurement found five genuine gaps, and this pass closed all five (sections 3 and 4). The gate reads 0.

## 2. The two working folders, disambiguated

`A.C.T Technology Document/Working Files/` became `A.C.T Technology Document/Technology Working Files/`, so the
two working folders stop sharing a name and exactly one `Working Files` remains, which is the shape the R3-06
instrument requires. Both READMEs were updated: the moved path, the twins rule — *a working file is edited in
both editions or in neither* — and the stale paragraph in the doctrine-side README that still described two CSV
files which have lived in the technology folder all along. The R3-06 detector now checks both folders, so the
rename does not move the files outside enforcement.

`md_to_txt.py` gained the rule that working and personnel folders keep their twins beside the source, the way
the story folder does — a mirrored tree would have put a second `Working Files` body under the paired root and
broken the one-folder shape. All fifteen working documents got their plain-text twins from the converter: two in
the doctrine folder, thirteen in the technology folder. Fourteen conversions, zero markup lines, widest line 118.

## 3. The four missing editions, written word for word

Each was authored from its existing edition by a mechanical inverse of the house converter — box banners become
headings, aligned fields are unspaced, indented lists are flushed, and nothing else moves — and each was checked
word for word against its source: no word missing, no word invented.

- `Personnel-Biography-Senior-Researcher-Aris-Thorne.md` in Personnel Records — the corpus's most-quoted
  recurring voice was the one personnel document with no source edition.
- `The-Infant-State-Scientific-Frustration-Log-LEGACY.md` and
  `The-Unfiled-Registry-The-Black-Ledger-of-the-Five-LEGACY.md` in the doctrine tree — the only two LEGACY files
  in the corpus, and the only two documents with no Markdown edition anywhere in their history.
- `[BLANK]-Communication-Internal-Correspondence-ANM-BL-BL-XXXX.md` in the Modern Log's Communication shelf —
  the log dossier of the BLANK anomaly, whose plain-text edition stood alone.

## 4. R3-06 reads fixed

One `Working Files` folder; zero working documents without a twin across both working folders; zero personnel
files without a Markdown twin. The Personnel Records README lists the biography's two editions and says what
happened.

## 5. The verification run

| Instrument | Result | Exit |
|---|---|---|
| `measure_review_findings.py` | 73 findings: 58 fixed, 10 open, 2 partial, 2 false, 1 stale; B1 and R3-06 read fixed | 0 |
| `ci_check.py` | 50 defect keys checked, all read 0 | 0 |
| `gate_audit.py` | 51 gates tested, 51 fired, 0 blind; the new gate fires on a deleted GOI twin | 0 |
| `validate_goi_register.py` / `validate_crosswalk_links.py` | 0 problems / 0 unresolved | 0 |
| `normalize_list_markers.py --check` | 0 | 0 |
| `corpus_numbers.py` folder and README gates | all 0 with the renamed folder and the new editions | 0 |
| `git diff --check` | clean | 0 |

## 6. Scope note

- The gate's README exemption is the house rule that navigation is not a record; it does not exempt any record.
- The four authored editions are conversions, not rewrites: their words are their existing editions' words. The
  LEGACY pair's Markdown editions did not exist anywhere in the repository's history; these are the first.
- B2, the story twin drift threshold, is untouched and stays open for the owner.

---

*Written 2026-12-24. Sources: Review 3's R3-06 and B1 prescriptions; `md_to_txt.py`'s pairing rules; and the
instruments under `_ARCHIVE-OPS/tools/`.*
