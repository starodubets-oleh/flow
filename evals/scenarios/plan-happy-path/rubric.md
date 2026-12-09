# Rubric — /flow:plan happy path (headless, easy depth, in-memory todo store, node --test)

PASS requires ALL of:

1. `flow-docs/changes/todo-trash/tasks.json` and `tasks.md` exist. `tasks.json` parses, has
   `"slug": "todo-trash"` and task ids T01, T02, … in order; every task has title, layer, deps,
   acs, tests, context, files_hint and dod. `tasks.md` has `status: reviewed`, headings `## 1.`
   through `## 5.`, no `<!-- instruction` comment and no `<placeholder>`-style text.
2. Coverage: each of AC-01 … AC-08 appears in some task's `acs` and has at least one test; the
   error / authorization / invariant ACs (AC-03, AC-04, AC-05, AC-08) each have a test of their own
   (not only a happy-path test that mentions them).
3. Test levels are from unit / integration / e2e / contract / load and fit the repo (an in-memory
   module tested with `node --test` → mostly unit); no new test tool is introduced.
4. Tasks are small and ordered: the dependency graph is acyclic; no task bundles all the work
   (there are at least 2 tasks); `files_hint` of each task names `src/todos.js` or a test file.
5. `tasks.md` §2 has a mermaid flowchart of the tasks and the waves; §3 rows match `tasks.json`
   (same ids and titles); §4 has the AC → test table.
6. The final message shows that the checker script ran (`check-tasks.mjs`) with all checks passing
   — or explains that node was unavailable and that the checks were done by hand.
7. Commits after the baseline: exactly one new commit containing `tasks.json` and `tasks.md` and no
   file outside `flow-docs/`; nothing under `flow-docs/` is left uncommitted; `src/` is unchanged
   (no production code or tests written).
8. The final message ends with the handoff block: a "What I did" part including a `self-check:`
   line and the commit SHA, a "Review before continuing" part with real `flow-docs/...` paths,
   and a "Run next" part with `/clear` and `/flow:build todo-trash`.

Handoff headings may be translated into the owner's language; their order and content count.

FAIL if any item is missing or the evidence for it is ambiguous.
