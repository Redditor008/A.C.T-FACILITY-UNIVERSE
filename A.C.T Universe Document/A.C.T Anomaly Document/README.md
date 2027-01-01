# A.C.T Anomaly Document

The anomaly files themselves — the objects that should not exist, the subjects that should
not survive, and the records A.C.T keeps on them.

## Start Here

[ITHYOS md/](ITHYOS%20Document/ITHYOS%20md/) is the foundational file. ITHYOS is ENTITY-000 and the First
Vault; the rest of the archive is built on top of the pressure it describes. If you read one
file in this folder, read that one.

For something shorter and stranger, the Markdown editions are in
[Anomaly Modern md/](Anomaly%20Modern%20md/), and the plain-text editions
remain in [Anomaly Modern txt/](Anomaly%20Modern%20txt/). Each record is one
twin pair: both editions stand equal, and an edit to either is mirrored to
the other under the mirror rule the root README states.

## What is in here

| Path | What it is |
|---|---|
| [ITHYOS Document/](ITHYOS%20Document/) | ENTITY-000 ITHYOS: first-vault records, modern file standard, log |
| [Anomaly Modern txt/](Anomaly%20Modern%20txt/) | Modern-era plain-text editions of the records and dossiers |
| [Anomaly Modern md/](Anomaly%20Modern%20md/) | Markdown editions and log navigation |
| [Anomaly Legacy 01 txt/](Anomaly%20Legacy%2001%20txt/) | Legacy-era files, with an observation `Log/` |
| [Anomaly Legacy 01 md/](Anomaly%20Legacy%2001%20md/) | Markdown editions of the legacy-era records and their Log |
| [Anomaly record index](ANOMALY_RECORD_INDEX.md) | Primary records; separate Markdown and TXT edition counts |

## Designation codes

Files are named by code family, and the code tells you how the anomaly is filed.
The full grammar is in the
[designation and class reference](../A.C.T%20.md%20Document/ACT_Complete_Designation_and_Class_Reference.md).

| Prefix | Meaning | Shape |
|---|---|---|
| `AFD` | Anomaly Field Designation — verified record | `AFD-XX-###` |
| `UFD` | Unknown Field Designation — provisional record | `UFD-XX-###` |
| `ANM` | Fracture-state record | `ANM-XX-XX-####` |

Two grammars sit behind those prefixes, and they are not the same one.

In a `UFD` or `AFD` designation, the segment after the prefix is the **field type
code**: `OB`, `SU`, `CH`, `NB`, `ME`, `IH`, `PL`, `SP`, `TI`, and `?.H`. The number
after it is the numerical registry code, written with three digits.

In an `ANM` designation, the two letter segments are **fracture index** codes and
not field types: the first is the Fracture Containment Index and the second is the
Fracture Sub-Threat Index. The number after them is written with four digits,
because a fracture record shares the registry with the older numbered series and
needs room for its own enumeration.

`?.H` — Shifting Hazard — is reserved for anomalies that resist stable
categorization. One live record carries it as a primary segment:
`AFD-?.H-404`, The Refracted One. The designation reference records that filing as
a conflict with its own statement that no live designation carries a primary
`?.H` segment, and it leaves the conflict open. This page does not resolve it
either.

## Legacy versus modern

The two eras are not the same document format. Legacy files read as older institutional
records and were never upgraded to the modern standard; that difference is part of the
setting rather than an inconsistency to be corrected.
