# 2026-12-08 — the History BOOK, laid out as a book

**Question put:** make the explicit `BOOK` file read as a book where that is supportable, repairing the broken Book V
heading, the contents/body numbering mismatch and the malformed closing inventory, without changing any canon and
without creating a plain-text twin. **Answer:** the book was already a book in substance and was not a book in
arrangement. It is now one. Three defects were named and are fixed; a fourth was found while measuring them and is
also fixed; one residual is measured, recorded as an open finding, and deliberately left alone.

**The measurement:** **73 findings** across all seven reviews — **51 fixed, 17 open, 2 partial, 2 false, 1 stale**.
Review 7 is this pass and adds 3: 2 fixed, 1 open.

---

## 1. What the book already was

The file is `A.C.T Universe Document/A History of Anomaly Containment Transformation BOOK.md`, 179 KB, roughly 24,000
words. It was read end to end before anything was changed, and the finding was that the *substance* needed no work.

It already had a title statement, a compiler's preface, a reader's orientation, a table of contents, eight Books,
fifty chapters, and a closing assessment. The chapters carry their own sub-headings, the doctrine is intact, and the
whole thing reads as one continuous volume rather than a pile of files. The compiler's preface says as much about its
own intent.

The root README already declares the book Markdown-only, and the file has no `.txt` twin. That is the right shape for
a book: a book is read as a book, and a plain-text mirror of a 179 KB volume is a second copy to keep in step with the
first. **No twin was created, and the standing rule that the BOOK is Markdown-only was left exactly as it was.**

## 2. The three named defects

### 2.1 The Book V title was broken in two places

The heading read

```
## Book V — External Powers, Rival Structures, and the Organized World Around the
Anomalous
```

in the body, and the same split appeared in the contents. A heading that is broken across a line is not a heading: the
second half falls out of the heading and is read as a line of text, so the title of Book V was, to any tool that reads
headings, `Book V — External Powers, Rival Structures, and the Organized World Around the`. The contents could not
link to the full title, because the full title was not a heading anywhere in the file.

Both occurrences are now one line. The title is one heading in the contents and one heading in the body, and they are
the same string.

### 2.2 The contents named seven numbers that no heading carried

The compiled volume's contents named eight letter-suffixed sections: `16A`, `22A`, `22B`, `22C`, `26A`, `27A`, `28A`
and `46A`. In the body, only one of them existed: `Chapter 28A — The Twelve Anomaly Log Categories` is a heading in
its own right. The other seven were names the contents used and the body never carried, so a reader who followed `27A`
into the book found nothing there.

**The ruling: the body takes the number, and the contents names each section precisely.** The numbers went into the
headings they name, and where one contents entry had covered a group of headings, each heading in that group took the
next number of the same series. The book already numbers its subsections with letters — `22A`, `22B`, `22C` — so this
continues a convention the book set for itself.

| Compiled volume's contents | Now in the body | Ruling |
|---|---|---|
| `16A. Operational Culture and Division Function in Daily Practice` | `16A. Operational Culture`, `16B. Division Function in Daily Practice` | one entry named two headings, so it became two |
| `22A. The Standard Format — Full Field Structure` | `22A. The Standard Format — Full Field Structure` | unchanged apart from the number |
| `22B. The RCT Format — Full Block Structure` | `22B. The RCT Format — Full Block Structure` | unchanged apart from the number |
| `22C. File Saving Convention and Designation Reference` | `22C. File Saving Convention`, `22D. Designation Format Reference`, `22E. Field Type Code Reference` | one entry named three headings, so it became three |
| `26A. Transformation Authorization Protocol in Full` | `26A` to `26F`, the six headings of the protocol block | one entry named six headings, so it became six |
| `27A. Containment Structure Categories Explained` | `27A. Containment Structure Categories` | the heading keeps its own title; the contents used a longer descriptive form |
| `28A. The Twelve Anomaly Log Categories` | `Chapter 28A — The Twelve Anomaly Log Categories` | already a heading, already correct |
| `46A. The 004-Series Amnestic Compound Reference` | `46A. The 004-Series Amnestic Compound Reference` | unchanged apart from the number |

**What this costs, stated plainly.** Three phrases the compiled volume's contents used — *and Division Function in
Daily Practice*, *and Designation Reference*, *Protocol in Full* — and one — *Explained* — no longer appear in the
contents, because the contents now names each section exactly instead of naming a group with a phrase. Every one of
those words is still in the book, in the heading it belongs to. No heading's wording was changed except for the number
put in front of it, and no body text was touched.

**The contents was rebuilt as a linked, nested list.** It now names the front matter, the eight Books, the fifty-one
chapters and the fifteen numbered sections, and every name is a link that resolves to a heading in the file. The
compiled volume's contents was plain text with no links at all, so nothing in it could be followed.

### 2.3 The closing inventory had lost five of its markers

The closing assessment ends with an inventory of what the book contains: thirty-four entries. Five of them had lost
their bullet marker and were read as continuation lines of the entry above — the *Full breach logic* entry, the *Full
sample GOIs* entry, the *Complete historical origin* entry, the *Foundational anomaly case study: NEMNOLIA* entry and
the *Operational doctrine sequence* entry. The compiled volume had all five as bullets. They are bullets again.

