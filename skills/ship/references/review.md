# Review — clean-context reviewer and resolving its findings (ship step 2)

## Range

- `base` = `git merge-base HEAD <default branch>` (default = the remote's HEAD branch, else `main`,
  else `master`). Recorded in `ship.md` frontmatter on the first round.
- **First round:** `<base>..HEAD`. **Later rounds** (ship run again after fix tasks): the reviewer
  gets the previous round's findings and the range `<reviewed_to>..HEAD` for new commits, plus the
  full range for context.

## Dispatch

One `flow:reviewer`, model per [`../../_shared/agents.md`](../../_shared/agents.md) (`judgment_model`):

```
Change folder: flow-docs/changes/<slug>/ — Read spec.md, design.md, adr/, tasks.json yourself.
Diff range: <base>..HEAD   (new since last review: <reviewed_to>..HEAD | first review)
Previous findings: <ship.md §1 last round, or "none">
Test command: <tests command> (you may run it; read-only otherwise).
Review every spec AC, not only the Flow-AC trailers.
```

`REVIEW_BLOCKED` → fix the input, re-dispatch once, else report the gap and stop.

## Resolving findings

Write the round into `ship.md` §1 first, then resolve. Style per
[`../../_shared/dialogue.md`](../../_shared/dialogue.md); depth from the opening question.

- **Stage 1 — blocks shipping.** One question per finding:
  - **Fix (Recommended)** — append a fix task (below); shipping stops after this step.
  - **De-scope** — the AC is not delivered on purpose: needs a spec change, so stop and point to
    `/flow:spec <slug>` → «Rework sections». Never ship with the AC still in the spec.
  - **Not an issue** — the reviewer is wrong; one-line reason into `ship.md`.
- **Stage 2.** At easy / medium all stage-2 findings go into **one** batch question with a default per
  line; at hard, one each. **Follow-up** = listed in the PR body, not fixed now. The default is
  **follow-up**; it is **fix** only when the finding is a security hole, loses or corrupts data, or
  crashes the running system — say which in the line. Every stage-2 fix adds a build round, so keep
  them for what must not ship.

**Fix task.** Appended to `tasks.json` with the next id (`T0N`), `"source": "review"`,
`"status": "todo"`, `deps` = the task that owns the code, `acs` = the AC (or `[]` for a pure quality
fix, with `layer` as the code's — and that test then has `"ac": null`; never borrow an unrelated AC
to satisfy the checker), one test that reproduces the finding, `context` = the finding line
in `ship.md` + the AC, `files_hint` from the cited files + their test file. Add its row to
`tasks.md` §3 and §4. **Edit, do not rewrite:** insert the new task objects before the closing `]` of
`tasks` with the Edit tool, matching the file's existing formatting, so the diff shows only the new
tasks (never load-and-dump the JSON). Run the plan checker
(`node ../plan/scripts/check-tasks.mjs flow-docs/changes/<slug>`).

**Any fix task added** → set `ship.md` `reviewed_to` = HEAD, commit `ship.md`, `tasks.json`,
`tasks.md` (`ship: <slug> review round <n>`), and stop with the handoff: `/flow:build <slug>`, then
`/flow:ship <slug>` again. No fix task → continue to verification.

**Round cap.** On the third round, if stage-1 findings remain, do not append more tasks silently —
ask the owner whether the plan or the design needs rework instead.
