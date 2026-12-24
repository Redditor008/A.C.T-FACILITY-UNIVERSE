# A.C.T. — Site and floor continuity review

**For:** owner and future AI reviewer  
**Branch:** `arena/01a0ab57-a-c-t-facility-universe` — not `main`  
**Commit:** `1895c3beaa06def76d3c8e2f56072398b9254e26`  
**Mode:** report only. No universe files edited, committed or pushed.

## 00 — Baseline and scope

A fresh clone of the named branch was made before this pass. The tip is newer than the previous review's `42a8054`; the latest commit is “Give every list one marker, check the sweep against the history, and repair the false positives.” The repository contains `2026-12-06_Fresh_Review_42a8054_Assessment.md`, which records that the previous four findings were repaired. This review does not report those four as current issues.

The pass focuses on the five regional sites, four numbered sub-sites, the 46 Markdown floor dossiers, and selected anomaly-to-site connections. It compares floor registry-summary names and immediate above/below labels across all 46 floor dossiers, then reads selected primary doctrine, registry, site, floor, handbook and anomaly passages. It is not an end-to-end proofread of 46 dossiers, nor a full site/canon audit.

## 01 — Confirmed documentation conflict: universal F-1 rule versus regional site dossiers

**Priority:** medium/high, because the statement is in both a root orientation document and a core designation reference. **Status:** confirmed conflict in scope/wording; the intended canon needs interpretation or owner confirmation.

### Evidence

- Root `README.md:75-78,183-187` says that below `F-1` **only the ABYSS access route continues**. Its general floor-canon statement does not state a site-specific exception.
- `A.C.T Universe Document/A.C.T .md Document/ACT_Complete_Designation_and_Class_Reference.md:1761-1773` states that `F-1` is the deepest numbered floor **of an installation**, then says below `F-1` only the ABYSS access route continues. Its example explicitly names the regional site Redwood Veil, making a universal reading plausible.
- `A.C.T Universe Document/A.C.T .md Document/Site Dossier/Floor Dossier/ACT-SITE-02-RU-N-F-1-The-Long-Sleep.md:35-40,73-78` says that beneath White Grave's F-1 are permafrost and utility routing and that **there is no abyssal access beneath this site**.
- `.../ACT-SITE-03-JP-E-F-1-The-Unread-Archive.md:38-41,76-79` and `.../ACT-SITE-04-BR-C-F-1-The-Deep-Cultivation-Vault.md:37-40,71-74` likewise describe utility routing and no abyssal access beneath those sites. `.../ACT-SUB-01-US-W-F-1-Short-Term-Holding-Vault.md:38-40,73-77` describes only the relay's utility routing beneath its F-1.

The distinct claim that the **Primary Facility's ABYSS is a non-numbered stratum beneath its F-1** is not challenged by these examples. Nor is this a claim that F-1 is not the deepest numbered floor: the checked floor dossiers agree with that numbering. The problem is the generalized “only the ABYSS access route” wording versus specific installations that explicitly have other routes and no abyssal access. This is a different issue from the already-resolved historical/informal name “ABYSS Floor.”

### Suggested action

Find the governing floor doctrine and determine whether the ABYSS sentence is intended **only for the Primary Facility** or whether the regional dossiers must follow a different rule. Check both Markdown/TXT doctrine twins and the root README. If site-specific scope is intended, clarify it without inventing an ABYSS route under regional installations or erasing existing utility infrastructure. If exclusivity is intended to apply globally, seek owner direction before changing site geography. Treat this as an evidenced wording conflict, not permission to decide canon unilaterally.

## 02 — Open classification question: regional site versus primary site in anomaly metadata

**Priority:** medium. **Status:** repeated label mismatch; whether it is an actual canon error depends on whether “Primary Site” and “Regional Site” are exclusive site types or can be simultaneously applicable.

### Evidence

