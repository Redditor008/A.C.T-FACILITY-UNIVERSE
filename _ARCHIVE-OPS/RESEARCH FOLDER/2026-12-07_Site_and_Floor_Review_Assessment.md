# A.C.T. — Site and floor continuity review of `1895c3b`: assessment and repair

**Audience:** owner and another AI reviewer **Branch:** `arena/01a0ab57-a-c-t-facility-universe` **Commit reviewed:**
`1895c3beaa06def76d3c8e2f56072398b9254e26` **Review date:** 2026-12-07 **Companion memo:**
`2026-12-06_Review_4_Proofreading_Continuity_Assessment.md` — the authoritative matrix this one extends
**Source review:** `ACT_Site_Floor_Review_1895c3b.md`, a bounded first pass, review and report only

## 1 — What the site and floor review found, and what it declined to do

The review is a bounded pass over the five regional sites, the four numbered sub-sites, the 46 Markdown floor dossiers
and selected anomaly-to-site connections. It compared the floor registry-summary names and the immediate above/below
labels across all 46 floor dossiers, then read selected primary doctrine, registry, site, floor, handbook and anomaly
passages. It is not an end-to-end proofread of 46 dossiers and not a full site or canon audit, and it says so.

It reports two findings, and both reproduce against the current checkout. Neither is stale.

**Finding 01 — a universal floor rule against site-specific geography.** The root README and the controlling
designation reference stated that below `F-1` only the ABYSS access route continues, with no site-specific exception,
while the regional floor dossiers say in terms that there is no abyssal access beneath their installation.

**Finding 02 — a repeated site-type label in the anomaly metadata.** Twenty-nine modern anomaly records name a
registered regional site in their own `CONTAINMENT SITE` field and call that installation a Primary Site.

The review's third result was positive and is preserved rather than re-claimed: all 46 Markdown floor dossiers across
the nine numbered installations agree with their immediate floor neighbours on both the adjacent number and the
adjacent name, with "None numbered" reported in the expected direction at each end. That check bounds the adjacency
labels only. It does not establish that every narrative paragraph, parent-site dossier, map, operational route, access
permission or incident timeline agrees, and this pass did not redo it.

**The review stopped where a canon question began, and that was the right place to stop.** Its suggested action on
Finding 01 was to find the governing floor doctrine and determine whether the ABYSS sentence was intended only for the
Primary Facility, and to treat the result as an evidenced wording conflict rather than permission to decide canon
unilaterally. Its suggested action on Finding 02 was to check the hierarchy and the metadata creation history before
changing anything, and explicitly not to replace 29 labels on the basis of the report.

Both questions are answerable from the corpus, and the answers are recorded below with the evidence that settles them.
Where the corpus does not settle a question, it is recorded as open rather than closed.

## 2 — R6-01: the ABYSS route below F-1 is the main Facility's

### 2.1 The evidence

The review quoted the two generalized statements and the dossiers that contradict them. Both sides were read in full.

**The general statements.** The root README carried the rule twice — once in the Core Identity Notes and once in the
Floor canon bullet — and the designation reference carried it in the III-5 reading rule. The designation reference
states in the same breath that "F-1 is always the deepest numbered floor **of an installation**", and its reading
example names the regional site Redwood Veil, so a universal reading was available to any reader.

**The site-specific geography.** All nine F-1 dossiers were read, not sampled. Four of them state the negative
directly: "There is no abyssal access beneath this site" — Redwood Veil, White Grave Station, the Kurokawa Archive
Node and the Verde Null Bio-Reserve. What lies below each F-1 is local: deep utility and emergency routing at Redwood
Veil, permafrost and the station's deepest utility routing at White Grave, the node's deep utility routing corridors
at Kurokawa, the reserve's deep utility routing at Verde Null, the relay's deep utility routing at Glass Orchard
Relay, permafrost at Frost Hollow Depot, the annex's deep utility routing at Silent Reed Annex, and island geology
with deep utility routing at Ash Tide Watchpoint.

