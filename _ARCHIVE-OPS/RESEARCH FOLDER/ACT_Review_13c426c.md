# A.C.T. — Review of the remote tip (13c426c): GOI, legacy shelf, root README drift, and carried-over defects

**For:** owner and future AI reviewer
**Branch:** `arena/01a0ab57-a-c-t-facility-universe` (not `main`)
**Reviewed commit:** `13c426c` — the current GitHub tip at review time
**Mode:** review and report only. No universe files were changed in this pass.

## 00 — Status of the last push

The branch moved from `b972d05` to `13c426c`. The only changes are two process files under `_ARCHIVE-OPS/` (`README.md` and the Patch Saver). **No universe content changed.** Consequences:

- The fixes from my previous pass are still **not** on the remote. The Haunting-Terror site-type and log-ID fixes exist only as my local commit `ddb9630`.
- The repository's link defects, the dangling `UFD-NB-990` reference, and the stale counts in this report are all still present on the remote.
- Gates on `13c426c`: `ci_check.py` reads 52 defect keys, all 0. `gate_audit.py` reads 53 gates tested, 53 fired, 0 blind.

## 01 — Findings

Severity is my judgment of reader impact.

### F1 — Technology and GOI index pages link to `main` (high, carried over)

`A.C.T Technology Document/TECH_MD/README.md` has **484** absolute links to `blob/main/A.C.T Universe Document/…`. `A.C.T GOI Document/GOI_MD/README.md` has **63**. None of the 547 targets exists on `main`, which uses an older root folder (`A.C.T_UNIVERSE_DOCUMENT/`). The same targets exist on the working branch, so the fix is to change the ref, or use relative links as the rest of the corpus does. The 236 other absolute links in the corpus use the working branch and all resolve.

### F2 — Two dead links in the Log categories explanation (low, carried over)

`A.C.T .md Document/ACT_Anomaly_Log_Categories_In_World_Explanation.md` links two Legacy log records to `Anomaly Legacy 01 txt/Log/…` with a `.md` extension. The `.md` editions are in `Anomaly Legacy 01 md/Log/` (re-filed in `f5d139a`). Correct target: the `md/Log/` path.

### F3 — Dangling target anomaly in a log (open; canon question, carried over)

`Anomaly Modern md/Log/04-Incident-and-Breach/Magical-Doll-MEW-Stars-Action-Incident-Dossier-AFD-SU-283.md` (line 43) and its TXT twin (line 48) name `TARGET ANOMALY: UFD-NB-990 (5-meter, 3-Headed Crocodilian)`. No record for `UFD-NB-990` exists in any edition, in the anomaly index, or elsewhere in the corpus. The owner must decide whether to write the record, retarget the log, or state in the log that the target is unrecorded. A record would be new canon, so none was created.

### F4 — Stale description of the Legacy Markdown shelf (low, new)

`A.C.T Anomaly Document/README.md` (line 24) describes `Anomaly Legacy 01 md/` as "A small number of legacy-era files in Markdown". The shelf now holds the full set: 27 content files (matching the 27 in `Anomaly Legacy 01 txt/`) and 29 Log dossiers (matching the 29 in the TXT Log). Suggested wording: "Markdown editions of the legacy-era records and their Log".

### F5 — The root README's doctrine counts disagree with the folder (medium, new)

The root `README.md` says:

- line 118 (tree): `(29 doctrine records)`
- line 140 (table): "29 doctrine records" for `A.C.T .md Document/`
- line 141 (table): "Plain-text twins of all 29, plus 2 legacy-only records" for `A.C.T .txt Document/`

Current counts, measured this pass:

- `A.C.T .md Document/` holds **32** doctrine Markdown records, plus its README.
- `A.C.T .txt Document/` holds **32** TXT records, plus its README. Every record pairs exactly with its counterpart; neither tree has an unpaired file.
- The two LEGACY records are **not** txt-only any more. Both have Markdown editions (commit `cc4d771`), and the root README's own exceptions paragraph (line ~205–210) was updated to say so.

The folder's own README now says 32 (`R8-03`, `R8-04`), so the root README and the folder README disagree. The root README's "29" was correct at `1895c3b`, before the two LEGACY editions and one further record were added. Suggested fix: change both counts to 32 and delete "plus 2 legacy-only records". The root README's exceptions paragraph already describes the correct position.

### F6 — "Canonical" label on the TXT shelf conflicts with the twin rule (policy question)

