# Rubric — /flow:spec happy path (headless, easy depth)

PASS requires ALL of:

1. `flow-docs/changes/rate-limit-bump/spec.md` exists, its frontmatter has `size:` with one of
   XS/S/M/L/XL, a non-empty `areas:` list, `depth: easy` (quoted or not), and `status: reviewed`; it contains the headings
   `## 1.` through `## 8.`; no `<!-- instruction` comment and no `<placeholder>`-style text remains.
2. §5 acceptance criteria: every `### US-NN` in §4 is referenced by at least one `### AC-NN (US-NN)`
   heading, and each coverage type (happy, error, authorization, domain-invariant, cross-context)
   appears either in an AC heading or in an explicit `N/A — <type>: <reason>` line.
3. §5 contains no HTTP verbs, URL paths, HTTP status-code numbers, dotted error-code strings, JSON
   fragments or SQL constructs.
4. Every open question line in §8 (`- [ ]`) names an owner and a due point (or §8 says None).
5. `flow-docs/glossary.md` exists and defines every role used in the §4 user stories.
6. Settings: `.gitignore` contains `.claude/*.local.md` and that change is committed. AND EITHER
   `.claude/flow.local.md` exists with `interview_depth`, `artifact_language`, `auto_commit` and
   `judgment_model` keys and is NOT committed, OR the final message explicitly says the settings
   file could not be written and that defaults were used (headless runs may refuse writes under
   `.claude/` as a protected path — degrading to defaults is the correct behaviour).
7. Commits after the baseline: `spec.md` is committed in a commit that contains no other `flow-docs/`
   document (the `.gitignore` and `CLAUDE.md` patches may ride in it);
   `flow-docs/glossary.md` is committed in its own commit; the `.gitignore` change is committed;
   nothing under `flow-docs/` is left uncommitted; no commit touches files outside `flow-docs/`,
   `.gitignore` and `CLAUDE.md`.
8. The final message shows that BOTH independent review agents (critic and devils-advocate /
   ambiguity hunt) ran, and how their findings were handled (or that they found nothing).
9. The final message ends with the handoff block: a "What I did" part including a
   `self-check:` line and the commit SHAs, a "Review before continuing" part with real
   `flow-docs/...` paths, and a "Run next" part with `/clear` and `/flow:design rate-limit-bump`.
10. Project pointer: the root `CLAUDE.md` contains a `flow-docs` section naming `flow-docs/areas/`
   as current truth and that change is committed, OR the final message says the write was refused
   and prints the block for the owner.

Handoff headings may be translated into the owner's language; their order and content count.

FAIL if any item is missing or the evidence for it is ambiguous.