Nusantara Deep Relay is the interesting case and it is worth stating precisely, because it is the one installation
that does talk about the abyss at depth. Its F-1 lies over the island's geological structure and the relay's deep
monitoring infrastructure, with deep-earth sensor arrays running into the island's foundation. It has **no** ABYSS
access route. What it has is a review chain: the F-1, F-2 and F-4 dossiers repeatedly route "deep-earth files that may
correlate with the structure beneath the Primary Facility" under a restricted review chain that sits beyond normal
site governance. That is a regional installation handling records about the main Facility's structure, not a regional
installation with its own ABYSS access route.

**The governing doctrine, which the review asked for.** Two live doctrines already scope the terminology to the main
Facility, and neither had to change:

- The Anomaly Classification Manual's breach-response rule carries the floor reference: "**F-1** is the deepest
  numbered floor of the main Facility (floor designations run **F-1** deepest upward to **F-N** at surface level);
  'closing F-1 to the outside' seals the deepest access route during a breach response."
- The historical doctrine places the ABYSS foundation under the main Facility and describes the site network growing
  out of it without severing from it: the sites were "distributed without severing them from the ABYSS foundation
  below the main Facility."

The archived classification manual carries the same main-Facility floor reference as the live one, word for word and
only re-wrapped. The archive copy already agreed with the live edition, so it was not edited. Policy 2.3 treats
unplanned drift between an archive copy and its source as a maintenance issue; here there was no drift to repair.

### 2.2 The decision

The general statement was the wrong side of the record. The ABYSS is a non-numbered stratum beneath the
**main Facility**, and the route that continues below F-1 is that Facility's. A regional installation's F-1 is
followed by its own local works.

This is a narrowing, not a rewrite. No sentence of canon changed meaning, no designation changed, no site changed, and
the rule the general statement was reaching for is still stated — it is now stated where it holds.

### 2.3 What changed

Four live documents, each in its Markdown edition and in its plain-text twin. Eight files.

| File | Passage | What it says now |
|---|---|---|
| `README.md` | Core Identity Notes, the ABYSS bullet | The ABYSS is below the main Facility's floor system; below `F-1` only the ABYSS access route continues, and that route belongs to the main Facility alone; every other installation has its own local sub-F-1 works |
| `README.md` | Floor canon bullet | `F-1` is the deepest numbered floor of an installation; below `F-1` only the ABYSS access route continues, and that route belongs to the main Facility alone |
| `A.C.T Universe Document/README.md` | The floors | Below `F-1` there is no numbered floor; at the main Facility that is where the ABYSS access route continues, and a regional installation has its own local works beneath its F-1 instead |
| `ACT MAIN STORY/05-ACT_Continuity_Policy.md` | 2.5, site and floor canon | Below F-1 only the ABYSS route continues **at the main Facility**; every other installation has its own local sub-F-1 works, unless later doctrine explicitly says otherwise |
| `ACT_Complete_Designation_and_Class_Reference.md` | III-5 reading rule | Below F-1 only the ABYSS access route continues, and that route belongs to the main Facility alone; a regional installation's F-1 is followed by its own local works — utility routing, geology, or monitoring infrastructure — and not by an ABYSS access route |
| `ACT_Complete_Designation_and_Class_Reference.md` | III-6, Do not confuse with | The ABYSS is the main Facility's deeper access route, not a numbered floor |

The continuity policy is the document that governs where story and doctrine disagree, so it is the right place for the
ruling, and it was changed alongside the two orientation documents rather than after them.

### 2.4 What deliberately did not change

- **No floor dossier was touched.** All 46 Markdown floor dossiers and their plain-text twins are exactly as they
  were. The local utility, permafrost, geological and sensor infrastructure the review quoted is still there, and the
  negative statements about abyssal access are still there.
- **No regional ABYSS route was invented.** Nothing was added beneath a numbered installation.
- **The ITHYOS seismic dossier was left alone, deliberately.** It carries two ABYSS-route mentions, and the review
  flagged them for contextual adjudication. The adjudication is that they are correct: the dossier is a Primary
  Facility record, with `CONTAINMENT SITE: Primary Facility / ABYSS Floor / Final Contact Vault` and
  `CLEARANCE REQUIRED: O5 Access / ABYSS Access Only`. Its ABYSS mentions are already scoped to the installation that
  owns the ABYSS, and rewriting them would have broken a correct record.
- **The archived classification manual was left alone.** It is evidence, and it already carried the main-Facility
  scope.