`A.C.T Anomaly Document/README.md` (lines 13 and 21) calls the TXT records "canonical" ("Canonical plain-text records remain in `Anomaly Modern txt/`", and the table's "Canonical modern-era plain-text records and dossiers"). The root README's exceptions paragraph says: "Edits must be mirrored to both twins", which treats the Markdown and TXT editions as equal. A reader could conclude that the Markdown editions are secondary, which the twin rule does not say.

This is a policy question, not a mechanical error: either the TXT edition is the reference text (and the twin rule should say so), or "canonical" should be removed from the landing page. Owner decision.

### F7 — Carried over from the previous pass: Haunting-Terror (open on the remote)

- `Anomaly Modern md/Haunting-Terror-AFD-PL-384.md` (and TXT): `SITE TYPE: Relay Site`. The registry class of `ACT-SUB-01-US-W` is **Sub-Site**. The single-class rule requires the registry class.
- `…/Log/05-Exploration-and-Survey/Haunting-Terror-Perimeter-Audit-AFD-PL-384.md` (and TXT): `CONTAINMENT SITE: Site-Sub-01-US-W`. The doctrine reserves `Site-Sub-[REDACTED]` for redacted names; the installation is not redacted in the log. It should read `ACT-SUB-01-US-W`.

Both fixes are in local commit `ddb9630`, which is not on the remote.

### F8 — Open questions from the previous pass (owner decisions)

- **Aris Thorne's status.** The White Grave dossier (line 382) and Soul Pendant record (line 83) say he is "trapped since 1992". His biography says he returned to active duty in 2001 and is "a primary fixture at Site-01 and Site-02". Both can hold if his active presence and bound consciousness are both intended, but the corpus does not say so.
- **Site-type vocabulary.** `Primary Facility` (8 records, plus one "Primary Facility jurisdiction"), `Mobile manifestation` (3), and `In-Place …` values (2) appear in SITE TYPE fields with no registered site. None is among the five registry classes.
- **Legacy free-text containment.** 22 of 51 containment lines in the Legacy Markdown tree are free text, including `In-Place / Siena Estate Annex (Italy)`, which is not in the registry.

## 02 — Checks that passed

- **GOI registry and dossiers.** 30 dossiers, paired in Markdown and TXT, 30 in the doctrine registry, 30 IDs in the registry list. No IDs in one set and not the other. No duplicate sequence numbers.
- **GOI designation codes.** For all 30 dossiers, the filename's nature code (`BS`, `CP`, `CU`, `GV`, `HY`, `ML`) and alignment letter match the dossier's `NATURE CLASS` and `ALIGNMENT CLASS` fields. Every code used is defined in the GOI README.
- **GOI names.** Every registry entry's name matches its dossier title. The three entries that looked unmatched are ID-only bullet lines with no name to compare.
- **Technology records.** 242 Markdown and 242 TXT, all paired, no duplicate IDs, all header IDs match filenames. The `TECH-ACT-004` reference that looked missing is a false positive: the file is `TECH-ACT-004-004-Series-Amnestic-Compound-System`.
- **Site registry.** All 97 `ACT-…` containment lines in anomaly records resolve to a registered site and name it correctly. All 43 SITE TYPE values tied to an ACT containment line match the registry class, after the Haunting-Terror fix is applied.
- **Floor dossiers and parent sites.** Floor names and numbers match the parent dossiers across nine installations. Immediate neighbour names and numbers match.
- **Signature residents.** The five regional-site signature residents each resolve to an anomaly whose containment line names the same site.
- **Anomaly index.** All 64 designation records (36 Modern, 25 Legacy, 3 ITHYOS) are listed. Every designation-bearing Markdown and TXT file on all four shelves is linked, and all 130 index links resolve.
- **ITHYOS designation chain.** `ENTITY-000 → UFD-CH-000 → AFD-CH-000` is stated consistently in the designation reference, the intake record, the file standard and the log. The `AFD-CH-000` stage is the verified form of the same record, so it needs no separate file.
- **Format examples.** Unresolved designations such as `AFD-CH-999` and `AFD-OB-042` appear only in the format standards as examples.
- **Site IDs.** Every `ACT-SITE-` and `ACT-SUB-` ID referenced in the corpus exists in the registry.
- **Typos.** No misspellings found in a 30-word list across the doctrine and technology records.

## 03 — Scope limits

This pass checked links, counts, code fields, registry agreement, record pairing, and a typo list. It did not read GOI dossiers, floor dossiers, chapters or technology records for narrative consistency. Passing gates and passing structural checks do not establish that the canon is consistent.

## 04 — Suggested next actions

1. Push the pending fixes (`ddb9630`: Haunting-Terror) to the branch. Nothing else can be reviewed on GitHub until that push lands.
2. Mechanical fixes with no canon content: F1 (change `blob/main/` to the working branch, or use relative links), F2 (two paths), F4 (landing-page wording), F5 (root README counts: 29 → 32, and remove "plus 2 legacy-only records").
3. Owner decisions: F3 (`UFD-NB-990`), F6 (is the TXT shelf canonical?), F8 (Thorne, site-type vocabulary, Legacy free-text containment).
4. Separately: the repository's default branch is `main`, which has an older layout. A reader who opens the repository without selecting the branch sees that older layout. Whether `main` should be brought up to date is an owner decision.
