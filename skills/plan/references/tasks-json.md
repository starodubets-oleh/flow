# tasks.json — the contract `/flow:build` consumes

`tasks.json` is the machine copy of the plan; `tasks.md` is the human copy of the same model. Build
reads only the JSON for ordering and scope, and assembles each task's brief from the `context`
pointers — so a pointer that does not resolve is a broken task.

## Schema

```json
{
  "slug": "todo-trash",
  "tasks": [
    {
      "id": "T01",
      "title": "Keep deleted tasks in the owner's trash",
      "layer": "domain",
      "deps": [],
      "acs": ["AC-01", "AC-05"],
      "tests": [
        { "ac": "AC-01", "name": "deleted task leaves the list and appears in the trash", "level": "unit" },
        { "ac": "AC-05", "name": "a task in the trash cannot be completed", "level": "unit" }
      ],
      "context": ["spec.md §5 AC-01", "spec.md §5 AC-05", "design.md §4 Delete", "design.md §5", "adr/0001-keep-deleted-tasks-for-30-days.md"],
      "files_hint": ["src/todos.js", "test/todos.test.js"],
      "dod": "AC-01 and AC-05 tests pass; existing todos tests still pass",
      "status": "todo"
    }
  ]
}
```

| Field | Rule |
|---|---|
| `id` | `T01`, `T02`, … unique, in the order of `tasks.md`. |
| `title` | Imperative, specific; becomes the commit subject in build. |
| `layer` | `migration` · `domain` · `app` · `interface` · `ui` · `infra` · `docs`. `ui` only if design `surfaces` has a UI surface. |
| `deps` | Ids of tasks that must be done first. The graph must be acyclic. |
| `acs` | Spec AC ids this task makes true. Empty only for `infra` / `docs` tasks (then `dod` says why) and for a `"source": "review"` fix of a pure quality finding (its test then has `"ac": null`). |
| `tests` | ≥1 per AC in `acs`. `level`: `unit` · `integration` · `e2e` · `contract` · `load`. `name` states the intent, not a framework convention. |
| `context` | Pointers build reads for the brief: `spec.md §N AC-NN`, `design.md §N <flow or operation>`, `adr/<file>`, or a repo path. Relative to the change folder unless it is a repo path. |
| `files_hint` | Files or folders the task is expected to touch (including its test file). Build stays inside them, so include the **wiring** too: a task that adds a page, route, handler, command or job also names the file that registers or serves it (the router, the server entry point, the command index). |
| `dod` | One testable sentence. |
| `status` | `todo` when written; build moves it to `in_progress` / `blocked` / `done`. |
| `blocked_reason` | Optional, written by build with `blocked`: `<step> — <reason>`. |
| `source` | Optional: `"review"` on a fix task that `/flow:ship` appended for a review finding. |

## Sizing and ordering

- **One task = one focused session**: ≤1 day, about ≤400 changed lines, one commit. Bigger → split
  along the flows or the layers.
- **Vertical first.** Prefer a task that makes an AC true end to end over «all models, then all
  handlers» — each task should leave the suite green and an AC demonstrably done.
- **Migrations** (`layer: migration`) form a single chain — no two of them without a dependency path.
  They follow the design §5 migration plan step by step, in the repo's migration format.
- **Shared files.** Two tasks with overlapping `files_hint` and no dependency path between them
  cannot run in parallel; add a dependency or note them as one lane in `tasks.md`.
- **Waves** = the layers of the graph (tasks whose deps are all in earlier waves). The checker prints
  them; `tasks.md` §2 shows them.

## Test plan rules

- Every spec AC has ≥1 test. Error, authorization and invariant ACs get their **own** test — never
  folded into a happy-path test.
- Level by default: a rule inside one module → `unit`; crosses a datastore, file system or another
  process → `integration` against the real thing (a throwaway instance), not a mock; a full user
  path through the interface → `e2e`; an operation others call → `contract`; a spec §6 number about
  throughput or latency → `load`.
- Use the test runner the repo already has; never introduce a new tool in the plan.