- **`docs/index.html` was left alone.** It contains no F-1 or ABYSS wording.

## 3 — R6-02: `SITE TYPE` is one exclusive registry class

### 3.1 The evidence

The review asked whether "Primary Site" and "Regional Site" are exclusive site types or overlapping dimensions, and
asked for the hierarchy and the metadata creation history to be checked before anything was changed. Both were
checked.

**The hierarchy.** The Global Site Registry is the authority and it is unambiguous. All five numbered installations —
`ACT-SITE-01-US-W` Redwood Veil Complex, `ACT-SITE-02-RU-N` White Grave Station, `ACT-SITE-03-JP-E` Kurokawa Archive
Node, `ACT-SITE-04-BR-C` Verde Null Bio-Reserve and `ACT-SITE-05-ID-C` Nusantara Deep Relay — carry
`Site Type: Regional Site`. All five sub-sites carry `Sub-Site`.
**No Primary Site installation is registered at all.** The Site Registry File Standard gives the template a single
field, `SITE TYPE: [Primary Site / Regional Site / Sub-Site / Relay Site / Black Site]`, and its clarification section
states that "Site Type is about command class". The Site Doctrine and Installation Structure document lists the same
five classes as five separate categories and gives the Site Type field the same five values.

A field that takes one value out of a closed list of classes is an exclusive class. There is no dimension on which a
Regional Site could also be a Primary Site.

**The creation history.** The labels predate the current repository layout. At the session base commit the same
records already carried `Primary Site` while naming a numbered regional site, and the legacy records at
`ACT-SITE-05-ID-C` that are correct today — Maid-Of-Gear, The Forgotten Serpent and The Sixteenth-Second-Stone —
already used `Regional Site` there, so the correct label has always been in use for the same installation. This is
drift inside the metadata, not a disagreement about the canon.

**The legacy edition is the corpus's own evidence that the vocabulary is exclusive.** The legacy shelf uses
`Primary Facility` for the central body in seven records and `Regional Site` for three records that name numbered
sites, and it never uses `Primary Site` for a numbered site and `Primary Facility` for the same one in the same field.
Each record carries one class.

**The review's own observation resolves the ambiguity in the prose.** It noted that the Global Site Registry calls the
five numbered sites "primary SITES" in its floor-dossier introduction while their registry entries say `Regional Site`.
That is a series-versus-class collision in the prose, and it is the source of the defect: a writer reading "primary
SITE" as the parent installation of the SITE series, and writing the class name `Primary Site` into the metadata field
instead of the registry's `Regional Site`.

### 3.2 The decision

`SITE TYPE` holds **one** registry class, and that class is the class of the installation the record names in its own
`CONTAINMENT SITE` field. A record held at a numbered SITE is `Regional Site`. The classes are exclusive.

The fix is robust under either reading of the class definitions, which matters because the definitions were not put in
question. If Primary Site is the central installation itself, as the designation reference has it, then a record at
`ACT-SITE-04` calling itself a Primary Site is plainly wrong. If Primary Site is a near-central peer class, as the
anomaly-generation guide has it, it is still wrong, because the registry classes `ACT-SITE-04` as Regional Site and a
record's class has to be its site's class. Either way the answer is the same, and no definition had to be rewritten to
reach it.

### 3.3 What changed

Every live record whose `SITE TYPE` named a numbered regional site and called it a Primary Site was corrected. The
class word changed; the containment specialisation did not.

| Edition | Records with a `SITE TYPE` field | Corrected to `Regional Site` | Left alone |
|---|---|---|---|
| Anomaly Modern, Markdown | 36 | **29** | 7 |
| Anomaly Modern, plain text | 36 | **29** | 7 |
| Anomaly Legacy 01, Markdown | 24 | **10** | 14 |
| Anomaly Legacy 01, plain text | 24 | **10** | 14 |
| **Total** | **120** | **78** | **42** |

Every one of the 39 corrected records per edition names one of the five registered installations in its own
`CONTAINMENT SITE` field, and the distribution is the same in both editions of each shelf:

| Containment site | Modern, per edition | Legacy, per edition |
|---|---|---|
| `ACT-SITE-01-US-W` Redwood Veil Complex | 9 | 5 |
| `ACT-SITE-02-RU-N` White Grave Station | 3 | 1 |
| `ACT-SITE-03-JP-E` Kurokawa Archive Node | 9 | 4 |
| `ACT-SITE-04-BR-C` Verde Null Bio-Reserve | 6 | 0 |
| `ACT-SITE-05-ID-C` Nusantara Deep Relay | 2 | 0 |

The five records held at `ACT-SITE-05-ID-C` across the two shelves were isolated and checked one by one. The modern
shelf's two — Death Angler and Proto Thal — were stale and were corrected. The legacy shelf's three — Maid-Of-Gear,
The Forgotten Serpent and The Sixteenth-Second-Stone — already said `Regional Site` and were not touched. The log
dossiers filed under these records carry a `CONTAINMENT SITE` field and no `SITE TYPE` field, so there was nothing in
them to correct.

The 42 records left alone are the ones whose class was already right, and they are worth listing because they are the
evidence that the field is a single class with a wider vocabulary than the five registry classes. In the modern
edition: `Sub-Site` twice, `Relay Site` once, `Black Site` twice, `Primary Facility jurisdiction` once and
`In-Place Cosmic Containment` once. In the legacy edition: `Primary Facility` seven times, `Regional Site` three times
already correct, `Mobile manifestation` three times and `In-Place forest exclusion zone` once.

Nothing else in any of the 120 records changed. The containment designations, the box classes, the thresholds, the
discovery fields, the record prose and the plain-text twins' layout are exactly as they were. The Markdown and
plain-text editions of each shelf were checked against each other after the sweep and agree on every value.

## 4 — The prose that could mislead a later pass

The defect recurred because the documents that describe the site network used "primary SITE" for the parent
installation of the SITE series, and the class reference has a class called Primary Site. The prose was repaired so
the two cannot be confused again.

| File | Passage | Change |
|---|---|---|
| `ACT_Complete_Designation_and_Class_Reference.md` | III-1 designation anatomy | "(primary sites)" became "(parent sites)"; "the installation class (primary site vs sub-site)" became "(site vs sub-site)" |
| `ACT_Complete_Designation_and_Class_Reference.md` | III-4, Do not confuse with | Now states that an installation holds one Site Type, that the classes are exclusive, that a Regional Site is not a Primary Site, that "primary SITE" means a parent installation of the SITE series, and that the five numbered installations are parent SITES whose Site Type is Regional Site |
| `ACT_Complete_Designation_and_Class_Reference.md` | III-6 coverage rule | "all five primary SITES" became "all five numbered SITES" |
| `ACT_Global_Site_Registry.md` | Floor Dossier Reference | "the primary SITES and SUB-SITES" became "the numbered SITES and SUB-SITES"; "all five primary SITES" became "all five numbered SITES" |
| `ACT_Site_Doctrine_and_Installation_Structure.md` | Section 6 | Now states that an installation holds one class, that the classes are exclusive, and that the five numbered SITE installations are Regional Sites |
| `ACT_Site_Registry_File_Standard.md` | Section 4 | Now carries the same exclusivity statement before the five class definitions |
| `ACT_Anomaly_Generation_AI_Guide.md` | Section 10 | Now states that `SITE TYPE` holds a single registry class, that it is the class of the installation named in `CONTAINMENT SITE`, and that a numbered SITE is never a Primary Site, and it points at the controlling class reference and the registry |
| `ACT_Generation_Standard_2026_Update.md` | Section 4 | "Primary Site Network" became "Parent Site Network", with the note that each installation holds one exclusive registry class and that the five numbered installations are Regional Sites |
| `00_GOI_Record_Template.md` | Site Jurisdiction field | "[PRIMARY SITE, SUB-SITE, OR CENTRAL REVIEW]" became "[PARENT SITE, SUB-SITE, OR CENTRAL REVIEW]" |

Every one of these documents has a plain-text twin where the repository maintains one, and every twin was changed in
the same pass, in its own local style rather than by regeneration. The designation reference's plain-text edition is
hand-maintained and does not round-trip from its Markdown, so it was edited directly.

The History BOOK's class definition was not rewritten. It defines Primary Site as "a major central installation with
broad authority, heavy divisional presence, and long-term strategic significance", which is the same definition the
site doctrine carries, and the definition itself was not in dispute.

