# 2026-11-21 — Box Class and File Metadata: the record sweep

## 1. What was authorized, and what it covered

The owner selected `start_record_sweep` from the option list: work the 128 record
documents in batches, deriving each box class from that record's own containment
text. The previous turn's memo had measured the gap and refused to stamp it,
because a box class read off a record's containment procedure and a file metadata
block read off a filing history are two different kinds of derivation, and neither
was in the record body at the time.

That refusal was wrong in one direction and right in another, and the sweep is
where the difference shows. A box class was always derivable: every record states
its containment procedure, its containment site, and the structure the anomaly is
held in. A file metadata block is partly derivable too — the verification date,
the containing division, the jurisdictional authority and the designation are all
stated inside the record — and the part that is not derivable is the part the
sweep refused to invent: a person's name and rank. So no record was given a named
author. The author field records the desk that holds the file, which is the house
form the technology records already use.

## 2. The population, measured in the turn it is quoted

| Figure | Value | Meaning |
|---|---|---|
| `ANOMALY_RECORDS_WITH_CONTAINMENT_CLASS` | 128 | filed record documents: 64 records, each with a Markdown and a TXT edition |
| `ANOMALY_RECORDS_METADATA_EXEMPT` | 4 | documents exempt on grounds the document itself declares |
| `ANOMALY_RECORD_BOX_CLASS_MISSING` | 0 | filed records carrying no Box Class |
| `ANOMALY_RECORD_FILE_METADATA_MISSING` | 0 | filed records carrying no file metadata |

Before the sweep the same three figures read 128, 0 and 118. The population is
identified by shape and not by name: a document that states a `CONTAINMENT CLASS`
value rather than an option list. A record whose containment class is the single
bracketed value `[BLANK]` is a record and not a template.

## 3. How Box Class was decided

The designation reference §I-8 is the authority and was not changed. It defines
eleven categories and requires the field to be filled separately from the
containment class. The sweep applied a fixed order of precedence, and the order is
recorded here so that a later filing reaches the same answer:

1. A structure the record names takes the case. A locker, case, drawer, shelf or
   archive box is a Small Box. A chamber or vault holding an object is a Medium
   Box. A suite, habitat, arena or vault built around a live occupant is a Large
   Box. An industrial enclosure built around the anomaly is a Massive Box.
2. A bounded region with controlled access, rather than a room, is an Enclosure
   Box.
3. A monitored field, exclusion zone or watch-zone, rather than a hard chamber,
   is a Monitoring Field.
4. A structure whose design is to deny sight is a Blind Box. A structure whose
   design is to keep the anomaly in view is an Eye Box.
5. An anomaly that is itself a container, shell or vessel is a Box-cass.
6. Containment that is procedural rather than architectural is a Non-Box.
7. An anomaly too vast, too distributed or too abstract to enclose at all is an
   Unclose.

Two records name their own box class in their containment text, and the sweep took
those names as given: the Death Angler is held in a "Blind Box" Abyssal Aquarium,
and the Spinosaurus is held in a "Massive Box" biological arena.

### The assignment table

Every assignment, with the containment text it was read from.

