# _ARCHIVE-OPS

Backstage. Nothing in this folder is part of the fiction, and none of it should be cited as an
in-world document.

## What lives here

[tools/](tools/) holds the validation and rendering code: the archive engine, the corpus measurement script,
the gate audit, the paragraph re-flow and the batch bootstrap. [PATCH SAVER/](PATCH%20SAVER/) holds the batch ledger.
[STORY WRITING RULE/](STORY%20WRITING%20RULE/) holds the house narrative rules. [RESEARCH FOLDER/](RESEARCH%20FOLDER/) holds the research memos.

## The rule that governs it

Anything a report quotes must be measurable by [corpus_numbers.py](tools/corpus_numbers.py). A figure that script
cannot produce is not a figure the archive may state.

## Working practice: push at the end of every pass

The owner's standing instruction: **push, do not wait.** A pass ends with its work committed and pushed, not
held in the worktree for a later session and not left for someone else to ask about. Work that has not been
pushed is work that can be lost, and the loss is invisible until somebody reads the remote. Reaffirmed
2026-12-24 ("Always Push"), 2026-12-28, and 2026-12-29 — and proved, not just stated: the sandbox reset struck
five times in two days, and every strike was survivable only because the remote held the complete pass state. The
remote is the source of truth; the clone is disposable; a pass that ends unpushed has not ended.

## Owner shorthand

**`p` means proceed.** The owner's standing instruction, given 2026-12-24: a bare `p` in a prompt is
proceed / continue / next. It starts the next queued fix, or continues the pass in flight, without waiting for
a longer instruction and without asking which one. A pass it starts still ends under the push rule above: gates
green, committed, pushed.

**An ask is explained in full.** The owner's standing instruction, given 2026-12-24: when something must be
asked of the owner, the ask carries the whole explanation - what the finding found, what the corpus says and
where it was read, what the live options are, and what each option does to the corpus and to the instruments.
Never a short bare question. The explanation is filed as a memo in the RESEARCH FOLDER, the options are put
with their consequences, and the ruling, once given, is recorded in the Patch Saver and carried in the
detector's message.

**Every fix, update and push is logged for the other reviewer.** The owner's standing instruction, given
2026-12-28 with the upload of `ACT_Review_13c426c.md`: each fix, update and push gets an entry in
[`REVIEWER_HANDOFF.md`](REVIEWER_HANDOFF.md) - short, factual, one entry per action, with the commit - so
another reviewer can read what was done without reconstructing it from git history. The owner added the style
rule 2026-12-29: every file a handoff entry mentions is an embed link, `[mention](REVIEWER_HANDOFF.md)`, pointing at the file
as it sits in the tree, the path written relative to the handoff file so the links resolve on GitHub, so the
reviewer can click the mention and read the file. The owner added the link rule the same day: a link is
always a git link - a relative repository path, or an immutable GitHub commit link - and never a link that
embeds the arena session branch ref, which dies with the session; the corpus carried 234 arena-ref links and
all are now relative, with `ARENA_BRANCH_LINKS` standing as a CI key that reads zero. A link is also
merge-proof: an absolute link may only point at an immutable commit hash, never a branch ref, so it keeps
working after the working branch merges with any branch - `BRANCH_REF_LINKS` enforces this across every
Markdown file, corpus and operations alike, and commit links in the handoff log are written as full
`/commit/<hash>` URLs. Merging with a merge commit keeps those hashes in the merged branch's history; a
squash merge does not, though GitHub still resolves them through the pull request. A pass is not complete
until its handoff entries are written and pushed.

Two rules go with it.

**Sync before you start.** The clone drifts from its own branch. The branch may carry no upstream at all, in
which case `git status -sb` shows nothing about how far behind it is and `git rev-list HEAD..@{u}` fails. Ask
the remote directly instead:

```
git fetch origin <branch>
git rev-parse HEAD origin/<branch>
```

If the two differ, the local clone is behind. `git reset --mixed origin/<branch>` moves the branch pointer and
the index and leaves the worktree byte-identical, which is the safe way to catch up — verify that by hashing
the worktree before and after, not by assuming it.

**Push only to the session branch, and only after the gates pass.** `ci_check.py` reads 46 defect keys and
`gate_audit.py` reads 47 gates. A branch tip that reads zero on both is the thing worth pushing. A pass that
leaves them failing should be fixed before it is pushed, not after.
