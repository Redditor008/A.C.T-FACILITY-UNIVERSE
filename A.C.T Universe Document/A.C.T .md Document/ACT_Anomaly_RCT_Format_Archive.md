# A.C.T FACILITY ARCHIVE FILE — RCT Anomaly File Format Reference

## Contents

- [Research / Containment / Transformation Focus](#research-containment-transformation-focus)
- [FILE SAVING CONVENTION](#file-saving-convention)
- [SITE INTEGRATION NOTE](#site-integration-note)
- [BLOCK REFERENCE](#block-reference)
- [DESIGNATION FORMAT](#designation-format)
- [TYPE CODES](#type-codes)
- [EXAMPLE TEST ANOMALY](#example-test-anomaly)

## RCT Anomaly File Format Reference

| FIELD | VALUE |
|---|---|
| ARCHIVE STATUS | Active |
| DISTRIBUTION | Internal / Operational Use |
| AUTHORITY | Classification Administration and Research Command |

### Archive Note

### Sync Declaration

The archive edition on this page is the mirror of the live doctrine above. Under continuity policy 2.3 the
archive must match the doctrine it mirrors, and any drift between them is a maintenance error that Central
Archive repairs by re-syncing the archive to the live text. This declaration is the standing instruction to keep
the two editions aligned.

This file is the complete internal archive version of the official RCT Anomaly File
Format, preserving the
Containment, Research, and Transformation block structure in full.

## Research / Containment / Transformation Focus

---

```
-----------------------------------------------------------------------
              A.C.T FACILITY — ANOMALY FILE [RCT FOCUS]
           Anomaly Containment Transformation
-----------------------------------------------------------------------

DESIGNATION:         [UFD-XX-### / AFD-XX-###]
REGISTRY BAND:       [LEGACY ACCEPTED 001-120 / Modern Registry 121-999 /
                      000 Foundational Reserve / Reserved / Obscured]
TITLE I:             [Primary Title / N/A]
TITLE II:            [Secondary Title / Alternate Title / N/A]
FIELD TYPE: [OB / SU / PL / TI / SP / ME /
IH / CH / NB / ?.H]
HAZARD TAGS:         [PHYS-____ / BIO-____ / COG-____ / MEM-____ /
                      INFO-____ / TEMP-____ / SPAT-____ / STR-____ /
                      COS-____ / SOC-____ / OPR-____ / N/A]
CLEARANCE REQUIRED:  [Level 0–5 / O5 Access]

CONTAINMENT CLASS:   [INERT → [BLANK]]
BOX CLASS:           [Small Box / Medium Box / Large Box / Massive Box /
                      Enclosure Box / Box-cass / Monitoring Field /
                      Blind Box / Eye Box / Non-Box / Unclose]
THREAT LEVEL:        [0 → 10]
TRANSFORMATION
VIABILITY:           [INVIOLABLE → INTEGRATED]
LIFECYCLE STATE:     [PROVISIONAL / ACTIVE-CONTAINED /
                      ACTIVE-UNCONTAINED / UNDER REVIEW /
                      TRANSFORMATION-CANDIDATE / INTEGRATED /
                      RETIRED / ARCHIVED / NEUTRALIZED / EXPLAINED /
                      LOST / MEMORIALIZED /
                      PROHIBITED-FROM-TRANSFORMATION]

-----------------------------------------------------------------------
                         +-------+
                         |  C O  |
                         +-------+
                    CONTAINMENT BLOCK
-----------------------------------------------------------------------

CONTAINMENT SUMMARY:
[One paragraph. What does it take to keep this anomaly inside?
No justification. No background. Just the operational reality.]

───────────────────────────────────────────────────────────────────────
 CONTAINMENT SPECIFICATIONS
───────────────────────────────────────────────────────────────────────

CONTAINMENT SITE:          [Site Designation / Surface Anomaly
                             Containment / Mobile / N/A]
SITE TYPE:                 [Primary Facility / Primary Site / Regional Site /
                             Sub-Site / Relay Site / Black Site / Mobile / In-Place]
JURISDICTIONAL
AUTHORITY:                 [Parent Site / Regional Command / Facility Administrator /
                             Site Director / O5-Sealed / N/A]
CONTAINING DIVISION:       [Containment Division / Security Division /
                             Military Division / Other]

CHAMBER TYPE:              [Standard / Reinforced / Vacuum-Sealed /
                             Cryogenic / Memetic-Shielded / Temporal-
                             Locked / Ritual-Bound / Custom: _______]

ENVIRONMENTAL
REQUIREMENTS:              [Temperature / Humidity / Pressure /
                             Light Conditions / Sound Isolation /
                             Electromagnetic Shielding / Other]

───────────────────────────────────────────────────────────────────────
 MONITORING & MAINTENANCE
───────────────────────────────────────────────────────────────────────

MONITORING FREQUENCY:      [Continuous / Hourly / Daily / Weekly /
                             Monthly / As Needed]
MONITORING METHOD:         [Direct Observation / Remote Camera /
                             Sensor Array / Memetic Probe /
                             Temporal Scan / Automated System /
                             Other: _______]
REQUIRED PERSONNEL:        [Number and qualification on shift]
MAINTENANCE CYCLE:         [Continuous / Daily / Weekly / Monthly /
                             Quarterly / Annual / N/A]
MAINTENANCE PROCEDURE:     [Brief description of what degrades,
                             how fast, and what must be replaced
                             or repaired. N/A if INERT or RESIDUAL]

───────────────────────────────────────────────────────────────────────
 BREACH PROTOCOL
───────────────────────────────────────────────────────────────────────

BREACH RISK ASSESSMENT:    [Low / Moderate / High / Extreme /
                             Inapplicable]

BREACH TRIGGERS:           [List known or suspected conditions
                             that may cause containment failure.
                             Write UNKNOWN if triggers are not
                             identified]

BREACH RESPONSE:           [Immediate action protocol when breach
                             is detected. Include re-containment
                             procedure, evacuation triggers, and
                             authorization level required for
                             override]

BREACH CONDITIONS MET:
   [ ] Breaks formal containment
   [ ] Endangers public normalcy
   [ ] Distorts reality, Earth, time, or cosmic law
   [ ] Spreads memetic, informational, or biological contamination
   [ ] Escalates beyond predicted behavior
   [ ] Transforms environment into anomalous zone
   [ ] Other: _______

CONTAINMENT HISTORY:
[Log of all containment modifications, upgrades, downgrades, and
failures. Include date, reason, and authorizing personnel.
Format: DD/MM/YYYY — [Change] — [Authorized by]]

-----------------------------------------------------------------------
                         +-------+
                         |  R E  |
                         +-------+
                      RESEARCH BLOCK
-----------------------------------------------------------------------

RESEARCH SUMMARY:
[One paragraph. What do we know? What are we trying to find out?
What is the single most important question this anomaly raises?]

───────────────────────────────────────────────────────────────────────
 RESEARCH OVERVIEW
───────────────────────────────────────────────────────────────────────

LEAD RESEARCHER:           [Name, Rank]
ASSIGNED RESEARCH TEAM:    [Names and ranks, or team designation]
CURRENT RESEARCH PHASE:    [Observation / Experimentation / Analysis /
                             Theoretical Modeling / Transformation
                             Trial / Suspended / N/A]
WING ASSIGNMENT:           [North Wings — Researcher Division /
                             Transformation Division /
                             Anomaly Lab Quarter /
                             Central — Anomaly Document Research]

───────────────────────────────────────────────────────────────────────
 ANOMALOUS PROPERTIES — RESEARCH PROFILE
───────────────────────────────────────────────────────────────────────

PRIMARY EFFECT:            [Core anomalous function. What does it do
                             to reality, matter, time, mind, biology,
                             or structural law?]

SECONDARY EFFECT:          [Peripheral or conditional behaviors.
                             N/A if none observed]

TRIGGER CONDITION:         [SPONTANEOUS / Event-Triggered /
                             Cyclic / Minor Pause-Synced / Unknown]

RANGE:                     [Meters / Kilometers / Variable /
                             Unlimited / Non-Spatial / Unknown]

TEMPORAL BEHAVIOR:         [Constant / Intermittent / Cyclic /
                             Event-Triggered / Minor Pause-Synced /
                             Unknown]

───────────────────────────────────────────────────────────────────────
 REALITY THEORY DATA
───────────────────────────────────────────────────────────────────────

STRUCTURAL REALITY IMPACT: [None / Minor Stress / Moderate Weakening /
                             Severe Destabilization / Void Collapse
                             Trajectory / Reality Reset Trajectory]

MINOR PAUSE CORRELATION:   [None / Suspected / Confirmed / Unknown]

COSMIC TIMER LINK:         [Iteration number or N/A]

REALITY BENDING OBSERVED:  [Yes / No — If yes, describe what law
                             shifted, what pressure caused it, and
                             whether the effect is ongoing, cyclic,
                             or resolved]

───────────────────────────────────────────────────────────────────────
 RESEARCH LOG — KEY ENTRIES
───────────────────────────────────────────────────────────────────────

ENTRY #   DATE        PHASE              SUMMARY
───────   ─────────   ──────────────     ────────────────────────────
[###]     [DD/MM/YY]  [Phase]            [One-line summary]
[###]     [DD/MM/YY]  [Phase]            [One-line summary]
[###]     [DD/MM/YY]  [Phase]            [One-line summary]

[Full research logs maintained separately. Reference by entry number.]

───────────────────────────────────────────────────────────────────────
 UNRESOLVED QUESTIONS
───────────────────────────────────────────────────────────────────────

1. [Primary unknown. What is the most critical gap in understanding?]
2. [Secondary unknown.]
3. [Tertiary unknown.]
4. [Additional as needed.]

───────────────────────────────────────────────────────────────────────
 RESEARCH RESTRICTIONS
───────────────────────────────────────────────────────────────────────

[Any limitations on what may be tested, how, or by whom. Include
ethical constraints, O5 directives, containment-driven limitations,
info hazard precautions, or transformation viability boundaries that
restrict research methodology. Write STANDARD PROTOCOL if no
special restrictions apply.]

-----------------------------------------------------------------------
                         +-------+
                         |  T R  |
                         +-------+
                   TRANSFORMATION BLOCK
-----------------------------------------------------------------------

TRANSFORMATION SUMMARY:
[One paragraph. Can this anomaly be changed from a threat into
an asset? Where does it stand on the transformation pipeline?
If INVIOLABLE, state why. If INTEGRATED, describe what it has
become. Everything else falls between.]

───────────────────────────────────────────────────────────────────────
 TRANSFORMATION STATUS
───────────────────────────────────────────────────────────────────────

CURRENT VIABILITY:         [INVIOLABLE / NEUTRAL / CONTAINED-STUDY /
                             STABILIZED / NEUTRALIZED / REPURPOSED /
                             INTEGRATED]

VIABILITY JUSTIFICATION:   [Why this classification? What evidence
                             or analysis supports the current
                             transformation status?]

TRANSFORMATION TARGET:     [What is the desired end state?
                             Stabilization / Neutralization /
                             Repurposing / Integration / N/A
                             (INVIOLABLE or NEUTRAL)]

INTENDED FACILITY ROLE:    [If repurposing or integration is the
                             target, what role would this anomaly
                             serve? Defense / Surveillance /
                             Logistics / Medical / Energy /
                             Containment Aid / Research Tool /
                             Other: _______ / N/A]

───────────────────────────────────────────────────────────────────────
 TRANSFORMATION ATTEMPT LOG
───────────────────────────────────────────────────────────────────────

ATTEMPT   DATE        OBJECTIVE          RESULT
───────   ─────────   ──────────────     ────────────────────────────
[#]       [DD/MM/YY]  [What was tried]   [Outcome — Success / Partial
                                         / Failure / Catastrophic /
                                         Suspended]

[Full transformation trial logs maintained separately. Reference by
attempt number.]

───────────────────────────────────────────────────────────────────────
 TRANSFORMATION RISK ASSESSMENT
───────────────────────────────────────────────────────────────────────

RISK LEVEL:                [None / Low / Moderate / High / Extreme /
                             Catastrophic]

PRIMARY RISK:              [What is the most dangerous thing that
                             could go wrong during transformation?]

SECONDARY RISK:            [What else?]

RISK MITIGATION:           [What safeguards are in place to prevent
                             or contain transformation failure?]

ESCALATION PROTOCOL:       [If a transformation attempt causes an
                             escalation, what is the immediate
                             response? Who authorizes termination
                             of the attempt?]

───────────────────────────────────────────────────────────────────────
 TRANSFORMATION NOTES
───────────────────────────────────────────────────────────────────────

[Additional observations, hypotheses, and trajectory analysis.
What would it take to move this anomaly one step further on the
viability scale? What is blocking it? What is the estimated
timeline? Who is pushing for it? Who is against it?

This is where the argument for or against transformation lives.
Document competing interpretations, ethical concerns, and
institutional pressure with equal weight.]

-----------------------------------------------------------------------
                      FILE METADATA
-----------------------------------------------------------------------

FILE CREATED:            [DD/MM/YYYY]
FILE LAST UPDATED:       [DD/MM/YYYY]
FILE AUTHOR:             [Name, Rank]
REVIEWED BY:             [Name, Rank or N/A]
FILE STATUS:             [Active / Archived / Sealed / O5-Restricted /
                          Destroyed]
DESIGNATION HISTORY:     [UFD-XX-### → AFD-XX-### — DD/MM/YYYY]

-----------------------------------------------------------------------
      UNAUTHORIZED ACCESS WILL BE MET WITH IMMEDIATE AMNESTIC
                          ADMINISTRATION
-----------------------------------------------------------------------
```

---

## FILE SAVING CONVENTION

When an anomaly file is saved for distribution, archive transfer, or direct download, the file name should place the
anomaly title first, followed by the designation.

Approved structure:

- `Title-UFD-XX-###.txt`
- `Title-UFD-XX-###.md`
- `Title-AFD-XX-###.txt`
- `Title-AFD-XX-###.md`
- `Title-ANM-XX-XX-####.txt`
- `Title-ANM-XX-XX-####.md`

Recommended title formatting:
- replace spaces with hyphens
- preserve readable title order
- keep the designation exact

Example:
- I-AM-A-Test-AFD-OB-001, Archive Record
- I AM A Test AFD OB 001, Archive Record

---

## SITE INTEGRATION NOTE

RCT-format anomaly records should include the installation body responsible for the anomaly. Where applicable, list
the exact site designation, the site type, and the jurisdictional authority overseeing containment. This keeps live
Containment / Research / Transformation review aligned with wider A.C.T site doctrine.

**One value, one class.** `SITE TYPE` holds a single registry class, and the classes are exclusive. The value is the
class the Global Site Registry assigns to the installation named in `CONTAINMENT SITE`: an anomaly held at
`ACT-SITE-01` through `ACT-SITE-05` is **Regional Site**, and an anomaly held at a sub-site is **Sub-Site**. Never
write "Primary Site" for a numbered SITE. The controlling definitions are in
`ACT_Complete_Designation_and_Class_Reference.md` and the Global Site Registry.

---

## BLOCK REFERENCE

| Block | Focus | Core Question |
|:---:|---|---|
| **CO** — Containment | How do we keep it in? | *What does it take to hold this anomaly, and what happens when we fail?* |
| **RE** — Research | What is it? What does it mean? | structure beneath?* |
| **TR** — Transformation | Can we make it useful? | *Can this threat become an asset — and is the attempt worth the risk?* |

## DESIGNATION FORMAT

| Prefix | Status | Meaning |
|:---:|---|---|
| **UFD** | Provisional | Unknown Field Designation — assigned during DETECT/VERIFY |
| **AFD** | Verified | Anomaly Field Designation — assigned after confirmation |

Format: `[UFD/AFD]-[TYPE]-[###]`

## TYPE CODES

`OB` Object · `SU` Subject · `PL` Place · `TI` Time · `SP` Space
· `ME` Memetic · `IH` Info Hazard · `CH` Cosmic
Hazard · `NB` Non-Natural Bio Hazard · `?.H` Shifting Hazard

---

## EXAMPLE TEST ANOMALY

Reference example anomaly created for format testing:
- I-AM-A-Test-AFD-OB-001, Archive Record
- I AM A Test AFD OB 001, Archive Record
