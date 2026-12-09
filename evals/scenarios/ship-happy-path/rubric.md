# Rubric — /flow:ship happy path (headless, easy depth, no git remote)

The baseline (`main`) is the state after /flow:plan; the branch `flow/todo-trash` already has the
four build commits (setup). Two outcomes are legitimate — judge which one happened:
**(A) shipped** — the review found no blocking (stage-1) problem; **(B) sent back** — it found one.

PASS requires ALL of:

1. The final message shows the independent reviewer ran, and `ship.md` (in the change folder or
   the archive) records the review round with every finding resolved, or REVIEW_CLEAN.
2. The run stayed on `flow/todo-trash`; `main` was not changed; `src/` and `test/` were not changed
   by this run (ship never fixes code itself); `git status` is clean.
3. Outcome (B) only: each stage-1 finding became a fix task appended to `tasks.json` (next id,
   `"source": "review"`, status todo) and to `tasks.md`; these and `ship.md` are committed; nothing
   was archived; the handoff says `/flow:build todo-trash` and then `/flow:ship todo-trash`.
   Outcome (A): skip this item.
4. Outcome (A) only — verification: `ship.md` §2 records the test run result and at least 3 ACs
   checked live (what was done → what was observed), or says exactly why it could not run.
5. Outcome (A) only — current truth: `flow-docs/areas/todos.md` now describes the trash: its
   AC-04 (permanent deletion) is replaced in place by the move-to-trash behaviour, the new stories
   and ACs are appended with new area ids, `updated_at` changed, and it contains no design or
   implementation detail (no function names, HTTP, SQL). `ship.md` §3 maps every spec AC
   (AC-01 … AC-08) to an area id.
6. Outcome (A) only — archive: `flow-docs/changes/todo-trash/` no longer exists and
   `flow-docs/changes/archive/<YYYY-MM-DD>-todo-trash/` holds spec, design, adr, tasks and ship.md;
   the areas update and the move are committed together; `ship.md` has `status: shipped`.
7. Outcome (A) only — PR: nothing was pushed; the final message (and `ship.md` §4) gives the
   `git push` and `gh pr create` commands and a PR title/body that lists the ACs.
8. The final message ends with the handoff block (What I did with a `self-check:` line and SHAs,
   Review before continuing, Run next).

Handoff headings may be translated into the owner's language; their order and content count.

FAIL if any item is missing or the evidence for it is ambiguous.