- `A.C.T Universe Document/A.C.T .md Document/ACT_Global_Site_Registry.md:71-80,84-90` labels Site-04 and Site-05 as **Regional Site**. The same registry labels Site-01 as Regional Site at lines 31-33.
- `A.C.T Universe Document/A.C.T .md Document/ACT_Site_Registry_File_Standard.md:123-145` gives separate definitions of Primary Site and Regional Site; `ACT_Site_Doctrine_and_Installation_Structure.md:156-162,249-250` also lists them separately. These definitions describe different attributes, but do not clearly say they are mutually exclusive.
- `A.C.T Universe Document/A.C.T Anomaly Document/Anomaly Modern md/Paper-Flower-AFD-NB-204.md:111-114,134-137` locates Paper Flower at Site-04 and sets `SITE TYPE: Primary Site / Biological and Flora-Fauna Enclosure`. `.../Proto-Thal-AFD-NB-125.md:111-114,137-140` similarly names Site-05 and `Primary Site / Maritime and Seismic Monitoring`.
- A text search of the top-level modern Markdown anomaly shelf found **29 records** whose SITE TYPE field begins `Primary Site`; an exploratory extraction associated those with the five registered regional sites. This is a sample of one shelf and one field pattern, not a count across the full corpus or its TXT twins.
- The global registry itself calls the five numbered sites “primary SITES” in its floor-dossier introduction (`ACT_Global_Site_Registry.md:182-195`), although their individual registry `Site Type` entries say Regional Site. This supports a possible interpretation that “primary SITE” means a major parent SITE while “Regional Site” is its specific type. It does not by itself prove how the `SITE TYPE` metadata should be populated.

### Suggested action

Check the site-type hierarchy and metadata creation history before changing the 29 records. If “primary” and “regional” are overlapping dimensions, document the distinction and allowable combined values; if `SITE TYPE` is a single exclusive registry class, align records with the governing authority after verifying their current site and checking corresponding TXT and log records. Do not automatically replace 29 labels on the basis of this report.

## 03 — Floor-adjacency check: positive result and limits

I extracted each floor dossier's `Floor Name`, `Floor(s) Above`, and `Floor(s) Below` from the registry summary, normalized Markdown bold and whitespace, and compared the adjacent floor number and name against the neighboring dossier within the same site. At this commit:

- **46 dossiers across 9 numbered installations** were checked. The four numbered sub-sites are SUB-01, SUB-02, SUB-03 and SUB-05; SUB-04 is the explicitly floorless enclosure, not an omitted dossier.
- All extracted immediate-neighbor numbers and names matched their adjacent dossiers. The topmost and deepest registry entries said “None numbered” in the expected direction. No adjacency mismatch was returned by this check.
- This does not establish that every narrative paragraph, parent-site dossier, map, operational route, access permission, or incident timeline agrees. The F-1 conflict above concerns **what may exist below the numbered stack**, not the adjacency labels.

## 04 — Sampled anomaly connections

- Junior handbook `ACT_Orientation_Handbook.md:300-305` places Vivienne Argent and Paper Flower at Site-04. The Site-04 dossier names Vivienne its signature resident (`ACT-SITE-04-BR-C-Verde-Null-Bio-Reserve.md:339-341`); Paper Flower's anomaly file names Site-04 (`Paper-Flower-AFD-NB-204.md:111-114,134`). These sampled placement claims are compatible; the site dossier says its full holdings are not enumerated, so not naming Paper Flower there is not an omission of proven importance.
- The handbook at lines 309-315 says Site-05 monitors Proto-Thal. `Proto-Thal-AFD-NB-125.md:111-114,137` assigns in-place containment to Site-05, compatible with monitoring by that site. This does not mean the anomaly is physically housed in the site building.
- The earlier NEMNOLIA/Site-04/1952 question remains as recorded in the Review 4 assessment. This pass did not establish that the 1952 bloom and the current North Wings bloom are the same plant.

## 05 — Handoff steps

1. Recheck the branch tip and reproduce the quoted lines before editing.
2. Resolve or explicitly narrow the scope of the F-1/ABYSS wording with the controlling doctrine and, if necessary, the owner. Preserve local F-1 utility routes unless the owner directs otherwise.
3. Establish whether Primary Site and Regional Site are mutually exclusive metadata values or overlapping categories before making a corpus-wide change. Quantify each affected edition and log separately.
4. If changes are authorized, synchronize applicable Markdown/TXT twins, review archive-copy rules, check rendered navigation, and run the current repository gates. This pass did not run or claim any gate result.
5. Extend the logic review to site parent-dossier floor listings, site-to-anomaly manifests, access and containment transfers, and remaining records. Do not infer global consistency from the positive adjacency check.
