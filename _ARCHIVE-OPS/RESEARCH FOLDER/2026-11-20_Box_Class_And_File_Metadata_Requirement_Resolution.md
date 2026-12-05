# Box Class And File Metadata — Which Document Governs, And Why

**Date:** 2026-11-20
**Scope:** The two record fields Review 2 reported at zero coverage — `BOX CLASS` and `FILE METADATA`
**Method:** `_ARCHIVE-OPS/tools/corpus_numbers.py` and `_ARCHIVE-OPS/tools/gate_audit.py`, plus a
field-by-field comparison of the live templates against the designation reference
**Status:** Rule resolution complete. Record-level backfill not started, and it is not a stamping job.

---

## The question this record answers

Review 2 finding R2-04 reported `BOX CLASS` at 0 of 45 modern records and compared it to Review 1
finding F-11 on `FILE METADATA`, then said the two must not be left in separate states: backfill both
in one pass, or demote both to optional in one pass.

That instruction cannot be carried out without first answering a prior question, which the review did
not ask: **which document is authoritative for whether these fields exist at all?** The corpus contains
three documents that can each make that claim, and they do not agree.

1. `ACT_Complete_Designation_and_Class_Reference.md` §I-8 defines `Box Class`, lists eleven
   recognised categories, and states that "Every anomaly file states its structure category so the
   physical plant, not just the procedure, is on record."
2. `ACT_Anomaly_Standard_Format.md` and `ACT_Anomaly_RCT_Format.md` are the forms a record is filed
   from. Before this pass, neither carried a `BOX CLASS` field at all.
3. The records themselves — 128 anomaly-tree documents that state a containment class value — carried
   no `BOX CLASS` and, in 118 cases, no file metadata of any form.

Two of the three said a field was required. The third said nothing. That is a template gap, not a
corpus-wide absence of a rule, and it has to be diagnosed as one, because the two diagnoses imply
opposite corrections.

## What was measured

Figures come from `corpus_numbers.py`, run against the working tree in the turn they are quoted.

| Figure | Value | Meaning |
|---|---:|---|
| `ANOMALY_FORMAT_TEMPLATES` | 4 | Live anomaly file format templates, MD and TXT editions of the Standard Format and the RCT Format |
| `ANOMALY_TEMPLATE_BOX_CLASS_MISSING` | 0 | Live templates that do not offer the field, after this pass |
| `ANOMALY_TEMPLATE_FILE_METADATA_MISSING` | 0 | Live templates that do not carry the metadata block, after this pass |
| `ANOMALY_RECORDS_WITH_CONTAINMENT_CLASS` | 128 | Anomaly-tree documents stating a containment class value |
| `ANOMALY_RECORD_BOX_CLASS_MISSING` | 128 | Of those, the number with no `BOX CLASS` |
| `ANOMALY_RECORD_FILE_METADATA_MISSING` | 118 | Of those, the number with no file metadata of any form |

Two measurements were taken to keep the denominators honest, and both changed the answer.

**The templates are identified by shape, not by name.** A template is any document that offers a
bracketed `CONTAINMENT CLASS` option list. A record whose containment class is the single bracketed
value `[BLANK]` is a record, not a template, and was counted as a record. The archive variants of the
two format templates are excluded by their own first heading, which declares them archive files. No
filename appears in either test.

**`FILE METADATA` has more than one form in this corpus, and counting one of them understates the
coverage.** The 242 technology records under `TECH_MD` do not use the template's `FILE CREATED:` line;
they carry a `## FILE METADATA` heading with a `Created:` bullet. Every one of the 242 has that
heading. The 118 anomaly-tree files counted as missing are genuinely missing: no heading, no
`FILE CREATED:` line, no `Created:` bullet, in any form. The earlier figure of 74 of 79 missing
referred to technology records and is now stale in the opposite direction — that gap was closed on
2026-10-22, and every technology record has carried the block since.

## The resolution

**Neither field is demoted. Both stay required, and the document that changes is the form.**

`ACT_Complete_Designation_and_Class_Reference.md` §I-8 is the authority. It is already correct, and
it is not changed. It remains the only place that defines what `Box Class` means, which eleven
categories exist, and that the class and the box class are two separate fields that must be filled
separately and consistently. It even names the failure this prevents: writing "REACTIVE" where the
question asked for a box.

The live file format templates were the defective documents. `ACT_Anomaly_Standard_Format.md` and
`.txt`, and `ACT_Anomaly_RCT_Format.md` and `.txt`, now each carry:

```
BOX CLASS: [Small Box / Medium Box / Large Box / Massive Box /
Enclosure Box / Box-cass / Monitoring Field / Blind Box / Eye Box /
Non-Box / Unclose]
```

