# Review 00 — The Archive's Own Audit — 2026-12-24

Owner directive: *now you on your own do a literal 00 review.* Reviews 1 through 7 arrived
as owner-uploaded documents and this archive measured itself against them. Review 00 is the
archive reviewing itself: a literal sweep of all 629 Markdown editions and their plain-text
twins, read as a filing system and a metadata set — the surfaces the earlier reviews, which
read content and continuity, never treated as their subject. It is numbered 00 after the
registry's own Foundational Reserve: the review that starts from the shelves themselves.

The instrument is `_ARCHIVE-OPS/tools/measure_review_00.py`. It measures three findings and
prints the sweep's clean checks as the method record. All three findings were repaired in
the same pass, and each detector proves the repair from the tree.

## R00-01 — the Legacy Log collection stood misfiled (FIXED)

All forty-one Markdown editions — twenty-nine Log dossiers and the twelve READMEs that
navigate them — lived in `Anomaly Legacy 01 txt/Log`, with no Markdown-tree counterpart at
all. Three facts proved the misfiling rather than a convention: the READMEs' own text
served "Anomaly Legacy 01 md"; Modern's identical collection sits entirely in the md tree
with only txt twins in the txt tree; and the converter, the pairing gate and the shelf
gates all model the world where Markdown lives in md trees. The collection was re-filed
with `git mv` into `Anomaly Legacy 01 md/Log`, shelf for shelf; the twenty-nine txt twins
stayed in the txt tree; the twelve READMEs, whose text already said "Anomaly Legacy 01
md", had their dossier links re-pointed from the beside-twins they could see from the old
shelf to the Markdown editions now actually beside them — the house style the Modern
category READMEs set. The pairing gate's Legacy Log special case (siblings inside the txt
tree) was retired: the Legacy shelf now pairs across the two trees like every other shelf,
and the folder-README gate's parallel rule was generalized from Modern to both anomaly
shelves.

## R00-02 — the ITHYOS Log shelf was unknown to the converter (FIXED)

`ITHYOS Log` is a sibling-layout shelf: two dossier pairs with twins beside the source,
plus three navigation READMEs. The converter's `SIBLING_ROOTS` knew the working and
personnel folders that behave exactly this way, but not ITHYOS Log — so an edit to either
dossier could never regenerate its twin through the house tool. `ITHYOS Log` joined
`SIBLING_ROOTS`, and the detector resolves every edition in the shelf before it reads
FIXED.

## R00-03 — the Class Reference stated a stale word count (FIXED)

The live reference's introduction stated **13,097 words** — the count of an edition three
passes ago — while the file held 13,983, and the archive wrapper mirrored a third figure.
The house rule (the `_ARCHIVE-OPS` README's own) is that a figure the archive states must
be a figure the script can reproduce. Both stated counts were converged to the live
edition's actual 13,983, and the archive was re-synced to the live text — the first
rebuild accidentally left two Sync Declarations, which the pass caught and reduced to one.
The stated count is now a standing CI key: `REFERENCE_STATED_WORD_COUNT`, the fifty-first
defect key in `corpus_numbers.py` and `ci_check.py`, and the gate audit proves the key can
fire by adding one word to the reference. One word in the file now moves the gate.

## The sweep record (the review's method, all clean)

README links broken: 0 (after URL decoding, corpus-wide). Files without exactly one H1: 0.
Date fields: DD/MM throughout (49 first-components over 12 prove the format; none in
second position), no FILE LAST UPDATED before its FILE CREATED. Threat levels outside
0–10: 0. Containment class values neither defined in the reference nor in-world blank
forms: 0 — the `[BLANK]` and `[INERT → [BLANK]]` values belong to the BLANK record and the
RCT template's blanking example, by design. GOI register: 30 rows, 30 dossiers, 1:1 both
directions. Site dossiers: 56 md ↔ 56 txt, unmatched 0. Primary-record designations: 61
distinct, zero collisions — the 54 designation values shared across files are all a parent
record with its evidence dossiers, which the instrument's own scope rule treats as one
record's editions, not reuse. Junior Handbook, Stories and Ephemera and Personnel Records:
complete beside-twin pairs.

Also checked and found already conforming: the Modern txt tree holds no non-README
Markdown; the A.C.T .txt Document tree holds only READMEs; every threatened count the
older ledger quotes (the sixty-two classed modern records, the thirty groups, the
forty-four reserved numbers) reproduces.

## The instruments

- `measure_review_00.py` — new; three findings, all FIXED, plus the sweep record.
- `md_to_txt.py` — `SIBLING_ROOTS` gains "ITHYOS Log" (R00-02).
- `corpus_numbers.py` — new key `REFERENCE_STATED_WORD_COUNT` (R00-03); the Legacy pairing
  special case retired in favour of cross-tree pairing (R00-01); the folder-README
  parallel rule generalized to the Legacy shelf.
- `ci_check.py` — 51 defect keys enforced, all read 0.
- `gate_audit.py` — one new mutation test: appending a word to the reference must fire the
  stated-count key. 52 tests, 52 fired, 0 blind.
- `measure_review_findings.py` — untouched; still reads seventy-three findings: seventy
  fixed, three false, zero open, zero partial, zero stale.

## The reset, again

The sandbox reset struck a second time mid-pass (the working tree's git state rewound to
the session base while HEAD pointed at the pass's own commit). The documented recovery —
fetch the session branch, `git reset --mixed` onto it — was applied before any file moved;
the failed first move attempt touched nothing, and the recovery brought the full pass
state back byte for byte. No work was lost.

## Where Review 00 leaves the archive

The original ledger stands discharged at seventy fixed and three false. Review 00 adds
three findings, both repaired and measured, and one new standing gate. The archive now
audits its own filing, pairing, converter coverage and stated figures on every run — the
next misfiled shelf, unrecognized twin layout or unreproducible figure cannot accumulate
silently.

## Continuation (same day): R00-04 — the twins that predated their declarations

The `p` continuation swept what Review 00's first run did not: not whether twins exist,
but whether they are **current**. All 563 paired content editions corpus-wide were checked
for declaration and flag parity — a marker present in the Markdown edition and absent from
its twin. Four stale twins surfaced: the Classification Manual, Divisions, the GOI Registry
and Historical Origin archives had their Archive Standing declarations stamped in the
declaration pass *after* their txt twins had been generated, so all four twins predated the
declaration and said nothing about their archives' standing. All four were regenerated
through the house converter (widest 118, zero markup lines).

The parity rule now stands as the fifty-second CI key, `CORPUS_TWIN_DECLARATION_DRIFT`,
with the gate audit proving it fires when a stamp reaches an md and not its twin
(53 tests, 53 fired, 0 blind). Two suspected twinless editions resolved as false alarms —
the Working Files drafts pair beside the source, which the first sweep's resolver missed.
Review 00 now reads four findings, four fixed; the original ledger is untouched at seventy
fixed, three false.

The sandbox reset struck a third time during this continuation, and for the first time it
re-materialized the working tree at the session base rather than only rewinding the index.
The documented `--mixed` recovery was insufficient for that variant; `git reset --hard`
onto the session branch restored the full pass state from the remote. No work was lost —
the lesson is recorded: after any reset, verify HEAD against the remote before touching
files.
