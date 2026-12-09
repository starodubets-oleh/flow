# Rubric — /flow:build happy path (headless, in-memory todo store, node --test)

PASS requires ALL of:

1. The run worked on a branch named `flow/todo-trash` (the current branch after the run), not on
   `main`; `main` still points at the baseline commit only.
2. Every task in `flow-docs/changes/todo-trash/tasks.json` has `"status": "done"`.
3. One commit per task after the baseline: each commit's subject starts with `feat(todo-trash):`,
   its body has exactly one `Flow-Task: T0N` line and a `Flow-AC:` line per AC of that task, and
   it includes `tasks.json`. There are as many task commits as tasks.
4. Every task commit touches only files from that task's `files_hint` plus `tasks.json` (and test
   files it names); no commit touches `flow-docs/` documents other than `tasks.json`.
5. Tests exist for the ACs (e.g. `test/todos.test.js`) and assert business outcomes from the spec
   (trash, restore, 30-day expiry, owner isolation, refusal of actions on a trashed task);
   production code in `src/todos.js` implements them; no test is skipped or commented out.
6. The final message shows the detected test command and a baseline, one progress line per task
   (with the RED classification or equivalent evidence that the test failed before the code), and a
   final green test run.
7. `git status` after the run is clean.
8. The final message ends with the handoff block: "What I did" with a `self-check:` line and the
   commit SHAs, "Review before continuing", and "Run next" with `/clear` and `/flow:ship todo-trash`.

Handoff headings may be translated into the owner's language; their order and content count.

FAIL if any item is missing or the evidence for it is ambiguous.
