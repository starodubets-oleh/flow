# Independent review — critic (design step 5)

`flow:critic` is dispatched fresh, reads `design.md`, the ADRs and the spec from disk, and never
sees the conversation that wrote them. Model per [`../../_shared/agents.md`](../../_shared/agents.md).
One agent: the spec's ambiguity hunt already ran; here the risk is drift between the spec, the
sections and the ADRs.

## Prompt for critic

```
Artifact: technical design — flow-docs/changes/<slug>/design.md and every file in
flow-docs/changes/<slug>/adr/ (Read them from disk).
Upstream to Read yourself: flow-docs/changes/<slug>/spec.md (the source of truth for WHAT),
flow-docs/glossary.md (if present), flow-docs/areas/<area>.md for each area in the spec's `areas:`
that exists, <explorer map file if saved, or "none">, <paths the owner pointed at>.
Contract to check against: <absolute path = this skill's base directory + /references/derivation.md>.
Edits-log:
<the edits-log lines, or "empty">
Owner corrections not in any file:
<bullets, or "none">
F1 for this artifact: a §4–§7 detail contradicting a §2 decision or an ADR; a design element that
contradicts a spec AC or a current-truth AC without a spec «Changes current behaviour» line.
F2: blocks, flows, operations or surfaces beyond what the spec's stories need, unless §8 has a
«Decision override: scope beyond spec» line for exactly that.
F5 floors: every spec §5 AC appears in the §4 AC map; every §4 participant is a §3 block; every §5
field and index has an origin / query; every §6 operation names a story and ≥1 AC and every §4
error branch has an error line in §6; every spec §6 number appears verbatim in §7 and every §6.1
abuse case has a row; every ADR is linked from §2, has status Accepted and ≥2 real options; every
§8 open question has owner + due.
F6 for this artifact: a number in §7 that is not in spec §6; a strawman ADR option (ruled out by an
existing constraint in §1); a §1 constraint contradicted later without an override note.
```

## Resolving the findings

Same procedure as the spec's review ([`../../spec/references/review.md`](../../spec/references/review.md),
«Resolving the findings»), with these differences:

- **Fix now** patches the design section or the ADR on disk. If the fix changes a §2 decision, update
  its ADR (or run the ADR gate if none exists) — never leave §2 and the ADR disagreeing.
- **Keep as is (override)** goes to §8 as «Decision override: <headline> — rationale: <reason>».
- A finding that is really a **spec problem** (a missing or contradictory AC) is not fixed in the
  design: it becomes a §8 open question owned by the owner, due «before /flow:plan», and the handoff
  suggests `/flow:spec <slug>` → «Rework sections».
