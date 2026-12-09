---
name: plan
description: >
  Break a reviewed spec + design into small, ordered, testable tasks — a dependency graph of
  one-session tasks, each tied to acceptance criteria, with a test (name + level) for every
  criterion — and write it twice: tasks.json for /flow:build and tasks.md for people. A script
  checks the graph and the coverage. Third command of the flow pipeline. Use for "/flow:plan <slug>",
  "plan <slug>", "break <slug> into tasks", "test plan for <slug>", "разбей на задачи <slug>",
  "план задач", "тест-план". Writes flow-docs/changes/<slug>/tasks.json + tasks.md in one commit.
agents: []
---

# /flow:plan — design → tasks + test plan

Produces `flow-docs/changes/<slug>/tasks.json` and `tasks.md`: WHAT ORDER we build in and HOW we
know each piece works. Mostly derivation, so it asks little: the owner checks the cut and the test
levels, not every line.

Shared contracts — read them before step 1:
[`dialogue.md`](../_shared/dialogue.md) (depth, validation loop, question style) ·
[`artifacts.md`](../_shared/artifacts.md) (layout, writes, self-check, commits, handoff) ·
[`settings.md`](../_shared/settings.md).

## Inputs

- `<slug>` (optional) — no slug, or one with no folder in `changes/` → offer the changes in flight and let the owner pick; never guess a near match ([`artifacts.md`](../_shared/artifacts.md) §1).
- `--depth=easy|medium|hard` (optional).
- **Required:** `spec.md` and `design.md` in `flow-docs/changes/<slug>/`. Missing → stop and point to
  `/flow:spec` or `/flow:design`. A file with `status: draft` → warn and ask «Continue anyway» / «Stop».
- Read: spec §4–§6.1 and §8; the whole design; every ADR; the repo files named in design §1 / §3
  (to learn the test runner, test locations and the migration format — read, do not scan broadly).

## Protocol

### 1. Open

- Ensure the settings file ([`settings.md`](../_shared/settings.md)).
- **Existing plan?** If `tasks.json` exists, ask: «Re-check it» (→ step 5) · «Re-plan from scratch»
  · «Stop». Never re-plan over tasks that build already marked `done` without saying so.
- **Depth** — one question unless `--depth` given (pre-select `interview_depth`). Size comes from the spec.
- **Bootstrap** `tasks.md` from [`templates/tasks.md`](./templates/tasks.md) with the frontmatter filled.

### 2. Cut the tasks

Per [`references/tasks-json.md`](./references/tasks-json.md): derive tasks from design §4 flows,
§5 migration plan and §6 operations — vertical slices that make ACs true, each one session. Every
migration step is its own `migration` task in one chain. Every design §8 / spec §8 question that
blocks a task becomes that task's dependency on an answer (tasks.md §5), not a guess.

### 3. Test plan

For every spec AC pick the test(s): intent-based name + level by the default rules in
[`references/tasks-json.md`](./references/tasks-json.md); attach each test to the task that makes
its AC true. Collect edge cases from design §4 `alt` branches and spec §6.1 abuse cases. Load tests
only for numeric spec §6 NFRs.

### 4. Validate with the owner

Write `tasks.json` and `tasks.md` to disk first, then walk with the loop in
[`dialogue.md`](../_shared/dialogue.md) §2:

- **The cut** (tasks.md §2 + §3) — one question: «Accept» / «Change tasks …». Forks get their own
  question: a task that could reasonably be split or merged differently, or an order that trades
  risk for speed (e.g. «migration first vs. behind a flag»).
- **The test plan** (§4) — one question: «Accept» / «Change levels …». A level that is a fork (e.g.
  e2e vs. integration for a cross-module AC, which changes cost) gets its own question.

Budget per [`dialogue.md`](../_shared/dialogue.md) §1 with the spec's size; a plan usually needs 2–5
questions. After every change, update **both** files.

### 5. Self-check → commit → handoff

**Self-check** per [`artifacts.md`](../_shared/artifacts.md) §4. First the script — it checks ids,
required fields, the DAG, AC coverage, tests per AC, serial migrations and `tasks.md` ids:

```bash
node <this skill's base directory>/scripts/check-tasks.mjs flow-docs/changes/<slug>
```

No `node` → do the same checks by reading the files and say so in the handoff. Then 3 items by eye:

1. `tasks.md` §3 rows match `tasks.json` (ids, titles, deps, ACs) and §2 shows the waves the script printed.
2. Every `context` pointer resolves (the section / flow / operation / file exists); every task's
   `files_hint` names its test file.
3. No `<!-- instruction` comment or `<placeholder>` text left; every `- [ ]` line has `owner:` and `due:`.

Set `status: reviewed` and `updated_at`. Report `self-check: script 7/7 + 3/3`. Commit both files in
**one** commit — they are one model ([`artifacts.md`](../_shared/artifacts.md) §5):
`plan: <slug> tasks.json + tasks.md`. Then print the handoff (§6 of the same file): review `tasks.md`
§2–§4; next command `/flow:build <slug>` (not built yet).

## Done when

- `tasks.json` and `tasks.md` on disk, in sync, `status: reviewed`.
- The script passes (or its checks were done by hand and said so) and the 3 items pass.
- One commit and the handoff printed.

## Do not

- Re-decide the design: a task that needs a different design is a §5 open question and a pointer to
  `/flow:design <slug>` → «Rework sections».
- Write production code, tests or migration files — that is `/flow:build`.
- Fold an error / authorization / invariant AC into a happy-path test.
- Invent a test tool the repo does not use.
