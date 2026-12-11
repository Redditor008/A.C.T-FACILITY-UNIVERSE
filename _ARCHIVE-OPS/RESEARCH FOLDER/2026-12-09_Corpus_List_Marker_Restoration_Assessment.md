# 2026-12-09 — the corpus list markers restored

**Question put:** repair R7-03, the corpus-wide defect the History BOOK pass measured and deliberately left: list
items across the rest of the corpus that lost their marker to a re-wrapping pass, every one provable against the
compiled source volume held in the repository history. **Answer:** the repair is applied. **762 markers were put
back across 62 Markdown files and 9 across 3 plain-text twins**, 208 marker forms were renamed to the forms the
source volume wrote, 4 displaced marker words were dropped, and every adjudication the pass made is recorded here.
The finding R7-03 reads *fixed*.

**The measurement:** **73 findings** across all seven reviews — **52 fixed, 16 open, 2 partial, 2 false, 1 stale**.
This pass closes one: R7-03.

---

## 1. The scope, frozen

The BOOK pass measured the defect by block equality and read it at 573 items across 55 files. This pass re-measured
it at item level — for every item the source volume carried, is it still an item in the file — and the item-level
test reads wider, because it also sees an item that lost its marker inside a block whose wording a later pass
rewrapped: **69 Markdown files**, each with its plain-text twin where one exists, **65 twins**, 134 files in all.
Both lists are frozen at the end of this memo exactly as the repair ran over them.

The item-level comparison over that scope reads **8,867 source items**: before the repair, 8,095 were held as
items and 772 were not; after it, **8,097 are held** and the 9 that are not are adjudicated below. The instrument
is `_ARCHIVE-OPS/tools/verify_source_items.py`, which is kept permanently, because a residual that nobody can
re-measure is a residual nobody can prove.

## 2. The tool, and the guards each of its failures bought

`_ARCHIVE-OPS/tools/restore_list_markers.py` does the repair. It reads the source volume for each file from
`a17dfd0`, aligns it with the file word by word, finds the items whose opening word is still in the file but no
longer opens an item, and rebuilds only those blocks: the marker the source volume wrote goes back on, the item is
re-wrapped to the house width, and nothing the file already marks is taken away.

Four guards in it exist because the tool first ran without them and each failure was caught and reverted:

- **Blocks that were rewritten are refused.** The repair measures the share of a block's words the source volume
  still carries, with the corpus-wide hyphen-to-em-dash promotion set aside. Below four fifths, the block is left
  alone. This guard is why the rewritten crosswalk lists, the register roadmaps and the technology index were not
  rebuilt.
- **Only a real marker can be lost.** A line the source volume opens with an em dash or an en dash is a sentence a
  wrap put a dash at the front of, not an item; the tool no longer reads one as a lost list item. Six lines of that
  shape — in the Verde Null, Site-01, Site-03, Sub-01 and Sub-05 floor dossiers — were briefly "repaired" by earlier
  revisions of the tool, twice, and both times the corpus was reset and the tool corrected before anything was
  accepted.
- **Tables and fenced code are refused**, because a pipe row is not a list.
- **A source item is assigned to the block that holds most of its words**, not to the block that holds its first
  word, because the first word of an absorbed item sits on the line of the item that swallowed it. The first
  revision of that assignment used the alignment map in the wrong direction and silently skipped the one item the
  whole pass existed to catch — the merged **LEAKING** / **EXPOSURE-ACTIVE** entries in the designation reference.
  The direction was corrected, the corpus was reset, and the repair was applied again from the pristine tree.

The earlier state in which this tool deleted markers that were already present — found by hand, because no gate
read the line-opening markers — is recorded in the Review 4 assessment and is not repeated: the final run deletes
no hyphen, star or number the corpus carried.

## 3. The repair, in figures

| Edition | Blocks | Items | Markers restored | Forms renamed | Marker words dropped |
|---|---|---|---|---|---|
| Markdown, 62 files | 251 | 1,526 | 762 | 208 | 4 |
| Plain-text twins, 3 files | 4 | 27 | 9 | 0 | 0 |