## 3. The fourth defect, found while measuring the third

Measuring the closing inventory turned up the same damage elsewhere in the book, and much more of it.

A pass that re-wrapped the prose read a list item whose text begins with a bold run —
`**Recovery Division**: Tasked with locating, securing, retrieving…` — as a continuation of the item above it, because
the marker check could not tell a bold run from a marker. The item lost its marker and was absorbed into the item
above. In some places the absorbed item was given an em dash instead of a hyphen, so one list ended up carrying two
different markers and the archive's own *one list, one marker* rule could no longer see it as a list at all.

**Eighty list items in the book had lost their marker this way.** The wings, the jurisdiction types, the operational
doctrine sequence, the threat scale, the fracture index, the box categories, the log-category selection rule, the site
categories and the closing inventory are all lists again.

**The evidence for what each item was is the compiled source volume itself.** The repository history holds the file
the book was compiled from, and every affected block of text in the book today is word for word the block that volume
carried. That is what makes the repair provable rather than a guess: the wording was taken from the book as it stands,
and only the marker in front of each item was put back.

**The wording did not move.** The whole repair was measured as a word-sequence comparison before and after: 24,094
words before, 24,094 words after, and the two sequences are identical once the markers are set aside. Every list the
repair touched is written with the marker that list has in the compiled volume, so a repaired list does not carry two
markers. Lists the repair did not touch were left alone.

### 3.1 The tool, and why it exists

`_ARCHIVE-OPS/tools/restore_book_list_markers.py` performs the repair and refuses to write a block whose words moved.
It reads the source volume from the repository history, aligns it with the file word by word, puts the marker back on
every item that lost one, and re-wraps the list to the book's own width. It is kept in the tools folder because the
same defect is in other files, and the next pass that repairs one of them needs the measurement, not a fresh
investigation.

## 4. The residual, measured and left alone

The same measurement run over the whole corpus finds the same defect in other files.
**573 list items across 55 files** had lost their marker, and every one of them is provable by the same test the book
was repaired by: the block of text the file carries now is word for word the block the compiled source volume carried.
The worst is `00_GOI_Development_Roadmap.md` with 77.

**Nothing outside the History BOOK was repaired in this pass, and the reason is recorded rather than waved away.**
Every one of those files has a plain-text twin, so a repair there is a repair of two files and a re-read of both, and
some of them carry doctrine that other documents quote. That is a separate piece of work with its own review, and
folding it into a pass that was asked to lay out one book would have meant changing 110 files without being asked to.
The count is carried as **R7-03**, which reads *open*, so it is visible in the finding instrument rather than buried
here.

## 5. The instrumentation carries both, and both were proved to fire

`R7-01` reads the contents of the book and the headings of the body and fails if any contents link does not resolve,
if any Book or chapter in the body is not named in the contents, if a letter-suffixed section in the body is not named
in the contents, or if a heading is broken across a line.

`R7-02` aligns the book with the compiled source volume and fails if any list item the volume carried is no longer an
item in the book. The contents block is set aside before the comparison, because the contents is an index rather than
content and was deliberately rebuilt.

Both were proved by reintroducing the defect each catches and watching the finding go back to *open*: a marker was
stripped from the Recovery Division entry and `R7-02` named it, and the Book V title was split across two lines again
and `R7-01` named the heading and the link that stopped resolving. Both files were then restored and the findings went
back to *fixed*.

`_ARCHIVE-OPS/tools/build_book_contents.py` rebuilds the contents from the headings that are in the body and refuses
to write a contents whose links do not resolve.

## 6. The verification run

| Instrument | Result | Exit |
|---|---|---|
| `measure_review_findings.py` | 73 findings measured: 51 fixed, 17 open, 2 partial, 2 false, 1 stale | 0 |
| `ci_check.py` | 49 defect keys checked, all read 0 | 0 |
| `gate_audit.py` | 50 gates tested, 50 fired, 0 blind | 0 |
| `validate_goi_register.py` | 30 register rows, 30 dossiers, 44 reserved numbers, 330 field comparisons, 0 problems | 0 |
| `validate_crosswalk_links.py` | 599 links checked, 0 unresolved | 0 |
| `MIXED_LIST_MARKERS` | 0 | 0 |
| `git diff --check` | clean | 0 |

## 7. Scope note — what this memo does not claim

- It does **not** claim the corpus is clean. Seventeen findings are open, and the one this pass added is the largest
  of them.
- It does **not** claim the book reads better in every respect. The book was already a book in substance, and this
  pass changed its arrangement, not its content.
- It does **not** claim the words of the book were changed. They were not: the repair was measured as a word-sequence
  comparison before and after, and the two are identical.
- It does **not** claim the other fifty-five files are wrong. It claims their lists are short an item, that the
  shortage is provable, and that it has not been repaired.
- It does **not** create a plain-text twin of the book, and it does **not** change the rule that says the book is
  Markdown-only.
- It does **not** add or remove a heading, and it does **not** change the wording of a heading except for the number
  put in front of it.

---

*Written 2026-12-08. Sources: the compiled source volume held in the repository history at `a17dfd0`; the book as it
stood before this pass; the root README's rule that the BOOK is Markdown-only; and the tools under
`_ARCHIVE-OPS/tools/`.*