The category list is byte-identical to the reference's list, in the reference's order, including the
`Box-cass` spelling that the 2026-09-08 working notes record as canon. The field sits directly beneath
`CONTAINMENT CLASS` in the classification header, where the reference's instruction that the two be
filled separately is easiest to honour. The Standard Format's worked example header carries a value as
well — `BOX CLASS: Medium Box` against `CONTAINMENT CLASS: REACTIVE` — because an example that omits
the field teaches a record that omits it.

`FILE METADATA` needed no template change: the block was already in the Standard Format and the RCT
Format, with its six fields. Its absence in 118 anomaly-tree records is a corpus gap, not a rule gap,
and it is the same kind of gap as the missing `BOX CLASS`.

The agent-side generation guide now lists `BOX CLASS` among the required fields and adds the step that
assigns it separately from the containment class. It states that the file metadata block is a filing
stamp, completed at filing from the filing record, so that a generator does not invent an author or a
date to fill it.

The writer-side generation standard was examined and deliberately left unchanged.
`A.C.T Anomaly Creation Rule/ACT_Generation_Standard_2026_Update.md` §5 lists the Path 1 foundation
fields added by owner ruling in 2026 — registry band, lifecycle state, hazard tags. It is not a list of
the classification header, and the classification header's field set is defined by the file format and
the designation reference. A writer following that standard is directed to the format, and the format
now carries the field.

## What this deliberately does not do

**No record was stamped.** 128 records need a `BOX CLASS` value and 118 need a file metadata block.
Neither value can be derived by rule. A box class answers "what kind of structure will reality
tolerate around this anomaly", which is read off that record's own containment procedure, containment
site, and chamber description — the physical plant, not a classification label. A file metadata block
is a statement about filing history: who filed it, when, who reviewed it, what status it holds. That
history is not in the record body, and inventing it would put false provenance into the archive.

**The two fields are queued as one sweep, not two.** Review 2's instruction was that they must not be
left in separate states. They are not: both are now mandated by the template, both are measured by the
same instrument, and both are queued for the same backfill pass over the same 128 records. The pass
that adds a box class to a record is the pass that adds its metadata block.

**The archive format variants were left as they are.** `ACT_Anomaly_Standard_Format_Archive.md` and
`ACT_Anomaly_RCT_Format_Archive.md`, and their TXT twins, are snapshots of an earlier form, and they
say so in their own first heading. A snapshot is evidence of what the form was. Editing one to match a
later form would destroy the only evidence that the two differed.

## The gates

Two defect keys were added so the templates cannot lose these fields again, and each was proven to
fire by injecting the defect into a scratch copy of the repository:

| Gate | What it holds | Injection used to prove it |
|---|---|---|
| `ANOMALY_TEMPLATE_BOX_CLASS_MISSING` | Every live anomaly file format template offers the `Box Class` option list | The option-list line removed from the Standard Format; the worked example inside the same document still carried a `BOX CLASS` line, so the gate tests for the option list and not for any match |
| `ANOMALY_TEMPLATE_FILE_METADATA_MISSING` | Every live anomaly file format template carries the metadata block | The `FILE CREATED:` line removed from the Standard Format |

`gate_audit.py` reports 41 gates tested, 41 fired, 0 blind. `ci_check.py` enforces both new keys and
reads 42 of 42 defect keys at zero.

## The instrument

Six figures were added to `corpus_numbers.py`, all read in the turn they are quoted. The four template
figures are enforced defect keys; the two record figures are reported scale figures, not defects,
because a defect key that reads non-zero fails the build, and the record gap is real and open until
the sweep runs. A future batch that completes the sweep promotes the two record figures to defect
keys in the same change that closes them.

Both the template test and the record test use the same shape-based classifier, so a document cannot
be counted as a template to satisfy the template count and as a record to escape the record count.

## What later work should do

1. Work the 128 records in batches. For each, read that record's own containment procedure, site, and
   chamber description, and derive the box class from it. Do not assign a default to a record whose
   physical plant is not described.
2. Add the file metadata block in the same pass, from filing history rather than from the record body.
   Where filing history is not recoverable, the honest field value is the one the form already
   offers for an unknown reviewer.
3. Promote `ANOMALY_RECORD_BOX_CLASS_MISSING` and `ANOMALY_RECORD_FILE_METADATA_MISSING` to defect
   keys in the change that closes them, and re-run `gate_audit.py` to prove both fire.
4. Watch for the record body that already answers the question. The ITHYOS record states that it "is
   not contained through conventional enclosure" and is held beneath the abyss floor in the Final
   Contact Vault. That is the file whose box class is the hardest to state and the easiest to get
   wrong, and it is the one to read first.