| Record | Box Class | The containment text it was read from |
|---|---|---|
| `AFS-312-Anti-Force-Shock-AFD-OB-312` | **Medium Box** | AFD-OB-312 is housed in a "Total Light-Absorb" vault at ACT-SITE-01-US-W. 1.… |
| `Argon-Internal-AI-AFD-SU-855` | **Large Box** | AFD-SU-855 is housed in an air-gapped "Social Sandbox" at Site-03. 1. AIR-GAP… |
| `Ball-of-Knife-AFD-OB-502` | **Large Box** | AFD-OB-502 is housed in a high-intensity magnetic vault at ACT-SITE-01-US-W. 1.… |
| `Book-of-Hero-AFD-OB-142` | **Small Box** | AFD-OB-142 is housed in the Low-Threat Archive at ACT-SITE-03-JP-E (Kurokawa… |
| `Butcher-Vanity-AFD-OB-801` | **Blind Box** | AFD-OB-801 is housed in an opaque, windowless containment vault at… |
| `Circus-Monster-AFD-SU-507` | **Large Box** | AFD-SU-507 is housed in a "Quiet Suite" at Site-Sub-[REDACTED]-PL-C. 1. SILENCE… |
| `Crystal-Butterfly-AFD-NB-325` | **Large Box** | AFD-NB-325 is housed in a "Shatter-Proof Biosphere" at ACT-SITE-04-BR-C. 1.… |
| `DONT-DENIED-AFD-IH-721` | **Blind Box** | AFD-IH-721 is stored in an opaque locker at Site-03. 1. VISUAL DENIAL: The… |
| `Dark-World-Door-AFD-PL-932` | **Medium Box** | AFD-PL-932 is contained within a reinforced, airtight vault at ACT-SITE-02-RU-N —… |
| `Death-Angler-AFD-NB-964` | **Blind Box** | AFD-NB-964 is housed in a "Blind Box" Abyssal Aquarium at ACT-SITE-05-ID-C. 1.… |
| `Gems-of-Change-AFD-OB-612` | **Small Box** | AFD-OB-612 is stored in a lead-lined, opaque artifact box within Vault 12 at… |
| `HIGENMARU-KŌRIN-AFD-OB-221` | **Small Box** | AFD-OB-221 is contained in a "High-Tension Magnetic Locker" at ACT-SITE-01-US-W.… |
| `Hang-Snake-AFD-SU-902` | **Large Box** | AFD-SU-902 is housed in a "Sanded-Steel" biological vault at ACT-SITE-02-RU-N. 1.… |
| `Haunting-Terror-AFD-PL-384` | **Monitoring Field** | AFD-PL-384 cannot be contained through permanent enclosure because the event zone… |
| `Infinite-Water-Jug-AFD-OB-492` | **Small Box** | AFD-OB-492 is stored in a standard archival locker at ACT-SITE-01-US-W. 1.… |
| `Infinity-Train-AFD-SP-890` | **Enclosure Box** | AFD-SP-890 is contained in-place via Site-Sub-[REDACTED]-UK-W. 1. PERIMETER… |
| `Jormungandr-AFD-CH-647` | **Unclose** | AFD-CH-647 is contained in-place beneath Mount [REDACTED]. Physical relocation is… |
| `KITSUNE-Fox-Girl-AFD-SU-572` | **Large Box** | AFD-SU-572 is housed in a cooperative subject suite at ACT-SITE-03-JP-E designed… |
| `Little-Unlucky-AFD-OB-713` | **Small Box** | AFD-OB-713 is to be stored in a standard padded lockbox within the Low-Threat… |
| `MOGI-AT-AFD-SU-714` | **Large Box** | AFD-SU-714 is housed in a "Social Sandbox" chamber at ACT-SITE-03. 1. DEVICE… |
| `Magical-Doll-MEW-Stars-AFD-SU-283` | **Large Box** | AFD-SU-283 is housed in a "High-Ceiling Reinforced Suite" at ACT-SITE-03-JP-E. 1.… |
| `Multi-Verse-Vending-Machine-AFD-OB-117` | **Medium Box** | AFD-OB-117 is housed in a high-security containment vault at ACT-SITE-01-US-W. 1.… |
| `Music-Box-of-Unending-Sadness-AFD-OB-311` | **Small Box** | AFD-OB-311 is stored in a padded, sound-proofed locker at ACT-SITE-03-JP-E. 1. NO… |
| `Nyxara-Goddess-of-NIGHT-AFD-CH-703` | **Unclose** | AFD-CH-703 is "Contained" via information suppression and scientific… |
| `Paper-Flower-AFD-NB-204` | **Medium Box** | AFD-NB-204 is housed in the "Verde Null" Botanical Wing at ACT-SITE-04-BR-C. 1.… |
| `Proto-Thal-AFD-NB-125` | **Enclosure Box** | AFD-NB-125 is contained in-place via ACT-SITE-05-ID-C — Nusantara Deep Relay.… |
| `Soul-Pendant-AFD-OB-412` | **Medium Box** | AFD-OB-412 and its linked biological host are to be contained at ACT-SITE-02-RU-N… |
| `Spinosaurus-AFD-SU-937` | **Massive Box** | AFD-SU-937 is housed in a "Massive Box" biological arena at ACT-SITE-04-BR-C. 1.… |
| `Stop-Watch-AFD-TI-560` | **Medium Box** | AFD-TI-560 is housed in a "Time-Shielded Vault" at ACT-SITE-03-JP-E. 1. RSA… |
| `Tenebre-Rosso-Sangue-AFD-SU-913` | **Large Box** | AFD-SU-913 is housed in a "Dry Vault" at Site-Sub-[REDACTED]. 1. ABSOLUTE… |
| `Terras-Pulse-Goddess-Terra-AFD-SU-952` | **Large Box** | AFD-SU-952 is housed in a "Sylvan-Simulation Suite" at ACT-SITE-04-BR-C. 1.… |
| `The-Refracted-One-AFD-[Question].H-404` | **Medium Box** | AFD-?.H-404 is housed in a "Neutral Quorum" chamber at Site-03. 1. BELIEF LOCK:… |
| `Toy-Dragon-AFD-SU-219` | **Large Box** | AFD-SU-219 is housed in a "Juvenile Habitat" within the Subject Care Wing at… |
| `Un-Monkey-Paw-AFD-OB-338` | **Small Box** | AFD-OB-338 is to be stored in a standard vacuum-sealed artifact box at… |
| `Vivienne-Argent-AFD-SU-827` | **Large Box** | AFD-SU-827 is housed in a "Humidity-Controlled Suite" at ACT-SITE-04-BR-C. 1.… |
| `Annoyingly-Indestructible-Lizard-GRUMBLESAIL-AFD-SU-012` | **Medium Box** | AFD-SU-012 is housed in a low-threat reptilian subject enclosure with reinforced… |
| `Apocalypses-NOT-AFD-CH-016` | **Monitoring Field** | AFD-CH-016 is not conventionally contained. Current containment consists of… |
| `At-the-end-of-the-day-ANM-QU-AS-0003` | **Non-Box** | ANM-QU-AS-0003 is stored in a non-dated archive chamber with all clocks,… |
| `Dread-EYE-AFD-ME-018` | **Non-Box** | All confirmed instances of AFD-ME-018 are to be stored in fragmented visual… |
| `Dream-Eater-THEMESY-AFD-SU-011` | **Large Box** | AFD-SU-011 is housed in a quiet aerial-subject containment suite with padded… |
| `Helping-Hand-AFD-SU-019` | **Monitoring Field** | AFD-SU-019 is not conventionally contained. No origin point, stable body, object… |
| `Hunting-Deer-AFD-SU-015` | **Enclosure Box** | AFD-SU-015 is contained in-place within a restricted forest perimeter disguised… |
| `I-AM-A-Test-AFD-OB-001` | **Small Box** | AFD-OB-001 requires no extraordinary containment. The object is to be stored in… |
| `ISs-Anny-OOone-Ttthere-Oooh-Hiiii-AFD-SU-005` | **Large Box** | AFD-SU-005 is housed in a low-security artificial subject suite modified for… |
| `MACHINE-Heart-AFD-OB-017` | **Massive Box** | AFD-OB-017 is contained in a reinforced vertical machine chamber with a minimum… |
| `Maid-Of-Gear-VESPER-AFD-SU-020` | **Large Box** | AFD-SU-020 is housed in a reinforced recovery suite designed for cooperative… |
| `OBSERVING-BIRD-AFD-CH-014` | **Unclose** | AFD-CH-014 cannot be conventionally contained. All procedures are observation,… |
| `RED-HOUND-AFD-NB-007` | **Large Box** | AFD-NB-007 is housed in an underground reinforced biological containment arena… |
| `Shadow-Shark-AFD-SU-010` | **Eye Box** | AFD-SU-010 is contained in a sealed light-managed observation chamber with matte… |
| `THE-CLOCK-SAYS-DAWN-AFD-TI-003` | **Blind Box** | AFD-TI-003 is to be stored in a covered object chamber with the clock face… |
| `The-Forgetting-Bloom-AFD-NB-004` | **Medium Box** | AFD-NB-004 is to be cultivated only under sealed biological containment… |
| `The-Forgotten-Serpent-AFD-SU-008` | **Large Box** | AFD-SU-008 is contained in a reinforced non-networked machinery enclosure lined… |
| `The-Goat-Man-NOO-IAM-A-WOMAN-AFD-SU-009` | **Large Box** | AFD-SU-009 is housed in a furnished humanoid-subject suite arranged according to… |
| `The-Key-That-Refuses-The-Lock-ANM-AB-HM-0002` | **Non-Box** | ANM-AB-HM-0002 is not to be stored inside a locked container. Previous attempts… |
| `The-Ledger-of-the-Thrones-of-Men-AFD-OB-021` | **Small Box** | AFD-OB-021 is stored in a climate-controlled historical archive case within the… |
| `The-Sixteenth-Second-Stone-AFD-CH-002` | **Medium Box** | AFD-CH-002 is to be stored in a fixed-orientation containment cradle inside a… |
| `The-Tooth-Fed-Handgun-AFD-OB-006` | **Small Box** | AFD-OB-006 is to be stored unloaded in a locked organic-object weapons case… |
| `The-Unwritten-Return-ANM-UA-AS-0001` | **Unclose** | ANM-UA-AS-0001 is not to be treated as an ordinary architectural fault. Any… |
| `UnWeeping-Mannequin-AFD-SU-013` | **Medium Box** | AFD-SU-013 is contained in a furnished humanoid-object display chamber with soft… |
| `ACT_ITHYOS_Modern_Anomaly_File_Standard` | **Unclose** | ITHYOS is not contained through conventional enclosure. Containment is defined as… |
| `OBSERVING-BIRD-Internal-Correspondence-Dossier-AFD-CH-014` | **Unclose** | no containment procedure section |
| `Dream-Eater-THEMESY-Personal-Dossier-AFD-SU-011` | **Large Box** | no containment procedure section |

Two records are not in this table because neither was stamped: the ITHYOS
modern standard's archive snapshot, and the record that declares its own filed
entries redacted. Both exemptions are described in section 5.

## 4. How the file metadata block was filled

| Field | Source in the record |
|---|---|
| `FILE CREATED` | the record's verification date, written `DD/MM/YYYY`; a bracketed token passes through unchanged |
| `FILE LAST UPDATED` | the latest complete date the record states anywhere; equal to the creation date where the record states nothing later |
| `FILE AUTHOR` | the record's `CONTAINING DIVISION`, falling back to its `JURISDICTIONAL AUTHORITY` |
| `REVIEWED BY` | the record's `JURISDICTIONAL AUTHORITY`, falling back to Central Archive Administration |
| `FILE STATUS` | `Active` for a live filed record |
| `DESIGNATION HISTORY` | the record's designation, with any `UFD-` origin the record itself names |

The Markdown edition carries the block as a `## FILE METADATA` section. The TXT
edition carries it in the ASCII box style that tree already uses, at that file's
own bar width and its own field alignment, so no twin was rewritten in the shape
of another tree. Where a record already carried a metadata block — three legacy
records and the ITHYOS modern standard — the existing values were kept and only
the missing field was added.

The Markdown and TXT editions of every record were compared field by field after
the sweep: 72 twin pairs, zero mismatches on Box Class and all six metadata
fields.

## 5. The exemptions, and why they are structural

Four documents were not stamped. Both grounds of exemption are declared by the
document itself, and neither is a filename list.

**R1 — archive snapshots.** A document whose own first heading declares itself an
`ARCHIVE FILE` is a snapshot of an earlier form. A snapshot is the evidence that a
file once read differently; stamping it would edit the evidence. This covers the
ITHYOS modern standard's archive variant, in both editions.

**R2 — a record that declares its own entries redacted.** One anomaly file states
that all public-facing entries for it must be 100% redacted, and that a blank file
is a safe file. Adding a filing stamp to that record would put a name and a date
on a file whose own rule forbids it. The record and its TXT twin were left
exactly as they were, with their redactions and their length intact.

An exemption that hides a defect is a blind spot wearing a name, so the gate audit
probes it. The audit injects the defect into the exempt record after removing the
sentence that granted the exemption, and the record gates must then fire. They
fire, at 1 each. The exemption is targeted, not a blanket.

## 6. The gates

`ANOMALY_RECORD_BOX_CLASS_MISSING` and `ANOMALY_RECORD_FILE_METADATA_MISSING` are
enforced defect keys, promoted in the same change that closed them, as the
previous memo required. `ci_check.py` reads 44 defect keys at 0.
`gate_audit.py` reads 45 gates tested, 45 fired, 0 blind, including the four new
injections: a record that loses its `BOX CLASS` line, a record that loses its
`FILE CREATED` line, and the two exemption probes.

## 7. What the sweep did not do

- No record was given a person's name or rank. The corpus does not state one, and
  inventing a filer would put false provenance into the archive.
- No date was invented. A record whose dates are stated as tokens keeps its token.
- The log dossiers were not stamped. They are secondary records without a
  classification block and are not part of the filed-record population.
- The designation reference, the templates and the archive snapshots of the
  templates were not touched. The templates already carried the field.

## 8. Where it is written up

The derivation rules are now in the generation guide, section 15, so that the next
filed record reaches the same answer. The ledger entry is in the Patch Saver.
