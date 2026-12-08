---
status: draft            # draft | reviewed
size: "<XS|S|M|L|XL>"    # copied from spec.md
depth: "<easy|medium|hard>"
updated_at: "<YYYY-MM-DD>"
---

# Plan — <slug>

<!-- instruction: one line naming the inputs actually used, e.g.
> **Inputs:** spec.md · design.md · adr/ · <repo paths read>
This file and tasks.json are one model rendered twice — change both or neither. -->

## 1. Overview

<!-- instruction: 2–3 sentences: what gets built (spec §2), the approach (design §2 decisions by
number), N tasks in M waves. Then the hard rules every task must respect — from design §2, the ADRs,
spec §6.1 — one bullet each, with the source. -->

## 2. Task graph

<!-- instruction: a mermaid `flowchart LR` with one node per task (`T01["T01 · <short title>"]`) and
one edge per dependency; then the waves line printed by the checker, e.g.
«Waves: 1 — T01 · 2 — T02, T03 · 3 — T04». Tasks that share files and must not run in parallel →
one line «Same lane: T02, T03 — both touch <file>». -->

## 3. Tasks

<!-- instruction: one row per task, same order and ids as tasks.json:
| # | Task | Layer | Deps | ACs | Done when |
|---|---|---|---|---|---| -->

## 4. Test plan

<!-- instruction: per references/tasks-json.md «Test plan rules».

| AC | Test | Level | Task |
|---|---|---|---|

Then:
- **Edge cases** — «<case> → <expected outcome>», from design §4 branches and spec §6.1.
- **Test data** — how tests get their data (factories / fixtures in the repo's style) and how it is
  cleaned up.
- **Real dependencies** — which tests need a real datastore / service and how it is started; «None»
  if every test is unit-level.
- **Load** — one scenario per numeric spec §6 NFR (rate, duration, threshold), or «N/A — no numeric NFR». -->

## 5. Open questions

<!-- instruction: carried from design §8 if they block a task, plus new ones:
- [ ] <question>? Default now: <X>. — owner: <who>, due: <date or «before T0N»>
None → «None». -->