### 4.1 A second sweep, because the rule has to live where a record is written

The first sweep repaired the documents that *describe* the site network. A follow-up sweep checked the documents a
record is actually **written from**, and found five places where the rule was missing. Every one of them could still
produce the stale label, which is what the finding was about.

| File | Passage | What it says now |
|---|---|---|
| `ACT_Anomaly_Classification_Manual.md` | 3.2.4 Site Integration in Anomaly Files | The doctrine that governs anomaly site metadata now states that Site Type holds one value and the classes are exclusive, that the value is the class the registry assigns to the installation named in Containment Site, and that a Regional Site is never written as a Primary Site |
| `ACT_Anomaly_Standard_Format.md` | New SITE INTEGRATION NOTE section | The standard anomaly record template now carries the rule, in the same form the RCT template uses |
| `ACT_Anomaly_RCT_Format.md` | SITE INTEGRATION NOTE | The RCT anomaly record template's note now carries the rule |
| `ACT_Site_Doctrine_and_Installation_Structure.md` | Section 10, the Site Type field | The field specification now says one value, one class |
| `A History of Anomaly Containment Transformation BOOK.md` | Site Categories | Now says an installation holds one category and the categories are exclusive, that the registry records no Primary Site installation, and that "primary SITE" in older correspondence means a parent installation of the SITE series |

All five have a plain-text twin where the repository maintains one, and all five twins were changed in the same pass.

**The archived classification manual was not touched.** It is the archive copy of the live manual and it is evidence.
Its section on anomaly site metadata predates the rule and stays as it was filed, under policy 2.3, which treats
unplanned drift between an archive copy and its source as a maintenance issue for Central Archive to declare rather
than for a later pass to settle. The live edition is the source of record and now carries the rule.

**The guard is measured, not asserted.** `R6-02` reads all five documents and fails if any of them stops stating the
exclusivity, so the rule cannot quietly be dropped from the templates that generate the records.

### 4.2 A divergence that is recorded rather than resolved

The class definitions are not worded identically across the corpus, and this pass did not reconcile them because the
review did not put them in question:

- The designation reference has Primary Site as "a major high-authority installation of broad strategic importance (**the Central Facility itself**)",
  and it lists no Primary Facility as a separate class.
- The Site Doctrine and Installation Structure document and the History BOOK have Primary Site as "a major central
  installation with broad authority, heavy divisional presence, and long-term strategic significance".
- The anomaly-generation guide lists **Primary Facility** and **Primary Site** as two separate values, and has Primary
  Site as "a top-level full installation with major authority and strategic importance equal or near-equal to a
  central command body". The legacy shelf uses `Primary Facility` for the central body in seven records.

So the archive carries two names for the central body across different documents, and a class definition that reads as
a peer of the central command rather than the central command itself.
**The metadata fix does not depend on which reading is right** — the registry classes all five numbered installations
as Regional Site, and a record's class has to be its site's class either way. The divergence is recorded here for the
owner rather than closed, because closing it would change a class definition on the authority of a review that asked a
different question.

## 5 — The instruments

| Instrument | What it reads now |
|---|---|
| `measure_review_findings.py` | 73 findings measured: 51 fixed, 17 open, 2 partial, 2 false, 1 stale |
| `ci_check.py` | 49 defect keys checked, all read 0 |
| `gate_audit.py` | 50 gates tested, 50 fired, 0 blind |
| `validate_goi_register.py` | 30 register rows, 30 dossiers, 44 reserved numbers, 330 field comparisons, 0 problems |
| `validate_crosswalk_links.py` | 599 links checked, 0 unresolved |
| `normalize_list_markers.py --check` | 0 mixed blocks, 0 lines to fix |
| `restore_live_doctrines.py --check` | exits zero and writes nothing; all four restored live editions still equal `build_live` of their archived editions |
| `git diff --check` | clean |

**`R4-10` was changed, and it had to be.** That finding measured the root README's floor-canon sentence to decide
whether the ABYSS naming was reconciled. It asserted the old unqualified form, so leaving it alone would have made the
instrument report the corpus as it was before the repair, and a later pass would have read a fixed finding as still
open. It now asserts the scoped form: the README must carry the ABYSS route continuing past F-1 **and** name the main
Facility, and the other two terms are checked as before.

