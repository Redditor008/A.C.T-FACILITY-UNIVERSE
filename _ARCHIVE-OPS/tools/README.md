# Archive Tools

Working tools for the A.C.T archive. Not fiction, not canon.

| File | What it is |
|---|---|
| [engine.py](engine.py) | The archive rendering engine: per-column word wrapping, the ASCII box renderer, the Markdown table renderer, the 118-character width gate, and the markdown-to-box converter |
| [build_tech_crosswalk.py](build_tech_crosswalk.py) | Builds the technology index crosswalk: every record block in both technology READMEs carries a link to both editions |
| [build_master_index_crosswalk.py](build_master_index_crosswalk.py) | Builds the Master Index 50 crosswalk: every entry carries a link to both editions in both files |
| [validate_crosswalk_links.py](validate_crosswalk_links.py) | Resolves every link in the five crosswalked index files against the working tree |
| [measure_review_findings.py](measure_review_findings.py) | Measures all 63 findings of Review 1, Review 2, Review 3 and the 2026-12-06 proofreading preview against the working tree, one line per finding, with a fixed set of statuses |

## The finding instrument

`measure_review_findings.py` is the only way this repository answers "is that review finding
closed?". It prints one line per finding and ends with a tally.

| Status | Meaning |
|---|---|
| `FIXED` | The measurement shows the defect is gone |
| `OPEN` | The defect is still there, and the line says exactly where |
| `PARTIAL` | The substance was addressed and part of the finding survives |
| `FALSE` | The finding does not describe the corpus as it stands |
| `ERROR` | The measurement raised. A failed measurement is not a pass |
| `STALE` | The finding describes an older snapshot of the instruments, not a defect in the corpus |

`FALSE` is a status of its own on purpose. A finding that quotes a convention inside a
backticked code span is not an open defect, and this repository has a documented history of
false findings and a recorded practice of retracting them. A retraction is a repair too.

Two rules keep the instrument honest. It measures against the scope each finding used,
because a count under a different scope is not the same finding. And it excludes the review
documents and the finding-status memos from its citation scans, because those files
quote the defective strings on purpose: they are the findings, not claims the corpus makes.

One rule was learned in the 2026-12-06 pass and is worth keeping. A fenced entry in a policy
is a path only when it opens with a real root of the tree. A fenced block that names a
collection in prose — "Site Dossier collection, Central Archive" — describes where
something lives without pointing at it, and reading it as a path reports a dead pointer
that does not exist. The corrected check resolves every path the continuity policy names
and reports zero missing.

Some findings are closed by measurement rather than by repair, and the instrument is what
proves it. Two of them are the 2026-12-06 preview's R4-03 and R4-13: the ITHYOS title block,
which the Anomaly Classification Manual quotes verbatim and calls the beginning of A.C.T anomaly
doctrine, and the one modern log dossier without a Markdown edition, which the Markdown Log
shelf README already accounts for with its fifty-five-and-fifty-four counts. Both were read in
isolation first, and both were escalated to the owner in error before the governing files were
read. The instrument now measures both closures so they cannot quietly reopen.

Two measurements in that pass read the repository's history rather than its files.
`part_consolidation_proved()` retrieves each Part file that the previous layout held and
measures how much of its body the file that now carries its subject contains, which is what
turned "the Part series was consolidated" from a guess into a measurement. It returns
*unprovable* rather than *failed* if the history ever stops holding those files, because an
unprovable claim is not a failed one.

Run it with:

```
python3 _ARCHIVE-OPS/tools/measure_review_findings.py
```

## Why this folder is tracked

These tools used to live in an untracked `.arena/` directory. That directory has been wiped
repeatedly by workspace resets, and the engine had to be rebuilt from shipped output twice.
It is tracked here so that the renderer and its limits survive.

The `never commit .arena/` rule still applies to `.arena/` itself, which holds scratch
scripts. Anything worth keeping moves here.

## Running it

```
PYTHONPATH=_ARCHIVE-OPS/tools python3 _ARCHIVE-OPS/tools/engine.py
```

Run without arguments it executes its self-test: the box renderer, the Markdown table
renderer, the converter, and the width gate.

## The specification it is held to

- Every line of a `.txt` archive file, box rule included, is at most **118 characters**.
- Markdown pipe tables are exempt, because they render wrapped.
- Column widths are `[28, 87]` for two-column registry tables and `[28, 43, 43]` for
  three-column tables. Column 1 is 26 usable characters in both.
- The rule immediately below a box header is `=`. Every other rule is `-`.

## Verified against

The renderer reproduces the shipped reference twin
`TECH-GOI-055-1-Cairn-and-Lintel-Threshold-Stone-Marking-System.txt` **byte-identically**,
24 lines against 24. Across the archive, 1,136 of 1,243 boxes round-trip exactly. The 104
that do not carry correct widths and differ only because the readback joins a wrapped cell
with a space before re-wrapping it.