65 files changed in all. The diff reads 898 hyphens, 44 stars and 37 numbers added at line starts, 208 em-dash line
leads removed in favour of the marker the source volume wrote, and **no hyphen, star or number deleted**: added
markers (979) equal restorations (771) plus renames (208) exactly.

## 4. The adjudications

### 4.1 The four dropped marker words are displaced markers, and each was read against its source

The repair drops an unaligned marker token that sits at the *end* of an item, because a dash there is the marker of
the item that follows, displaced onto the wrong line by the same re-wrapping that took the marker away. Each of the
four was read against the source volume before it was accepted:

- `ACT_Internal_Structure_and_Reality_Doctrine_Archive.md:449` — the source carries the operational doctrine as
  eight hyphen items; the file carried `interaction risk. —` at the end of the ASSESS item, with the RESEARCH item's
  marker displaced. The dash was dropped and RESEARCH is marked again.
- `GOI-GV-X-060-Office-for-Witness-Continuance.md:394` — the source list at lines 316-320 is five hyphen items; the
  file carried `effect. — Some Office interventions...` with the Some item's marker displaced onto the wrong line.
- `GOI-HY-U-051-Mysterious-Guild.md:358` — the same shape: `vanguard-assassin. — A separate future-origin equipment
  test record...`, the A-separate item's marker displaced.
- `TECH-ACT-004-004-Series-Amnestic-Compound-System.md:451` — `record absence? — What long-term biological cost...`,
  the What item's marker displaced.

In all four the following item regained its own marker, and no word of either item's text moved.

### 4.2 The 208 renames put the source volume's marker form back

A rename is a line that opens with a marker the source volume did not write there. Every one of the 208 is an
em-dash line lead where the source volume wrote a hyphen bullet, a star, or a number — the line-leads the
2026-09-18 promotion pass put there when a wrap left a mid-sentence hyphen at a line start, sitting on lines that
are genuine list items of a source list. The block-level rule the marker sweep set — one list, one marker, in the
marker the source wrote — is what the renames restore, and the `MIXED_LIST_MARKERS` gate reads 0 after them.

### 4.3 Six em-dash lines are not items, and were left alone

Six lines the item-level verifier reports are sentences the compiled source volume itself wrapped with the dash at
the front — in the Verde Null reserve (line 172), the Site-01 surface transition level (78), the Site-03 vaulting
floor (60), the Sub-01 holding vault (26) and the two Sub-05 levels (380, 74). In each, the previous line is prose
that continues into the dash, the source volume carries the dash in the same position, and Markdown reads no list
into it. **They are not lost markers, and putting hyphens on them would have rewritten six sentences into list
items the source never wrote.** They are recorded here so the verifier's count of 9 is fully accounted for.

### 4.4 Three items sit in blocks the repair must not rebuild, and stay measured

- `00_GOI_Development_Roadmap.md` lines 357-358 — the filing-steps block carries collection paths a later pass
  deliberately rewrote (`Group of Interest Registry collection, Central Archive` where the source volume wrote
  `GOI_MD/`). The block answers for three quarters of its words; the repair refuses it, and steps 1 and 2 keep
  carrying no number.
- `TECH_MD/README.md` line 135 — the index head was deliberately restructured into GitHub links with duplicated
  title lines; the block answers for under a third of its words, and no marker is put back into it. The README's
  *tail* — the numbering rule and the active format rules — is word for word the source volume's, and its four
  lost markers were restored.
- The GOI README was repaired: two blocks, ten items, its filing-step numbers and reading-copy links restored,
  its rewritten paths untouched.

The eleven blocks the guard refused in total: the six GOI crosswalk case-chain blocks (Cairn and Lintel, Keepers of
the Ninth Reliquary, Archivists of the Final Dawn, Mercy of the Quiet Sun, Crown Office of Ash Keys, Mercy Lock
Institute), the three Mercy Lock technology register blocks, the technology index head, and the roadmap
filing-steps block. Every one is a block whose wording a later pass deliberately replaced, and the refusal is the
rule that keeps the repair from guessing.

