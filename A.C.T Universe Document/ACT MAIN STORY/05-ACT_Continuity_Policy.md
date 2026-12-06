# A.C.T FACILITY UNIVERSE — CONTINUITY POLICY
## Canon, Story Layer, Archive Layer, and Non-Core Material

| FIELD | VALUE |
|---|---|
| ARCHIVE STATUS | Active |
| DISTRIBUTION | Internal / Repository Guidance |
| AUTHORITY | Central Archive Administration / Narrative Continuity Review |
| PURPOSE | Define how A.C.T. files should be read when doctrine, archive copies, anomaly records, story material,
research notes, and crossover material exist in the same repository. |

---

## 1. Purpose of This Policy

The A.C.T. Facility Universe is built as an archive. It contains official doctrine, anomaly records, site dossiers,
field logs, story manuscripts, in-universe history, planning research, wiki preparation notes, and crossover material.
Those materials do not all hold the same canon weight.

This policy exists so future readers and editors do not accidentally treat every file
as the same kind of truth.

A.C.T. canon is allowed to contain contradiction, redaction, memory damage, archive drift, and institutional
misdirection. That is part of the universe. However, there must still be a clear
rule for which files govern the
setting when a practical editing decision has to be made.

---

## 2. Continuity Classes

### 2.1 Core Doctrine Canon

Core Doctrine Canon is the highest practical authority for how A.C.T. works as an
institution.

This includes the main doctrine files under:

```text
A.C.T Universe Document/A.C.T .md Document/
A.C.T Universe Document/A.C.T .txt Document/
```

Core Doctrine Canon governs:

- designation systems;
- containment classes;
- anomaly field types;
- clearance levels;
- site and floor rules;
- GOI designation grammar;
- personnel hierarchy;
- log categories;
- standard/RCT file formats;
- Structural Reality doctrine;
- technology and institutional reference material.

When a future file needs a rule, class, designation, clearance structure,
or official A.C.T. term, Core Doctrine Canon is the first place to check.

### 2.2 Part Series Canon

The Part series is the organized teaching and compilation layer of the core universe.
It explains the universe in numbered doctrine form. It should stay aligned with the root doctrine files
and archive copies. If a Part file and a root doctrine file drift, the
drift should be reviewed rather than silently
ignored.

**The Part series was consolidated into the root doctrine files.** No `Part/` directory exists under either doctrine
shelf and no Part file exists on disk, but the material is not lost. Each Part file was folded into the root
doctrine file that carries its subject, and that file is where a reader now finds the material:

```text
A.C.T Universe Document/A.C.T .md Document/ACT_Facility_Archive_Overview.md
A.C.T Universe Document/A.C.T .md Document/ACT_Internal_Structure_and_Reality_Doctrine.md
A.C.T Universe Document/A.C.T .md Document/ACT_Anomaly_Classification_Manual.md
A.C.T Universe Document/A.C.T .md Document/ACT_GOI_Registry_and_External_Threat_Doctrine.md
A.C.T Universe Document/A.C.T .md Document/ACT_Historical_Origin_and_Abyss.md
A.C.T Universe Document/A.C.T .md Document/ACT_Divisions_Personnel_and_Operational_Life.md
```

The correspondence is one to one. Part 1, the facility overview, is now the Facility Archive Overview. Part 2, the
internal structure and reality doctrine, is now the Internal Structure and Reality Doctrine. Part 3, the anomaly
classification manual and file standard, is now the Anomaly Classification Manual. Part 4, the GOI registry, rival
powers, and external threat doctrine, is now the GOI Registry and External Threat Doctrine. Part 5, the history of
A.C.T, first deployment, and the ABYSS origin, is now the Historical Origin and Abyss. Part 6, the facility
divisions, personnel roles, and operational life, is now the Divisions, Personnel and Operational Life. The
plain-text shelf holds the same six files in its own editions.

Do not confuse this series with the numbered divisions inside the Complete Designation and Class Reference. That
reference carries `PART I` through `PART IV` — anomaly file designations and classes, the GOI designation and
classification stack, site, sub-site and floor designations, and supporting record and log categories. Those
divisions are sections of one file, not a series of files, and they are a different thing from the Part series this
section describes.

An earlier version of this policy named a `Part/` folder in each shelf. Those folders are gone; a pointer that
cannot be followed is worse than no pointer. A Part document written in future belongs in the root doctrine file
that carries its subject, not in a folder of its own.

### 2.3 Archive Copy Canon

Archive copies are in-universe institutional copies of doctrine. They are canon as archive artifacts and should
normally match the doctrine they mirror.

Archive copies may be useful for story tone because A.C.T. is a setting where
record-keeping itself matters. However,
unplanned drift between an archive copy and its source should be treated as a
maintenance issue unless Central Archive
explicitly declares the drift intentional.

### 2.4 Anomaly Record Canon

