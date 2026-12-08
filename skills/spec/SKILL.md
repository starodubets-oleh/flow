---
name: spec
description: >
  Turn a feature idea into a reviewed spec.md — discovery interview, depth-gated ideation,
  section-by-section validation of user stories / acceptance criteria / NFRs / metrics, then an
  independent clean-context review (coherence critic + ambiguity hunt) whose findings are fixed or
  deferred with the owner. First command of the flow pipeline. Use for "/flow:spec <slug>",
  "spec for <slug>", "write the spec", "напиши спеку", "опиши требования", "зафиксируй идею".
  Writes flow-docs/changes/<slug>/spec.md (+ flow-docs/glossary.md terms), one commit per document.
agents: [researcher, strategist, analyst, devils-advocate, critic]
---

# /flow:spec — idea → reviewed spec

Produces `flow-docs/changes/<slug>/spec.md`: WHAT we build and WHY, with testable acceptance criteria.
Specify and clarify are one stage; the ambiguity hunt still runs in a clean context (step 6).

Shared contracts — read them before step 1:
[`dialogue.md`](../_shared/dialogue.md) (depth, validation loop, question style) ·
[`artifacts.md`](../_shared/artifacts.md) (layout, writes, self-check, commits, handoff) ·
[`settings.md`](../_shared/settings.md) · [`agents.md`](../_shared/agents.md).

## Inputs

- `<slug>` or the idea (optional) — a single kebab-case word is the slug; any other text is the
  raw idea. No slug → it is proposed in step 1.
- `--depth=easy|medium|hard` (optional).
- Read if present: `flow-docs/glossary.md` (canonical roles + terms), `flow-docs/architecture-map.md`
  (constraints for §1/§3 — never AC content), `flow-docs/idea-brief.md` (reuse, see step 2), and
  `flow-docs/areas/<area>.md` for **only** the areas this change touches (current truth — see
  [`artifacts.md`](../_shared/artifacts.md) §1).

## Protocol

### 1. Open

- Ensure the settings file ([`settings.md`](../_shared/settings.md)).
- **No slug given?** If there is no idea either, ask for it first in one plain line («Опишите идею в
  1–3 предложениях») and wait. Then propose the slug in the opening question below.
- **Existing spec?** Once the slug is known, if `flow-docs/changes/<slug>/spec.md` exists, ask: «Run the independent review again»
  (→ skip to step 6) · «Rework sections» (→ step 5 on the sections the owner names) · «Stop».
- **Opening question — one bundled `AskUserQuestion`:**
  - **slug** (only if none was given) — a short kebab-case name from the idea (2–4 English words,
    e.g. `todo-trash`) as the recommended option, plus 1–2 alternatives; «Other» lets the owner type
    their own. Never propose a name already used in `flow-docs/changes/` or its archive;
  - **depth** (skip if `--depth` given) — pre-select `interview_depth`;
  - **size** — propose a class from what you know, with a one-line reason; the owner confirms:

    | Size | Signals |
    |---|---|
    | XS | 1 PR, ≤1 day, no new module/API/migration |
    | S | a few PRs, ~1 week, at most one of: new module / API / migration |
    | M | 1–2 sprints, new module, API or migration |
    | L | cross-module, breaking changes possible |
    | XL | new subsystem — should go through `/flow:roadmap` first |

  Size scales how much the spec contains (XS: a few stories, N/A lines allowed); depth scales how
  much you ask. Neither weakens the floors.
- **Bootstrap** `flow-docs/changes/<slug>/spec.md` from [`templates/spec.md`](./templates/spec.md) with
  frontmatter filled (`size`, `depth`, `updated_at`), and ensure the `CLAUDE.md` project pointer
  ([`artifacts.md`](../_shared/artifacts.md) §1).

### 2. Discover

- **Brief reuse.** If `flow-docs/idea-brief.md` covers this feature, reuse its accepted problem, users,
  scope, constraints and decisions — do not re-ask them. A brief whose recommendation is not «go»
  (needs evidence / reframe / stop) is not approval: surface the blocker first. A recommendation the
  owner never accepted is still a proposal.
