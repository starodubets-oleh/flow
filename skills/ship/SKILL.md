---
name: ship
description: >
  Ship a built flow change: a clean-context reviewer checks the diff against every acceptance
  criterion and quality (failures go back to /flow:build as fix tasks), the gate is re-run and key
  criteria are checked live, the change's stories and criteria are merged into
  flow-docs/areas/ (current truth) and the change folder is archived, then — after one
  confirmation — the branch is pushed and a PR opened. Never merges. Last command of the flow
  pipeline. Use for "/flow:ship <slug>", "ship <slug>", "review and open a PR", "отгрузи <slug>",
  "ревью и PR".
agents: [reviewer]
---

# /flow:ship — built change → reviewed PR + updated current truth

Closes a change: proves it does what the spec says, folds it into `flow-docs/areas/`, archives the
change folder, opens the PR. Writes its record to `flow-docs/changes/<slug>/ship.md` as it goes.

Shared contracts — read them before step 1:
[`dialogue.md`](../_shared/dialogue.md) · [`artifacts.md`](../_shared/artifacts.md) ·
[`settings.md`](../_shared/settings.md) · [`agents.md`](../_shared/agents.md).

## Inputs

- `<slug>` (optional) — no slug, or one with no folder in `changes/` → offer the changes in flight and let the owner pick; never guess a near match ([`artifacts.md`](../_shared/artifacts.md) §1).
- `--depth=easy|medium|hard` (optional).
- **Required:** every task in `tasks.json` is `done`. Any `todo` / `blocked` → stop and point to
  `/flow:build <slug>`. On the default branch → stop: ship works from the change's branch.

## Protocol

### 1. Open

- Ensure the settings file ([`settings.md`](../_shared/settings.md)).
- Uncommitted changes in tracked files → stop and ask the owner to commit or stash them first.
- **Opening question** — depth (skip if `--depth` given; pre-select `interview_depth`).
- `ship.md` absent → create it from [`templates/ship.md`](./templates/ship.md) (branch, base,
  `updated_at`). Present → this is a later round; read it.
- Detect the gate commands as `/flow:build` does ([`../build/references/commands.md`](../build/references/commands.md)).

### 2. Review

Run [`references/review.md`](./references/review.md): dispatch `flow:reviewer`, record the round in
`ship.md` §1, resolve every finding. Fix tasks added → commit and stop (handoff: `/flow:build`, then
`/flow:ship` again). Nothing to fix → continue.

### 3. Verify

- Re-run tests, lint and typecheck on HEAD; all must pass.
- **Run it.** Exercise at least 3 of the most important ACs for real — the CLI command, the server
  plus a request, or a short `node -e` / script calling the module — and record «AC-NN: did → saw».
  Cannot run here → say exactly what was not verified. Never write «verified» when only tests ran.
- Write `ship.md` §2. A failure here → stop; it is a build problem, not a ship decision.

### 4. Merge into current truth + archive

Per [`references/area-merge.md`](./references/area-merge.md): update each `flow-docs/areas/<area>.md`,
write the id mapping to `ship.md` §3, then show the owner the area changes in **one** question
(«Accept» / «Change …»). Set `ship.md` `status: ready`, move the folder to
`changes/archive/<date>-<slug>/`, and commit areas + archive together:
`ship: <slug> areas + archive`.

### 5. Pull request

- Fill [`templates/pr-body.md`](./templates/pr-body.md) into a temp file; title = `<spec title>` (≤70
  chars, the owner's language).
- **One question:** show the title and the body's first lines — «Push and open the PR» (Recommended) ·
  «Print the commands only». No `origin` remote or no `gh` (`gh auth status` fails) → print only.
- Yes → `git push -u origin <branch>` (never `--force`), then `gh pr create --base <default>
  --head <branch> --title "<title>" --body-file <file>`; a PR for the branch already exists
  (`gh pr view <branch>`) → `gh pr edit <branch> --body-file <file>` instead.
- Write to `ship.md` §4 the PR title, the **full PR body** (the temp file disappears; the body must
  survive in the repo) and the URL — or, if not pushed, the exact `git push` / `gh pr create`
  commands with `--body-file` pointing at `ship.md`'s copy (tell the owner to save §4's body to a
  file first). Set `status: shipped`, commit `ship: <slug> ship.md`, push it too if the owner said yes.

### 6. Self-check → handoff

**Self-check** per [`artifacts.md`](../_shared/artifacts.md) §4, 6 items:

1. `ship.md` has rounds in §1 with every finding resolved; §2 has the gate results and ≥3 live
   checks or the reason why not.
2. No stage-1 finding is open.
3. Every spec AC appears in `ship.md` §3 mapped to an area id, and that id exists in the area file.
4. `flow-docs/changes/<slug>/` no longer exists; `changes/archive/<date>-<slug>/` does.
5. No `<!-- instruction` comment or `<placeholder>` text in `ship.md` or the touched area files.
6. `git status --porcelain` is clean; nothing was merged into the default branch.

**The final message** is the handoff block of [`artifacts.md`](../_shared/artifacts.md) §6 — its three
parts in order, nothing else after it:

- **What I did** — review rounds and how findings were resolved; gate result and the live checks;
  areas updated with the id mapping; archive path; PR URL or «not pushed»; commit SHAs;
  `self-check: N/6 pass`. Stopped for fix tasks → the tasks added instead of the last four.
- **Review before continuing** — the PR (or the PR title + body from `ship.md` §4 and the commands
  to open it), and `git diff <base>..HEAD -- flow-docs/areas/`.
- **Run next** — merging is the owner's call; after the merge `git switch <default> && git pull`,
  `/clear`, then `/flow:spec <new-slug>`. Stopped for fix tasks → `/clear`, `/flow:build <slug>`,
  then `/flow:ship <slug>`.

## Do not

- Ship with an open stage-1 finding, or fix code here — fixes are tasks for `/flow:build`.
- Claim a live check that was not run.
- Push without the owner's yes, force-push, merge, or close anything.
- Edit the archive after moving it, or put design / tasks into `areas/`.