Anomaly Record Canon includes the actual anomaly files, log dossiers, ITHYOS records, legacy files, modern files, UFD
records, AFD records, ANM records, and related observation material.

Primary locations include:

```text
A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/
A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/
A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/
A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/
A.C.T Universe Document/A.C.T Anomaly Document/ITHYOS Document/
```

The modern tree is split by edition. `Anomaly Modern txt/` holds the plain-text editions and
`Anomaly Modern md/` holds the Markdown editions of the same records; a reader who wants the Markdown edition of a
modern anomaly looks in the `md/` shelf, and the two shelves are the same records in different editions rather than
two different canons. Pairing is not assumed to be complete. Every modern primary record has an edition in both
shelves, but the log dossiers are not guaranteed to, and a file found in only one shelf is an edition gap to be
reported rather than a difference in what the archive holds.

Anomaly records are canon to the file they describe, but they may contain limited
knowledge, old terminology,
provisional classifications, wrong assumptions, or pre-standard phrasing. A legacy anomaly file does not automatically
override later doctrine. A later doctrine file does not erase the historical value of
a legacy anomaly file.

Where an anomaly has multiple intake stages, such as UFD and AFD records, those
records should be treated as distinct
archive states unless canon says one supersedes the other.

### 2.5 Site and Floor Canon

Site and floor dossiers define the physical and administrative geography of A.C.T.

Primary locations:

```text
Site Dossier collection, Central Archive
Site Dossier collection, plain-text reading copies
Floor Dossier collection, Central Archive
Floor Dossier collection, plain-text reading copies
```

Site and floor canon governs local purpose, command role, containment profile, jurisdiction, and internal geography.
Floor designations run from F-1 upward to surface level. Below F-1 only the ABYSS
route continues at the main Facility; every other installation has its own local
sub-F-1 works, unless later doctrine explicitly says otherwise.

### 2.6 GOI Canon

GOI canon includes the official A.C.T. records for Groups of Interest.

Primary locations:

```text
Group of Interest Registry collection, Central Archive
Group of Interest Registry collection, plain-text reading copies
```

A GOI dossier is canon as A.C.T.'s institutional assessment of that group. It is
not necessarily the group's own
self-understanding. Future recovered documents written from a GOI voice should be clearly marked as recovered,
intercepted, translated, reconstructed, or otherwise separated from the A.C.T. assessment voice.

GOI expansion remains gated: one new original GOI per Central Archive registry order unless
Central Archive changes
that rule.

### 2.7 Main Story / Tale Layer

The Main Story and tale materials dramatize the A.C.T. universe. They are canon to
the narrative layer and may reveal
emotional, personal, or contradictory truths that doctrine files hide.

Primary location:

```text
A.C.T Universe Document/ACT MAIN STORY/
```

Story files may use scenes, dialogue, character perspective, uncertainty, and restricted knowledge. They should
respect core doctrine unless the story is deliberately showing that a record, person, or institution is wrong.

If a story chapter and its `.txt` twin drift, the drift should be fixed
unless an alternate-version rule is explicitly
declared.

### 2.8 Junior Handbook Layer

The Junior Handbook is an orientation layer for lower-clearance readers and in-universe junior personnel.

Primary location:

```text
A.C.T Universe Document/Junior Handbook/
```

The handbook is deliberately simplified. It should not be forced to include every mid-level, senior-level, or O5-level
doctrine detail. If the handbook omits something, that omission is not a contradiction by itself.

### 2.9 Book Layer

The in-universe history book is a readable synthesis, not the highest doctrine authority.

Primary file:

```text
Title Statement, Archive Record
```

The book may explain history in a more continuous voice than the archive does.
It should be treated as a major
interpretive source, but not as the first authority for file format, classification grammar, or operational doctrine.

### 2.10 Research / Planning Layer

Research files document planning, comparisons, maintenance
audits, provenance notes, and future development recommendations.

Primary location:

```text
_ARCHIVE-OPS/RESEARCH FOLDER/
```

Research files are not canon by default. They may recommend canon additions, document archive decisions, or preserve
research context. A recommendation in the research folder becomes active canon only when it is implemented into the
appropriate canon document or explicitly approved as binding guidance.

### 2.11 Wiki / Public Presentation Layer

The `docs/` folder is for future public-facing wiki/live-page work.

Primary location:

```text
docs/
```

A docs page should present or adapt canon; it should not silently rewrite source
canon. When in doubt, docs pages
should link back to the source files that govern them.

The current `docs/` scaffold may remain minimal until wiki implementation is authorized.

### 2.12 Crossover / Non-Core Material

Crossover material is not Core A.C.T. Canon unless Central Archive
explicitly declares a specific element to be imported into core continuity.

Known crossover/example locations — the anomaly shelves named in 2.4, where the non-core tales are filed at the top
level beside the records rather than in a folder of their own:

