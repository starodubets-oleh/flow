# Settings — `.claude/flow.local.md`

> Reference-only (not a skill). The per-project settings file: who creates it, its template,
> how it is read. It is per-developer and gitignored; only the `.gitignore` patch is committed.

## Create when absent (first step of every flow command, after the command's own gate)

1. `.claude/flow.local.md` exists → read it. **Never** overwrite or regenerate it.
2. Absent → write the template below verbatim (frontmatter + body).
3. Ensure `.gitignore` contains `.claude/*.local.md` (create the file if needed; don't duplicate the line).
4. Say one line and move on: «`.claude/flow.local.md` created with defaults — edit it to tune flow».

## Template

```markdown
---
interview_depth: medium   # easy | medium | hard — default depth dial for every command
artifact_language: ru     # language tag for document prose; headings and ids stay English
auto_commit: true         # true | false — false: commands print the git commands instead of running them
judgment_model: opus      # haiku | sonnet | opus | fable | inherit | <model id> — model for critique agents
---

# flow settings

Per-project settings for the flow plugin. Edit values in place; unknown keys are ignored.

- **interview_depth** — how much a command decides itself (easy) vs. asks you (hard). Only
  pre-selects the opening question; `--depth=` on a command overrides it for one run.
- **artifact_language** — the language documents are written in.
- **auto_commit** — whether commands commit the documents they write (one commit per document).
- **judgment_model** — the model for the clean-context critique agents (critic,
  devils-advocate, strategist, analyst). Use `sonnet` if your account has no Opus access.
```

## Reading

A missing key falls back to the template default. Unknown keys are ignored. A malformed file →
warn once, use all defaults, and never rewrite the file while reading it.

New keys are added to this template only when a command actually reads them.
