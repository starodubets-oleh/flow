# Artifacts — where documents live, how they are written, checked, committed and handed off

> Reference-only (not a skill). Every flow command that writes a document follows this file.
> The core idea: **state lives on disk, not in the conversation.** Each command re-reads its
> inputs from disk, so the owner can `/clear` between commands and the next one starts clean.

## 1. Layout — current truth + changes in flight

All flow documents live in `flow-docs/` at the project root, committed to git (history, rollback,
and worktrees for parallel work all depend on it).

```
flow-docs/
  glossary.md                   canonical roles + domain terms (whole project)
  architecture-map.md           map of the existing code — /flow:survey
  idea-brief.md                 /flow:interview (optional input to spec)
  areas/<area>.md               CURRENT TRUTH: the stories + acceptance criteria in force today
                                for one product area (checkout, auth, reminders…)
  changes/<slug>/               a CHANGE IN FLIGHT: one feature, rework or fix
    spec.md                     /flow:spec
    …                           later commands add their files here (design, tasks…)
  changes/archive/<YYYY-MM-DD>-<slug>/   shipped changes, kept for history
```

**Lifecycle.** A change is specified, designed and built inside `changes/<slug>/`. On
`/flow:ship` its accepted stories and ACs are merged into the `areas/` it touches (frontmatter
`areas:` of its spec) and the folder moves to `changes/archive/`. So `areas/` always describes the
system as it is now, and each command reads only one change plus the 1–2 areas it touches — a
small, current context instead of a pile of old specs.

**Reading rule.** Read `areas/<area>.md` for the areas a change touches — never all of them, and
never the archive unless the owner points at it. If `areas/` does not exist yet, the project has no
merged truth yet; carry on.

`<slug>` is a kebab-case name for the change, chosen once and reused by every command. `/flow:spec`
proposes it from the idea when none is given. A later command run without a slug offers the
changes in flight (folders in `changes/`, archive excluded) as options in its opening question —
the most recently updated one recommended; none in flight → point to `/flow:spec`. A slug that
matches no folder in `changes/` (a typo, an archived change) is treated the same way: say it was not
found and offer the changes in flight — never silently substitute the closest name. Reworking
an area later is a **new** change (`changes/<new-slug>/`) that starts from the area's current truth.

**Project pointer.** Ordinary sessions (not flow commands) must also know that `areas/` is the
current truth. A command that writes into `flow-docs/` ensures the root `CLAUDE.md` mentions
`flow-docs/`; if it does not, append this block as is (create the file if there is none). It is an
instruction for Claude, so it stays in English like the skills:

```md
## flow-docs

Product docs live in `flow-docs/` (flow plugin):
- `flow-docs/areas/<area>.md` — how each product area behaves today (stories + acceptance
  criteria). Read the area before changing its behaviour; never contradict it silently.
- `flow-docs/changes/<slug>/` — changes in progress; `changes/archive/` — shipped history, read
  only when asked.
- `flow-docs/glossary.md` — canonical roles and terms.
```

Never edit or move the owner's other `CLAUDE.md` content. If the write is refused, say so in the
handoff and print the block for the owner to paste.

## 2. Write as you go

- **Bootstrap** the artifact from its template at the first write point (frontmatter stamped,
  sections still placeholders). From then on the file on disk *is* the artifact.
- **Write each resolved unit immediately** — a section, an AC, an open question — right after it is
  resolved. A dropped item is removed on disk too. Never hold the document in memory until the end:
  a lost session must keep everything already decided.
- **Readers read the disk.** Clean-context agents and the self-check read the file, not a paste.

## 3. Language

Document prose is written in `artifact_language` from the settings file ([`settings.md`](./settings.md)),
default `ru`. **Structure stays English**: section headings exactly as in the template, frontmatter
keys and values, ids (`US-01`, `AC-03`), Given/When/Then keywords, file names, code identifiers.
Editing an existing document: its current language wins over the setting — never retro-translate.

## 4. Self-check (before any commit)

1. Re-read the artifact **from disk**.
2. Run the command's **named checklist** — structural, cheap items only (a grep, a count, a
   file-exists test), with a fixed count so the result is `N/N`.
3. Fix and re-run, **at most 2 cycles**.
4. Anything still failing is **told to the owner** with what was tried — never committed silently.
5. Report one line in the handoff: `self-check: 7/7 pass` or `self-check: 6/7 — <item> unresolved`.

A clean-context critic is judgment, not a checklist — the checklist covers only what is mechanically
verifiable. A failed self-check means **zero commits**; the files stay on disk for inspection.

## 5. Commit — one commit per document, at the end of the command

Order is fixed: **self-check passes → commits → handoff.**

```bash
git status --porcelain -- <paths>     # empty → nothing changed, skip
git add -- <paths>
git commit -m "<command>: <slug> <doc>" -- <paths>
```

- One commit per document the command created or changed (e.g. `spec: checkout-v2 spec.md`,
  `spec: glossary.md`). Repo-level documents drop the slug.
  Exception: two files that are one model rendered twice (`tasks.json` + `tasks.md`) share one commit.
- Only your own paths: **never** `git add -A` / `git add .`, `--no-verify`, `--amend`, force.
  `git commit -- <paths>` keeps the owner's unrelated staged work out.
- The `.gitignore` patch from the settings procedure and the `CLAUDE.md` pointer (§1) ride in the
  command's first commit.
- **Do not commit** (say why in the handoff, and print the commands instead) when: not a git repo ·
  a merge/rebase/cherry-pick is in progress · `auto_commit: false` · a pre-commit hook failed (show its
  output; never bypass it) · the same file is partially staged by the owner (warn first).

## 6. Handoff — the last thing every command prints

```md
## ✅ <command> — <slug>

**What I did**
- <1–3 bullets: what was produced or changed; depth used; key numbers>
- self-check: N/N pass
- committed `<sha>` <message>        ← one line per commit, or why it was skipped

**Review before continuing**
- `flow-docs/changes/<slug>/<file>` — <what exactly to look at>

**Run next**
1. `/clear` — the next command re-reads everything from disk
2. then:
   ```
   /flow:<next> <slug>
   ```
```

Rules: always print it, once, as the final output, after the commits. Keep the three parts in this
order; their headings may be in the owner's language. Name real paths. If the next
command is not built yet, still name it and say «(not built yet)». Never end on a bare «Next: X».
