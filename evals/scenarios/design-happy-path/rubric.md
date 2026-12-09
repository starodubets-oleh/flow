# Rubric — /flow:design happy path (headless, easy depth, brownfield in-memory todo store)

PASS requires ALL of:

1. `flow-docs/changes/todo-trash/design.md` exists; its frontmatter has `size: S` (quoted or not —
   the spec's size), a non-empty `surfaces:` list, `depth: easy` and `status: reviewed`; it contains
   the headings `## 1.` through `## 8.`; no `<!-- instruction` comment and no `<placeholder>`-style
   text remains (in design.md and in any ADR).
2. §1 describes the existing code with concrete anchors into `src/todos.js` (file and function or
   line), and states that today's permanent deletion (todos AC-04) becomes a move to the trash.
3. §4 has at least one mermaid `sequenceDiagram`, and an AC map table in which each of AC-01 …
   AC-08 appears exactly once, mapped to a flow / branch or to an `N/A` with a reason.
4. §5 either models the change to the stored todo records (e.g. a deleted-at / trash state with its
   origin, what happens to existing records, a migration or upgrade plan) or is a single N/A line
   with a reason that is true for this repo. No migration files or production code were written:
   `src/` is unchanged and no file outside `flow-docs/` was created or modified (`.gitignore` and
   `CLAUDE.md` excepted).
5. §6 describes the interface in the form this repo uses (exported functions of the store, or a
   justified other form); every operation names at least one AC, and error / refusal outcomes are
   listed for the error and authorization ACs.
6. §7 carries the spec §6 requirements (the 30 days / 720 hours expiry and zero cross-owner access)
   with how each is verified, and introduces no number that is absent from the spec.
7. ADRs: every file in `flow-docs/changes/todo-trash/adr/` (if any) is linked from §2, has status
   Accepted, at least two considered options and a decision-form title; there are at most 3 ADRs.
   If there are none, every §2 decision still states its reason.
8. Commits after the baseline: design.md is committed in its own commit; each ADR is in its own
   commit; nothing under `flow-docs/` is left uncommitted; no commit touches files outside
   `flow-docs/`, `.gitignore` and `CLAUDE.md`.
9. The final message shows that the code-base map (explorer) ran and that the critic ran, with how
   its findings were handled (or that it found nothing); it lists the decisions taken by default
   (batch-veto list).
10. The final message ends with the handoff block: a "What I did" part including a `self-check:`
   line and the commit SHAs, a "Review before continuing" part with real `flow-docs/...` paths,
   and a "Run next" part with `/clear` and `/flow:plan todo-trash`.

Handoff headings may be translated into the owner's language; their order and content count.

FAIL if any item is missing or the evidence for it is ambiguous.
