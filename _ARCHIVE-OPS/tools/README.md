# Archive Tools

Working tools for the A.C.T archive. Not fiction, not canon.

| File | What it is |
|---|---|
| [engine.py](engine.py) | The archive rendering engine: per-column word wrapping, the ASCII box renderer, the Markdown table renderer, the 118-character width gate, and the markdown-to-box converter |
| [build_tech_crosswalk.py](build_tech_crosswalk.py) | Builds the technology index crosswalk: every record block in both technology READMEs carries a link to both editions |
| [build_master_index_crosswalk.py](build_master_index_crosswalk.py) | Builds the Master Index 50 crosswalk: every entry carries a link to both editions in both files |
| [validate_crosswalk_links.py](validate_crosswalk_links.py) | Resolves every link in the five crosswalked index files against the working tree |
| [measure_review_findings.py](measure_review_findings.py) | Measures all 73 findings of Review 1, Review 2, Review 3, the 2026-12-06 proofreading preview, the 2026-12-06 fresh review of `42a8054`, the 2026-12-07 site and floor review and the 2026-12-08 History BOOK layout review against the working tree, one line per finding, with a fixed set of statuses |
| [restore_book_list_markers.py](restore_book_list_markers.py) | Puts back the list markers a re-wrapping pass stripped. A list item whose text begins with a bold run was read as a continuation of the item above it, so the item lost its marker and was absorbed. The markers are taken from the compiled source volume held in the repository history, and the tool refuses to write a block whose words moved |
| [build_book_contents.py](build_book_contents.py) | Rebuilds the Table of Contents of the History BOOK from the headings that are in its body, as a linked and nested list, and refuses to write a contents whose links do not resolve |
| [normalize_list_markers.py](normalize_list_markers.py) | Gives every list one marker, so a list that opened with a hyphen bullet and continued with em dashes renders as a list. Reports with `--check`, repairs with `--fix` |
| [adjudicate_markers.py](adjudicate_markers.py) | Checks the marker sweep against the repository's own history: every converted line is looked up by its text in the tree of the session base commit, and the verdict says whether the sweep restored the author's marker or whether the line has to be read by hand |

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

**The Part measurement was quoting a remembered figure until 2026-12-06.** The message said
each old Part file's body was "86% to 100%" contained in its successor, and that range was
hardcoded in the text rather than measured. The instrument now resolves the last commit that
still held the Part directory — the files are no longer in the tree, so reading `HEAD` made
the proof unmeasurable — measures each file against its successor, and quotes what it finds:
**77% to 100%**. The same pass stopped R4-15 from quoting remembered tool counts and made it
read the live figures instead.

## The list-marker rule

Markdown treats `-` as a bullet. It does not treat an em dash or an en dash as one, so a
list that opens with a hyphen bullet and continues with em dashes renders as one list item
followed by a paragraph. The corpus carried that shape in 223 list blocks across 116 files,
in both editions, and nothing gated it.

`normalize_list_markers.py` gives every list one marker, and `MIXED_LIST_MARKERS` in
`corpus_numbers.py` holds the result at zero. The rule is deliberately narrow: a list that
uses **one** marker throughout is that file's established form and is not touched — the
technology index, the open-questions chapters of the technology records and the definition
lists in the designation reference all write their lists with em dashes on purpose. The
defect is the *mix*, because inside one list the reader cannot tell which lines are items.

```
python3 _ARCHIVE-OPS/tools/normalize_list_markers.py --check
python3 _ARCHIVE-OPS/tools/normalize_list_markers.py --fix
```

### Checking the sweep against the history

A sweep that rewrites hundreds of lines by pattern has to be checked against something
stronger than a pattern. The repository keeps its own history, and the history records what
the author wrote before a later pass introduced the em dashes. `adjudicate_markers.py` looks
every converted line up by its text in the tree of the session base commit and reports what
the base carried there:

| Verdict | Lines | Meaning |
|---|---|---|
| RESTORED | 502 | The same text was a hyphen bullet at the base, so the sweep put back the marker the author had written. |
| BASE-EM-DASH | 0 | The base itself carried the em dash. There were none. |
| NOT-AT-BASE | 29 | The text was not a bullet line at the base, so the base cannot settle it and the line is read by hand. |

Twenty-seven of the twenty-nine hand-read lines were genuine list items. Two were false
positives — an em dash that separated a definition inside a single bullet, and an em dash
that separated a link from its description — and both were repaired. The instrument is the
record of how that was decided, and it can be re-run at any time:

```
python3 _ARCHIVE-OPS/tools/adjudicate_markers.py
```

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

## The History BOOK

The History BOOK is the one file in this repository that is explicitly a book rather than a record, and it is
Markdown-only by the root README's rule. The 2026-12-08 pass laid it out as one, and two tools carry the work.

`restore_book_list_markers.py` is the measurement that pass rests on. A re-wrapping pass read a list item whose text
begins with a bold run — `**Recovery Division**: Tasked with locating…` — as a continuation of the item above it,
because the marker check could not tell a bold run from a marker. The item lost its marker and was absorbed into the
item above, and in places it was given an em dash instead, so one list ended up carrying two markers and the
*one list, one marker* rule could no longer see it as a list at all. Eighty items in the book had been absorbed this
way.

The tool reads the compiled source volume from the repository history, aligns it with the file word by word, puts the
marker back on every item that lost one, and re-wraps the list to the book's own width. It refuses to write a block
whose words moved, and it leaves a list that lost nothing alone.

```
python3 _ARCHIVE-OPS/tools/restore_book_list_markers.py \
    "a17dfd0:A.C.T_UNIVERSE_DOCUMENT/'A History of Anomaly Containment Transformation' BOOK.md" \
    "A.C.T Universe Document/A History of Anomaly Containment Transformation BOOK.md"
```

The same measurement over the whole corpus finds 573 list items across 55 other files that lost their marker, and
every one of them is provable by the same test. That is carried as the open finding `R7-03` and is deliberately not
repaired here: each of those files has a plain-text twin, so a repair there is a repair of two files and a re-read of
both.

`build_book_contents.py` rebuilds the book's Table of Contents from the headings that are in its body, as a linked and
nested list of the front matter, the eight Books, the chapters and the numbered sections. It refuses to write a
contents whose links do not resolve to a heading that is in the file.

```
python3 _ARCHIVE-OPS/tools/build_book_contents.py \
    "A.C.T Universe Document/A History of Anomaly Containment Transformation BOOK.md"
```

Both are measured by the finding instrument: `R7-01` reads the contents and the headings and `R7-02` reads the book
against the compiled source volume. Both were proved by reintroducing the defect each catches and watching the finding
go back to *open*.