## 5. The verification run

| Instrument | Result | Exit |
|---|---|---|
| `verify_source_items.py` (frozen scope) | 8,867 source items: 8,097 held, 761 rewritten, 9 reported, all 9 adjudicated in section 4 | 0 |
| `measure_review_findings.py` | 73 findings measured: 52 fixed, 16 open, 2 partial, 2 false, 1 stale | 0 |
| `ci_check.py` | 49 defect keys checked, all read 0 | 0 |
| `gate_audit.py` | 50 gates tested, 50 fired, 0 blind | 0 |
| `validate_goi_register.py` | 30 register rows, 30 dossiers, 44 reserved numbers, 330 field comparisons, 0 problems | 0 |
| `validate_crosswalk_links.py` | 599 links checked, 0 unresolved | 0 |
| `normalize_list_markers.py --check` | 0 mixed blocks, 0 marker lines to fix | 0 |
| `git diff --check` | clean | 0 |
| Dry run of the repair over the frozen scope, after the repair | 0 blocks, 0 items, 0 restored, 0 renamed, 0 dropped — the repair is converged | 0 |

## 6. Scope note — what this memo does not claim

- It does **not** claim every marker the verifier reports is a defect. Six of the nine are the em-dash sentence
  leads of section 4.3, which the source volume itself wrote, and three are the withheld blocks of section 4.4.
- It does **not** claim the wording of the corpus was restored to the source volume. 761 source items are held as
  text that a later pass deliberately rewrote; the repair put their markers back where it could and changed no
  word.
- It does **not** reopen the marker sweep's rulings. Lists written throughout with em dashes remain that file's
  established form, and none was rewritten.
- It does **not** claim the plain-text twins are now byte-identical to their Markdown editions. Nine markers were
  restored in three twins; the twins carry the same item text and the same restored markers, at their own wrap
  widths.
- It does **not** create any new document, and it does **not** touch any file outside the frozen scope, the tools
  folder, the Patch Saver and this memo.

## 7. The frozen scope

The 69 Markdown files the repair ran over:

`A.C.T Anomaly Creation Rule/ACT_Generation_Standard_2026_Update.md`
`A.C.T Universe Document/A.C.T .md Document/ACT_Anomaly_Classification_Manual_Archive.md`
`A.C.T Universe Document/A.C.T .md Document/ACT_Anomaly_Log_Categories_In_World_Explanation.md`
`A.C.T Universe Document/A.C.T .md Document/ACT_Anomaly_Standard_Format.md`
`A.C.T Universe Document/A.C.T .md Document/ACT_Anomaly_Standard_Format_Archive.md`
`A.C.T Universe Document/A.C.T .md Document/ACT_Complete_Designation_and_Class_Reference.md`
`A.C.T Universe Document/A.C.T .md Document/ACT_Divisions_Personnel_and_Operational_Life_Archive.md`
`A.C.T Universe Document/A.C.T .md Document/ACT_Historical_Origin_and_Abyss_Archive.md`
`A.C.T Universe Document/A.C.T .md Document/ACT_Internal_Structure_and_Reality_Doctrine_Archive.md`
`A.C.T Universe Document/A.C.T .md Document/ACT_Personnel_Exposure_E_Class_and_Resilience_Doctrine.md`
`A.C.T Universe Document/A.C.T .md Document/ACT_Site_Map_and_Jurisdiction_Doctrine.md`
`A.C.T Universe Document/A.C.T .md Document/ACT_Standing_Field_Units_and_Cross_Containment_Interaction_Doctrine.md`
`A.C.T Universe Document/A.C.T .md Document/ACT_Transformation_Review_Board_and_Field_Asset_Register_Doctrine.md`
`A.C.T Universe Document/A.C.T .md Document/Site Dossier/ACT-SITE-04-BR-C-Verde-Null-Bio-Reserve.md`
`A.C.T Universe Document/A.C.T .md Document/Site Dossier/Floor Dossier/ACT-SITE-01-US-W-F-9-Surface-Transition-Level.md`
`A.C.T Universe Document/A.C.T .md Document/Site Dossier/Floor Dossier/ACT-SITE-03-JP-E-F-2-Deep-Memetic-and-Infohazard-Vaulting.md`
`A.C.T Universe Document/A.C.T .md Document/Site Dossier/Floor Dossier/ACT-SUB-01-US-W-F-1-Short-Term-Holding-Vault.md`
`A.C.T Universe Document/A.C.T .md Document/Site Dossier/Floor Dossier/ACT-SUB-05-ID-C-F-2-Operations-and-Watch-Level.md`
`A.C.T Universe Document/A.C.T .md Document/Site Dossier/Floor Dossier/ACT-SUB-05-ID-C-F-3-Surface-Cover-Level.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/00_GOI_Development_Roadmap.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/00_GOI_Recovered_Document_Format.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-BS-N-068-Velvet-Provenance-House.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-BS-P-067-Candle-Under-Exchange.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-BS-T-027-Anstrall-Market.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-BS-W-070-Saint-Morrow-Passage.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-BS-X-069-Namewright-Bazaar.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-CP-B-049-DREAM-INC.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-CP-P-054-Lullaby-Works.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-CP-P-056-Saint-Vera-Restoration-Concern.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-CP-W-055-Cairn-and-Lintel.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-CU-N-063-Keepers-of-the-Ninth-Reliquary.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-CU-P-061-The-Kindly-Molt.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-CU-P-064-Last-Bell-Congregation.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-CU-W-066-Archivists-of-the-Final-Dawn.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-CU-X-048-Children-of-the-Deep-CoTD.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-CU-X-062-Choir-of-the-Unforgotten-Name.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-CU-X-065-Mercy-of-the-Quiet-Sun.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-GV-N-058-Crown-Office-of-Ash-Keys.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-GV-P-001-Government-Anti-Anomaly-GAA.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-GV-P-059-Grey-Harbor-Civil-Rescue-Directorate.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-GV-W-057-Bureau-of-Unquiet-Borders.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-GV-X-060-Office-for-Witness-Continuance.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-HY-N-074-Ninefold-Ark.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-HY-P-071-Mercy-Lock-Institute.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-HY-U-051-Mysterious-Guild.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-HY-W-053-Missing-404-Watch-Tower.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-HY-W-073-Lantern-Accord.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-HY-X-052-Amazoo-Circus.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-HY-X-072-Iron-Meridian-Authority.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-ML-X-014-Anti-Global-Anomaly-A-GA.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/GOI-ML-X-050-Liberty-Freedoms-LF.md`
`A.C.T Universe Document/A.C.T GOI Document/GOI_MD/README.md`
`A.C.T Universe Document/A.C.T Technology Document/TECH_MD/00_Technology_Record_Template.md`
`A.C.T Universe Document/A.C.T Technology Document/TECH_MD/README.md`
`A.C.T Universe Document/A.C.T Technology Document/TECH_MD/TECH-ACT-001-Reality-Stabilization-Anchor-System.md`
`A.C.T Universe Document/A.C.T Technology Document/TECH_MD/TECH-ACT-002-Anti-Reality-Mesh-System.md`
`A.C.T Universe Document/A.C.T Technology Document/TECH_MD/TECH-ACT-003-Quantum-Narrative-Buffer-System.md`
`A.C.T Universe Document/A.C.T Technology Document/TECH_MD/TECH-ACT-004-004-Series-Amnestic-Compound-System.md`
`A.C.T Universe Document/A.C.T Technology Document/TECH_MD/TECH-ACT-005-Causal-Static-Generator-System.md`
`A.C.T Universe Document/A.C.T Technology Document/TECH_MD/TECH-ACT-006-Facility-Converted-Aircraft-System.md`
`A.C.T Universe Document/A.C.T Technology Document/TECH_MD/TECH-ACT-009-Chrono-Stuttered-Visors.md`
`A.C.T Universe Document/A.C.T Technology Document/TECH_MD/TECH-GOI-071-1-Mercy-Lock-Gentle-Lock-System.md`
`A.C.T Universe Document/A.C.T Technology Document/TECH_MD/TECH-GOI-071-2-Mercy-Lock-Patient-Bell-Distress-Signal-System.md`
`A.C.T Universe Document/A.C.T Technology Document/TECH_MD/TECH-GOI-071-3-Mercy-Lock-Consent-Ledger-and-Custody-Status-System.md`
`A.C.T Universe Document/A.C.T Technology Document/TECH_MD/TECH-GOI-071-4-Mercy-Lock-Quiet-Room-Low-Stimulation-Care-Architecture.md`
`A.C.T Universe Document/A.C.T Technology Document/TECH_MD/TECH-GOI-071-5-Mercy-Lock-Shielded-Ambulance-Transfer-System.md`
`A.C.T Universe Document/Junior Handbook/ACT_Orientation_Handbook.md`
`AI OPERATIONS RULES/ACT_Anomaly_Generation_AI_Guide.md`
`AI OPERATIONS RULES/ACT_Updated_Anomaly_Generator.md`