```text
A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/
A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern txt/
A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01.md/
A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Legacy 01 .txt/
```

The side tales carry their status in their own titles, as `The Long Commute to Nowhere` names itself a side tale and
`The Countess of Horn` presents itself as a secret chronicle. An earlier version of this policy named a `STORY/`
folder under the legacy shelf; no such folder exists, and the material it named is filed where the listings above
point.

Crossover stories may be preserved in the repository as creative work, experiments,
alternate material, or non-core tales. They must not be used as automatic evidence
for core A.C.T. doctrine, technology, organizations, cosmology, or visual identity.

This rule especially protects the independent A.C.T. core from accidental dependence on external properties.

---

## 3. Authority Order for Editing

When editing or adding files, use this practical authority order:

1. Current archive directive.
2. Root What the A.C.T. Universe Is, Archive Record repository rules and current branch/session
 requirements.
3. Core Doctrine Canon.
4. Complete Designation and Class Reference.
5. Part series and archive copies.
6. Site/floor dossiers for location-specific truth.
7. Anomaly records for anomaly-specific truth.
8. GOI dossiers for group-specific truth.
9. Main Story for narrative truth and character continuity.
10. Junior Handbook for simplified low-clearance teaching language.
11. Book Layer for readable historical synthesis.
12. Research Folder for recommendations and provenance.
13. Docs layer for public presentation.
14. Crossover/non-core material only when explicitly working in that layer.

If two canon files disagree, do not silently flatten the contradiction. Determine whether the disagreement is:

- intentional archive drift;
- old terminology preserved in a legacy file;
- a plain maintenance error;
- an unapproved draft change;
- a story-layer perspective limitation;
- or a true continuity conflict requiring Central Archive decision.

---

## 4. Markdown / Text Twin Rule

Where the repository convention requires twins, edits must be mirrored.

Twin families include, but are not limited to:

```text
A.C.T .md Document/ ↔ A.C.T .txt Document/
Group of Interest Registry collection, Central Archive ↔ Group of Interest Registry collection, plain-text
reading
copies
ITHYOS .md/ ↔ ITHYOS .txt/
Site Dossier Markdown ↔ Site Dossier text
Floor Dossier Markdown ↔ Floor Dossier text
ACT MAIN STORY .md ↔ .txt pairs
Junior Handbook .md ↔ .txt pair
```

A `.txt` twin should normally be a plain-text reading copy of the Markdown source,
not a shorter edition, unless the
file explicitly states that it is an alternate version.

Known exceptions remain:

- the BOOK is Markdown-only;
- research reports are Markdown-only unless the Central Archive requests otherwise;
- some legacy records are intentionally text-only;
 public `docs/` pages do not automatically require text twins unless a docs policy
 later
 establishes that rule.

---

## 5. Crossover Protection Rule

A.C.T. may contain crossover stories, research references, and comparison notes. Those materials are useful, but they
must stay visibly separated from the independent core.

Do not copy external-property terminology, organizations, visual symbols, mechanics, cosmology, or named systems into
core A.C.T. files unless Central Archive explicitly authorizes a crossover or non-core document.

When writing core A.C.T. material, use A.C.T.'s own vocabulary:

- A.C.T. containment classes;
- A.C.T. field type codes;
- A.C.T. GOI grammar;
- A.C.T. site/floor grammar;
- Structural Reality doctrine;
- Transformation Viability;
- Fracture Index;
- Log Category taxonomy;
- A.C.T. archive voice.

---

## 6. Drift and Contradiction Handling

A.C.T. is allowed to have archive damage as fiction. The repository is not allowed
to have accidental drift as
maintenance.

Before treating a mismatch as lore, check:

1. Does the file say the mismatch is intentional?
2. Is one file a legacy record preserving old language?
3. Is one file a simplified junior/handbook version?
4. Is one file a story perspective rather than doctrine?
5. Is one file a crossover/non-core piece?
6. Is one file a research recommendation not yet implemented?
7. Is the `.txt` twin simply outdated?

Only after those checks should a contradiction be preserved as intentional canon.

---

## 7. Active Continuity Notes

 `SP` is a valid field type code for Space anomalies and should be
 included
 where field type lists are maintained.
— `[ BLANK ]` with spaces is a redaction marker.
— `[BLANK]` without spaces is a containment class.
— Floor designations run from F-1 upward to surface level.
— The ABYSS is not just another numbered floor.
— GOI expansion remains gated by Central Archive registry order.
— Crossover stories are preserved but not default core canon.
 Research files can recommend future doctrine, but canon changes must be implemented in
 canon
 files.

---

## 8. Closing Rule

When uncertain, preserve A.C.T.'s independent core first.

The archive may be wounded, contradictory, redacted, or afraid of itself. The repository should still make clear which
wound is story and which wound is maintenance.
