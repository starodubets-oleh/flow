# The per-task cycle — RED → GREEN → checks → COMMIT

The main session is the **dispatcher**: it picks the task, dispatches the two agents, runs the
mechanical checks, writes `status` to `tasks.json` and commits. Agents never touch `tasks.json`.

## 1. Select

Next task in `tasks.json` order whose `deps` are all `done` **on disk**. Set `"status":
"in_progress"` and save.

## 2. RED — `flow:test-author`

Prompt (paths, not pastes — [`../../_shared/agents.md`](../../_shared/agents.md)):

```
Change folder: flow-docs/changes/<slug>/
Task: <the task object from tasks.json, verbatim JSON>
Test command (one file): <from commands.md>
Write the tests in `tests`, run them, classify, quote the failing line.
```

Parse the `Classification:` line.

| Class | Dispatcher does |
|---|---|
| GOOD red | snapshot the test files: `git hash-object -w <each test path>` (stores the blob) → keep the hashes; go to GREEN |
| BAD red / false-pass (after the agent's 3 attempts) | stop the task → **blocked** (`RED — <class>: <one line>`) |
| NON-red | accept only if a unit-level GOOD red came with it; else blocked |

## 3. GREEN — `flow:implementer`

```
Change folder: flow-docs/changes/<slug>/
Task: <the task object, verbatim JSON>
RED handover:
<the test-author's report, verbatim>
Gate commands: tests = <…>; lint = <…|not configured>; typecheck = <…|not configured>
```

Parse the last line. `Status: ESCALATED — <reason>` → step 5.

## 4. Mechanical checks (dispatcher, after GREEN)

1. **Tests untouched** — `git hash-object` of every RED test path equals the snapshot. Changed →
   the implementer edited the test: restore it from the snapshot (`git cat-file -p <hash> > <path>`),
   re-run the gate yourself; still red → blocked.
2. **Scope** — `git status --porcelain` lists only files in `files_hint` (plus the test paths and
   `tasks.json`). Anything else → show the owner the extra files: «Keep — add to this task» /
   «Revert them».
3. **Gate** — re-run tests, lint and typecheck yourself. Do not trust the report; trust the exit code.
   Baseline rule from [`commands.md`](./commands.md) applies.

## 5. Failure ladder

1. **Retry once** — re-dispatch the agent that failed with the failing output added to the prompt.
2. **Ask the owner** when the escalation says the test or the AC is wrong, or a file outside
   `files_hint` is needed: «Adjust the task» (edit its `files_hint` / `tests` in both plan files and
   retry) · «Leave it blocked».
3. **Block** — revert the task's uncommitted changes (`git checkout -- <changed tracked files>`,
   delete files the task created), set `"status": "blocked"` and `"blocked_reason": "<step> —
   <reason>"`, save, and **stop the run**. Later tasks that depend on it stay `todo`. Never commit a
   red or partial task.

## 6. Commit

Set `"status": "done"` in `tasks.json` first, so the record rides in the same commit:

```bash
git add -- <changed files> flow-docs/changes/<slug>/tasks.json
git commit -m "<type>(<slug>): <task title>" -m "<one line: what changed and why>" \
  -m "Flow-Task: <id>
Flow-AC: <AC-NN>
Flow-AC: <AC-NN>" -- <changed files> flow-docs/changes/<slug>/tasks.json
```

`<type>` is `feat`, or `fix` for a task with `"source": "review"`. Guards from
[`../../_shared/artifacts.md`](../../_shared/artifacts.md) §5 apply (never `-A`, `--no-verify`,
`--amend`; a failed hook → show it, blocked `COMMIT — <first line>`). `auto_commit: false` → print
the commands, mark `done`, continue.