The 65 plain-text twins:

`A.C.T Universe Document/A.C.T .txt Document/ACT_Anomaly_Classification_Manual_Archive.txt`
`A.C.T Universe Document/A.C.T .txt Document/ACT_Anomaly_Log_Categories_In_World_Explanation.txt`
`A.C.T Universe Document/A.C.T .txt Document/ACT_Anomaly_Standard_Format.txt`
`A.C.T Universe Document/A.C.T .txt Document/ACT_Anomaly_Standard_Format_Archive.txt`
`A.C.T Universe Document/A.C.T .txt Document/ACT_Complete_Designation_and_Class_Reference.txt`
`A.C.T Universe Document/A.C.T .txt Document/ACT_Divisions_Personnel_and_Operational_Life_Archive.txt`
`A.C.T Universe Document/A.C.T .txt Document/ACT_Historical_Origin_and_Abyss_Archive.txt`
`A.C.T Universe Document/A.C.T .txt Document/ACT_Internal_Structure_and_Reality_Doctrine_Archive.txt`
`A.C.T Universe Document/A.C.T .txt Document/ACT_Personnel_Exposure_E_Class_and_Resilience_Doctrine.txt`
`A.C.T Universe Document/A.C.T .txt Document/ACT_Site_Map_and_Jurisdiction_Doctrine.txt`
`A.C.T Universe Document/A.C.T .txt Document/ACT_Standing_Field_Units_and_Cross_Containment_Interaction_Doctrine.txt`
`A.C.T Universe Document/A.C.T .txt Document/ACT_Transformation_Review_Board_and_Field_Asset_Register_Doctrine.txt`
`A.C.T Universe Document/A.C.T .txt Document/Site Dossier/ACT-SITE-04-BR-C-Verde-Null-Bio-Reserve.txt`
`A.C.T Universe Document/A.C.T .txt Document/Site Dossier/Floor Dossier/ACT-SITE-01-US-W-F-9-Surface-Transition-Level.txt`
`A.C.T Universe Document/A.C.T .txt Document/Site Dossier/Floor Dossier/ACT-SITE-03-JP-E-F-2-Deep-Memetic-and-Infohazard-Vaulting.txt`
`A.C.T Universe Document/A.C.T .txt Document/Site Dossier/Floor Dossier/ACT-SUB-01-US-W-F-1-Short-Term-Holding-Vault.txt`
`A.C.T Universe Document/A.C.T .txt Document/Site Dossier/Floor Dossier/ACT-SUB-05-ID-C-F-2-Operations-and-Watch-Level.txt`
`A.C.T Universe Document/A.C.T .txt Document/Site Dossier/Floor Dossier/ACT-SUB-05-ID-C-F-3-Surface-Cover-Level.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/00_GOI_Development_Roadmap.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/00_GOI_Recovered_Document_Format.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-BS-N-068-Velvet-Provenance-House.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-BS-P-067-Candle-Under-Exchange.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-BS-T-027-Anstrall-Market.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-BS-W-070-Saint-Morrow-Passage.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-BS-X-069-Namewright-Bazaar.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-CP-B-049-DREAM-INC.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-CP-P-054-Lullaby-Works.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-CP-P-056-Saint-Vera-Restoration-Concern.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-CP-W-055-Cairn-and-Lintel.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-CU-N-063-Keepers-of-the-Ninth-Reliquary.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-CU-P-061-The-Kindly-Molt.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-CU-P-064-Last-Bell-Congregation.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-CU-W-066-Archivists-of-the-Final-Dawn.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-CU-X-048-Children-of-the-Deep-CoTD.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-CU-X-062-Choir-of-the-Unforgotten-Name.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-CU-X-065-Mercy-of-the-Quiet-Sun.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-GV-N-058-Crown-Office-of-Ash-Keys.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-GV-P-001-Government-Anti-Anomaly-GAA.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-GV-P-059-Grey-Harbor-Civil-Rescue-Directorate.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-GV-W-057-Bureau-of-Unquiet-Borders.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-GV-X-060-Office-for-Witness-Continuance.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-HY-N-074-Ninefold-Ark.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-HY-P-071-Mercy-Lock-Institute.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-HY-U-051-Mysterious-Guild.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-HY-W-053-Missing-404-Watch-Tower.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-HY-W-073-Lantern-Accord.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-HY-X-052-Amazoo-Circus.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-HY-X-072-Iron-Meridian-Authority.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-ML-X-014-Anti-Global-Anomaly-A-GA.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/GOI-ML-X-050-Liberty-Freedoms-LF.txt`
`A.C.T Universe Document/A.C.T GOI Document/GOI_TXT/README.txt`
`A.C.T Universe Document/A.C.T Technology Document/TECH_TXT/00_Technology_Record_Template.txt`
`A.C.T Universe Document/A.C.T Technology Document/TECH_TXT/README.txt`
`A.C.T Universe Document/A.C.T Technology Document/TECH_TXT/TECH-ACT-001-Reality-Stabilization-Anchor-System.txt`
`A.C.T Universe Document/A.C.T Technology Document/TECH_TXT/TECH-ACT-002-Anti-Reality-Mesh-System.txt`
`A.C.T Universe Document/A.C.T Technology Document/TECH_TXT/TECH-ACT-003-Quantum-Narrative-Buffer-System.txt`
`A.C.T Universe Document/A.C.T Technology Document/TECH_TXT/TECH-ACT-004-004-Series-Amnestic-Compound-System.txt`
`A.C.T Universe Document/A.C.T Technology Document/TECH_TXT/TECH-ACT-005-Causal-Static-Generator-System.txt`
`A.C.T Universe Document/A.C.T Technology Document/TECH_TXT/TECH-ACT-006-Facility-Converted-Aircraft-System.txt`
`A.C.T Universe Document/A.C.T Technology Document/TECH_TXT/TECH-ACT-009-Chrono-Stuttered-Visors.txt`
`A.C.T Universe Document/A.C.T Technology Document/TECH_TXT/TECH-GOI-071-1-Mercy-Lock-Gentle-Lock-System.txt`
`A.C.T Universe Document/A.C.T Technology Document/TECH_TXT/TECH-GOI-071-2-Mercy-Lock-Patient-Bell-Distress-Signal-System.txt`
`A.C.T Universe Document/A.C.T Technology Document/TECH_TXT/TECH-GOI-071-3-Mercy-Lock-Consent-Ledger-and-Custody-Status-System.txt`
`A.C.T Universe Document/A.C.T Technology Document/TECH_TXT/TECH-GOI-071-4-Mercy-Lock-Quiet-Room-Low-Stimulation-Care-Architecture.txt`
`A.C.T Universe Document/A.C.T Technology Document/TECH_TXT/TECH-GOI-071-5-Mercy-Lock-Shielded-Ambulance-Transfer-System.txt`

---

*Written 2026-12-09. Sources: the compiled source volume held in the repository history at `a17dfd048`; the corpus
as the History BOOK pass left it at `93400ed`; the Review 4 assessment's record of the flawed intermediate state;
and the tools under `_ARCHIVE-OPS/tools/`.*