**`R6-01` and `R6-02` were added, and both were proved to fire.**

- `R6-01` reads the four live floor statements — the root README, the universe README, the continuity policy and the
  designation reference, each in both editions — and fails if any of them states the ABYSS rule without the main
  Facility named in the same sentence. It also fails if any floor dossier claims an ABYSS access route beneath its own
  installation.
- `R6-02` parses the Global Site Registry for the class of each numbered installation rather than trusting a
  remembered list, then checks every live `SITE TYPE` field against the class of the installation its own
  `CONTAINMENT SITE` names. It also fails if the doctrine, the anomaly classification manual, either anomaly record
  template, the site doctrine or the History BOOK stops stating the exclusivity, so the rule cannot be dropped from
  the documents a record is written from.

Each was proved by reintroducing the defect it catches: the root README's unqualified sentence was restored and the
Paper Flower record's class was put back, and the two findings went to `OPEN` with the exact sentence and the exact
record named. Both were then restored. The guard check was proved the same way, by taking the rule out of the RCT
template and watching `R6-02` name that document.

**One measurement detail is worth keeping.** The ABYSS scope is measured at sentence level, and the first version of
the measurement was at paragraph level. At paragraph level the defect passed, because the root README's Core Identity
bullet opens with the bold lead-in "**The ABYSS is below the main Facility's floor system.**" and the unqualified
sentence sat in the same paragraph. A paragraph that mentions the main Facility once is not a scoped statement. The
scope has to sit in the sentence that makes the claim.

## 6 — The matrix, extended

The five-review matrix in the Review 4 assessment became a six-review matrix here, and became a seven-review matrix
with the History BOOK layout pass. The instrument carries
**73 findings across seven reviews: 51 fixed, 17 open, 2 partial, 2 false, 1 stale**.

| Status | Reviews 1–3 | Review 4 | Fresh review | Site review | Book review | Total |
|---|---|---|---|---|---|---|
| Fixed | 31 | 11 | 5 | 2 | 2 | **51** |
| Open | 13 | 3 | 0 | 0 | 1 | **17** |
| Partial | 2 | 0 | 0 | 0 | 0 | **2** |
| False | 2 | 0 | 0 | 0 | 0 | **2** |
| Stale | 0 | 1 | 0 | 0 | 0 | **1** |
| **Total** | **48** | **15** | **5** | **2** | **3** | **73** |

The Review 4 assessment holds the extended matrix in place and carries this pass in its new section 5.6, so there is
one authoritative matrix and not two. The fresh-review assessment carries the extension note rather than a second
table.

Both new findings were closed in the pass that reported them, so nothing was added to the open list. The sixteen open
findings are the same sixteen as before and they are unchanged.

*Extended 2026-12-08.* The History BOOK layout pass adds a seventh review and three findings, two fixed and one open,
so the open list is now seventeen. The one it adds, `R7-03`, is measured rather than repaired: the same list-marker
loss this pass repaired in the book is in 573 list items across 55 other files, and each of those files has a
plain-text twin, so a repair there is a repair of two files and a re-read of both. The Review 4 assessment holds the
extended matrix in place and its section 5.7 carries the three findings. Its assessment is
`2026-12-08_History_Book_Layout_Assessment.md`.

## 7 — What this pass does not claim

It does not claim the review was wrong about the corpus. Both findings reproduce and both were real.

It does not claim the class definitions are reconciled. Section 4.1 records the divergence between the designation
reference, the site doctrine, the History BOOK and the anomaly-generation guide, and leaves it for the owner.

It does not claim the sixteen open findings are closed. They are the same sixteen, they are owner-gated, and none of
them was touched.

It does not claim the archive is consistent beyond what was measured. The review's floor-adjacency result was positive
and this pass did not redo it, and it bounds the adjacency labels only. The review's own fifth handoff step —
extending the logic review to site parent-dossier floor listings, site-to-anomaly manifests, access and containment
transfers, and the remaining records — is still open, and nothing here should be read as having done it.

It does not change canon beyond the two findings. No designation, no site, no date, no record state, no floor dossier,
no anomaly narrative, no containment profile and no box class was altered. The one live conflict in the archive,
`AFD-?.H-404`, is exactly where the doctrine left it.
