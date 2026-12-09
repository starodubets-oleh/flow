---
name: build
description: >
  Implement a planned change with test-driven development, task by task from tasks.json: a
  test-author subagent writes the failing test first, an implementer subagent makes it pass and runs
  the gate, the dispatcher checks that tests were not weakened and edits stayed in scope, then
  commits one task at a time on a flow/<slug> branch. Sequential; resumable. Fourth command of the
  flow pipeline. Use for "/flow:build <slug>", "build <slug>", "implement <slug>", "TDD <slug>",
  "реализуй <slug>", "напиши код по задачам".
agents: [test-author, implementer]
---

# /flow:build — tasks → tested code

Turns `flow-docs/changes/<slug>/tasks.json` into commits: one task, one failing test first, one
green commit. The main session only dispatches, checks and commits; the two agents write code in
clean contexts, so a long build does not fill this conversation.

Shared contracts — read them before step 1:
[`dialogue.md`](../_shared/dialogue.md) · [`artifacts.md`](../_shared/artifacts.md) ·
[`settings.md`](../_shared/settings.md) · [`agents.md`](../_shared/agents.md).

## Inputs

- `<slug>` (optional) — no slug, or one with no folder in `changes/` → offer the changes in flight and let the owner pick; never guess a near match ([`artifacts.md`](../_shared/artifacts.md) §1).
- **Required:** `flow-docs/changes/<slug>/tasks.json` (+ `tasks.md`, `spec.md`, `design.md`).
  Missing → stop and point to `/flow:plan <slug>`.
- Re-check the plan first: `node <plan skill base>/scripts/check-tasks.mjs flow-docs/changes/<slug>`
  (the plan skill sits next to this one: `../plan/scripts/`). A failure → stop; the plan is broken.

## Protocol

### 1. Open

- Ensure the settings file ([`settings.md`](../_shared/settings.md)).
- **Resume.** `done` tasks are skipped. `in_progress` → reset to `todo` (that work was never
  committed; say which). `blocked` → ask per task: «Retry» · «Leave blocked (stop before it)».
- **Branch.** On the default branch (`main` / `master` / the remote's HEAD) → `git switch -c
  flow/<slug>` (or `git switch flow/<slug>` if it exists) before any commit. On another branch →
  stay there and name it in the banner.
- **Dirty tree.** Uncommitted changes in any file a pending task's `files_hint` names → stop and ask
  «Commit or stash them first» · «Continue — they become part of the task». Unrelated dirty files
  are left alone (commits are path-scoped).
- **Commands + baseline** per [`references/commands.md`](./references/commands.md).
- **Banner** — print before any code is written:
  `branch=<…> tasks=<done>/<total> next=<id> tests=<cmd> lint=<cmd|—> typecheck=<cmd|—>
  baseline=<green|N failing> agents=test-author,implementer`.

No depth question: build does not ask about design; it asks only when a check fails.

### 2. Run the tasks

For each task in order, run [`references/cycle.md`](./references/cycle.md): select → RED
(`flow:test-author`) → GREEN (`flow:implementer`) → mechanical checks (tests untouched, scope,
gate re-run) → commit. One line of progress per task:
`T02 ✓ 3 tests · 2 files · <sha>` or `T02 ✗ blocked — <reason>`.

A blocked task **stops the run** (later tasks may depend on it). Tasks with `"source": "review"`
(appended by `/flow:ship`) run the same way.

### 3. Final check

All tasks `done` → run the full gate once more on the final tree and print the result.

### 4. Self-check → handoff

**Self-check** per [`artifacts.md`](../_shared/artifacts.md) §4, 5 items:

1. Every task in `tasks.json` is `done`, or the run stopped at a `blocked` one with a `blocked_reason`.
2. Every `done` task has exactly one commit with its `Flow-Task:` trailer (`git log --grep`).
3. The final gate is green (or matches the baseline's failing set, said so).
4. `git status --porcelain` shows nothing this run created and left uncommitted.
5. Every task passed both mechanical checks (tests untouched, scope) or the owner approved the exception.

**The final message** is the handoff block of [`artifacts.md`](../_shared/artifacts.md) §6 — its three
parts in order, nothing else after it:

- **What I did** — a table, one row per task of this run: `| Task | RED | Tests | Files | Commit |`
  (RED = the classification and the quoted failing line, shortened); the gate result and baseline;
  flaky tests and any check the owner had to approve; `self-check: N/5 pass`.
- **Review before continuing** — `git log --oneline <base>..HEAD` and the test file(s) to read.
- **Run next** — `/clear`, then `/flow:ship <slug>`; or, if blocked, the owner's decision and then
  `/flow:build <slug>` again.

## Done when

- Every task is `done` with its own commit, and the final gate is green; or the run stopped at a
  blocked task with the reason recorded and reported.
- Nothing half-done is committed; the working tree has no leftovers from this run.

## Do not

- Write production code or tests in the main context — the agents do; the dispatcher only checks.
- Accept a GREEN whose test files changed, or edits outside `files_hint`, without the owner.
- Weaken, skip or delete a test to get green; change an AC — that is `/flow:spec`.
- Commit with `-A`, `--no-verify`, `--amend`, or on the default branch.
- Push, open a PR or merge — that is `/flow:ship`.
