# Merging a change into current truth — `areas/` + archive

After ship, `flow-docs/areas/<area>.md` must describe the system **as it now behaves**, and the
change folder becomes history. Areas hold behaviour only (stories + ACs in business language — the
same contract as spec §5); no design, no tasks.

## Area file format

Keep the format of an existing area file. A new area file (or one with no stories yet) uses:

```md
---
area: <area>
updated_at: <YYYY-MM-DD>
---

# Area: <area> — <one-line description>

Current truth: how <area> behaves today.

## Stories

### US-01: <title>
**As a** <role> **I want** <action> **so that** <benefit>.

## Acceptance criteria

### AC-01 (US-01) — <coverage type>
**Given** … **When** … **Then** …

## Invariants

- <rule in plain words>
```

Ids are **area-wide** and never reused: a new story gets the next free `US-NN` of that area, a new
AC the next free `AC-NN`.

## Merge rules — per area in the spec's `areas:`

1. **Changed behaviour.** For each spec §1 ¶4 «Changes current behaviour: <area> AC-NN — …», the
   spec AC that defines the new behaviour **replaces the text** of the area's AC-NN in place (the id
   stays). If it now belongs to a different story, keep the id and fix its `(US-NN)`.
2. **New stories** of the spec that belong to this area → appended with new `US-NN` ids.
3. **New ACs** → appended with new `AC-NN` ids, each under the right `(US-NN)` (the area id of its
   story after step 2). Keep the spec's Given / When / Then wording; translate only the ids.
4. **Invariants** — a domain-invariant AC that states a standing rule also updates the Invariants
   list (replace a contradicted line; add a new one).
5. **Several areas** — a spec story goes to the area whose behaviour it describes; an AC goes with
   its story. Each goes to exactly one area.
6. **Nothing else** moves: NFRs, metrics, open questions, design stay in the archive.
7. Set `updated_at` to today.

Write the **id mapping** (`spec AC-03 → todos AC-09`, `spec AC-04 → todos AC-04 (replaced)`) into
`ship.md` §3, so a reader of the archive can find each AC in current truth.

## Archive

```bash
git mv flow-docs/changes/<slug> flow-docs/changes/archive/<YYYY-MM-DD>-<slug>
```

The date is the ship date. Everything moves: spec, design, ADRs, tasks, `ship.md`. Nothing in the
archive is edited afterwards, except `ship.md` §4 and its `status`, which ship completes after the PR.
