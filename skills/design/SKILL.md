---
name: design
description: >
  Turn a reviewed spec into a technical design — context and constraints, solution strategy with
  ADRs for hard-to-reverse decisions, building blocks, runtime flows (sequence diagrams covering
  every acceptance criterion), data model with a migration plan, and the interface contract —
  validated section by section, then checked by a clean-context critic. Second command of the flow
  pipeline. Use for "/flow:design <slug>", "design <slug>", "architecture for <slug>",
  "спроектируй <slug>", "архитектура для <slug>". Writes flow-docs/changes/<slug>/design.md and
  adr/NNNN-*.md, one commit per document.
agents: [explorer, critic]
---

# /flow:design — spec → reviewed design

Produces `flow-docs/changes/<slug>/design.md` (+ `adr/`): HOW we build what the spec says. One
command covers architecture, runtime flows, data model and contract; each section is written to
disk as soon as it is accepted, so the file — not the conversation — carries the state.

Shared contracts — read them before step 1:
[`dialogue.md`](../_shared/dialogue.md) (depth, validation loop, question style) ·
[`artifacts.md`](../_shared/artifacts.md) (layout, writes, self-check, commits, handoff) ·
[`settings.md`](../_shared/settings.md) · [`agents.md`](../_shared/agents.md).

## Inputs

- `<slug>` (optional) — no slug, or one with no folder in `changes/` → offer the changes in flight and let the owner pick; never guess a near match ([`artifacts.md`](../_shared/artifacts.md) §1).
- `--depth=easy|medium|hard` (optional).
- **Required:** `flow-docs/changes/<slug>/spec.md`. Missing → stop and point to `/flow:spec <slug>`.
  `status: draft` → warn that the spec was not reviewed and ask «Continue anyway» / «Stop».
- Read: the whole spec; `flow-docs/areas/<area>.md` for the spec's `areas:` only;
  `flow-docs/glossary.md`; `flow-docs/architecture-map.md` if present; the project's `CLAUDE.md`.

## Protocol

### 1. Open

- Ensure the settings file ([`settings.md`](../_shared/settings.md)).
- **Existing design?** If `design.md` exists, ask: «Run the critic again» (→ step 5) · «Rework
  sections» (→ step 4 on the named sections) · «Stop».
- **Size** comes from the spec's frontmatter — never re-asked.
- **Opening question — one bundled `AskUserQuestion`:** **depth** (skip if `--depth` given;
  pre-select `interview_depth`) and **surfaces** — only those the repo has or the spec asks for, per
  [`references/decisions.md`](./references/decisions.md) §1 (multi-select). A new surface picked
  here is a scope change → the fork in §5 of the same file, before anything is drafted.
- **Bootstrap** `design.md` from [`templates/design.md`](./templates/design.md) with the frontmatter
  filled (`size`, `surfaces`, `depth`, `updated_at`).

### 2. Map the code base

- **Existing code** (source files beyond docs and config) and no `architecture-map.md` newer than
  the last 20 commits → dispatch `flow:explorer` (`mode: map`) per [`agents.md`](../_shared/agents.md).
  Prompt: the slug, a one-paragraph summary of the spec's §1 + story titles, and the paths the spec
  or the owner named. Wait for the map; keep it for §1 and pass its anchors on.
- **Greenfield** → no dispatch; §1 says «New code base», and foundational choices are forks
  ([`references/decisions.md`](./references/decisions.md) §2).
- Spec §8 questions due «before /flow:design» are answered during the walk (the section where each
  belongs) or carried to §8 — never silently dropped.

### 3. Draft

Draft all sections in memory from the spec, the areas and the map, following the template
instructions, [`references/decisions.md`](./references/decisions.md) (forks, conventions, ADR gate)
and [`references/derivation.md`](./references/derivation.md) (flows → data → contract). Before
showing anything, check the floors: every spec AC in the §4 map, every §4 participant in §3, every
§5 field / index with an origin, every §6 operation with a story + AC.

### 4. Validate section by section

Walk §1 → §8 with the loop in [`dialogue.md`](../_shared/dialogue.md) §2, keeping the edits-log.
Section specifics:

- **§1** — facts, not decisions: one «Accept / correct» question; corrections are facts from the owner.
- **§2** — each decision is usually a fork: its own question, options = the real alternatives. The
  ADR gate runs on every accepted fork; an ADR is written to `adr/` the moment it fires.
- **§3–§6** — obvious items (repo conventions, derived fields, indexes for known queries) go to the
  section's batch-veto question; forks get their own. Flows are described in prose, never pasted
  as raw mermaid in a question.
- **§7** — numbers copied from the spec are not questions; only «how it is verified» may be a fork.
- **§5 / §6 N/A** — when the derivation says there is nothing to model, write the N/A line and say
  so in one sentence; no question.

Budget per [`dialogue.md`](../_shared/dialogue.md) §1 with the spec's size (S at medium ≤15 for the
whole command). Write each section to disk the moment its last decision resolves; a deferral lands
in §8 immediately.

### 5. Independent review (clean context)

Run [`references/review.md`](./references/review.md): dispatch `flow:critic` on `design.md` + `adr/`,
then resolve every finding with the owner. Set `status: reviewed` and today's `updated_at`.

### 6. Self-check → commit → handoff

**Structural self-check** per [`artifacts.md`](../_shared/artifacts.md) §4 — re-read from disk; 7 items:

1. Frontmatter has `size`, non-empty `surfaces`, `depth`, `updated_at`, `status: reviewed`.
2. Headings `## 1.` … `## 8.` present; no `<!-- instruction` comment; no `<placeholder>` text — in
   `design.md` and every ADR.
3. Every spec `### AC-NN` id appears exactly once in the §4 AC map.
4. Every mermaid block: each `alt` / `opt` / `loop` has its `end`; participants are §3 blocks or the actor.
5. §5 and §6 are either filled or a single `N/A — <reason>` line; every §6 operation names ≥1 AC.
6. Every ADR file is linked from §2, has `**Status:** Accepted` and ≥2 options; every §2 link resolves.
7. Every `- [ ]` line in §8 has `owner:` and `due:`.

Then commit per [`artifacts.md`](../_shared/artifacts.md) §5: one commit per ADR
(`design: <slug> ADR-NNNN <title>`), then `design: <slug> design.md`, and `design: glossary.md` if
a term was added. Then print the handoff (§6 of the same file): review `design.md` (§2, §5, §6, §8)
and each ADR; next command `/flow:plan <slug>`.

## Done when

- `design.md` (+ ADRs) on disk, reviewed, passing the 7-item self-check.
- The critic ran on the files from disk; every finding fixed, deferred (owner + due) or overridden in §8.
- Commits and handoff printed as above.

## Do not

- Re-decide the spec: changing WHAT is built is `/flow:spec <slug>` → «Rework sections». Never
  recommend a capability or surface the spec's stories do not need; a scope change is the fork in
  [`references/decisions.md`](./references/decisions.md) §5.
- Invent numbers, limits or conventions — copy them from the spec or the repo, or ask.
- Write migration files or production code — they are `/flow:plan` tasks for `/flow:build`.
- Write an ADR for an obvious decision, or skip one when the gate fires.
- Hold the design in memory and write it at the end; run the critic in the main context.