- **Otherwise interview.** Raw idea in 1–3 sentences (reuse the owner's words if already given),
  then the gaps across: problem · who is affected · success criterion · constraints · why now.
  Volume per depth: easy — only what cannot be inferred; medium — 3–5 questions; hard — every angle.
- **Areas.** Decide which product areas the change touches: list the names in `flow-docs/areas/`,
  pick existing ones or propose a new kebab-case name (usually obvious → batch-veto list). Write them
  to the `areas:` frontmatter and read those area files now. Where the change **alters behaviour that
  an area already defines**, say so in §1 ¶4 (`Changes current behaviour: <area> AC-NN — <what
  changes>`) — never contradict current truth silently.
- **Extra sources.** Ask once (multi-select) whether to read a reference module, project docs, or
  nothing. Read only the specific paths named — no broad scans.

### 3. Ground the approach

Run [`references/ideation.md`](./references/ideation.md) at the chosen depth. Write the accepted
approach into §1 ¶3.

### 4. Draft

Draft §1–§3 and write them to disk. Draft §4–§8 per the template instructions and
[`references/acceptance-criteria.md`](./references/acceptance-criteria.md); check both §5 floors and
the forbidden list *before* showing anything.

**Glossary in flow.** Every role or domain term that is new or used in a new sense goes into
`flow-docs/glossary.md` right away (create it with a `# Glossary` heading if absent; one line per term:
`**<term>** — <definition>. Not: <what it is not>.`). Roles in §4 use glossary terms verbatim.

### 5. Validate section by section

Walk §4 → §5 → §6 → §7 with the loop in [`dialogue.md`](../_shared/dialogue.md) §2, keeping the
edits-log. Section specifics:

- **§4 story** — Accept / Edit / Defer / Drop.
- **§5 AC** — the four actions plus **«Add an AC»** (owner dictates; you phrase it in business form).
  After every §5 resolution re-check both floors; a broken floor → draft a replacement and ask about it.
- **§6 NFR** — an adjective is never acceptable: a number + measurement, or Defer.
- **§7 metric** — baseline TBD needs an inline measurement plan, or Defer.

At easy/medium, one question per section plus one per fork; keep within the question budget
([`dialogue.md`](../_shared/dialogue.md) §1 — for S at medium ≤15 for the whole command). Write each section to disk
the moment its last decision resolves; a deferral lands in §8 immediately.

### 6. Independent review (clean context)

Run [`references/review.md`](./references/review.md): dispatch `flow:critic` and
`flow:devils-advocate` (`mode: ambiguity`) in parallel, then resolve every finding with the owner.
Set `status: reviewed` and today's `updated_at` when done.

### 7. Self-check → commit → handoff

**Structural self-check** per [`artifacts.md`](../_shared/artifacts.md) §4 — re-read `spec.md` from
disk; 7 items:

1. Frontmatter has `size` ∈ {XS,S,M,L,XL}, non-empty `areas`, `depth`, `updated_at`, `status: reviewed`.
2. Headings `## 1.` … `## 8.` all present; no `<!-- instruction` comment left; no `<placeholder>` text.
3. Every `### US-NN` id is referenced by ≥1 `### AC-NN (US-NN)`; AC ids run 01, 02, … with no gaps or suffixes.
4. Each of the five coverage types appears in an AC heading or an `N/A — <type>:` line.
5. The forbidden-token scan from `acceptance-criteria.md` prints nothing.
6. Every `- [ ]` line in §8 has `owner:` and `due:`.
7. Every §4 role appears in `flow-docs/glossary.md`.

Then commit per [`artifacts.md`](../_shared/artifacts.md) §5: `spec: <slug> spec.md`, and
`spec: glossary.md` if it changed (the `.gitignore` and `CLAUDE.md` patches ride in the first commit). Then print the
handoff (§6 of the same file): review `spec.md` (§1 ¶3, §5, §8) and `flow-docs/glossary.md`; next
command `/flow:design <slug>`.

## Done when

- `spec.md` is on disk, reviewed, and passes the 7-item self-check.
- Both independent agents ran on the file from disk and every finding is fixed, deferred
  (owner + due) or overridden with a rationale in §1 ¶4.
- Commits and handoff printed as above.

## Do not

- Invent the owner's answers, competitors, numbers or metrics — defer with an owner instead.
- Choose implementation technologies in §1–§3 or put implementation details in §5 — that is
  `/flow:design`. Naming competitors and existing constraints is fine.
- Hold the spec in memory and write it at the end.
- Skip step 6 or run it in the main context — independence is the point.
- Re-walk a written section to «polish» it — drift is the critic's job.
