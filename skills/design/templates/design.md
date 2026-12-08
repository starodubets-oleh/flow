---
status: draft            # draft | reviewed
size: "<XS|S|M|L|XL>"    # copied from spec.md — not re-decided here
surfaces: [<surface>]    # backend-service | web-frontend | mobile-app | cli | worker | library
depth: "<easy|medium|hard>"
updated_at: "<YYYY-MM-DD>"
---

# Design — <slug>

<!-- instruction: one line naming the inputs actually used, e.g.
> **Inputs:** spec.md · flow-docs/areas/<area>.md · flow-docs/glossary.md · explorer map · <paths the owner pointed at>
Name only what was read. -->

## 1. Context and constraints

<!-- instruction: what the change lands in. 2–4 short blocks:
- **Today** — brownfield: the modules / files this change touches and how they work now, with
  `path:line` anchors from the explorer map; greenfield: «New code base — no existing structure».
- **Constraints** — stack, versions, conventions the repo already follows (errors, ids, tests,
  migrations), regulatory or org rules. Facts, not choices.
- **External systems** — what this change talks to outside the repo, or «None».
- **Current behaviour that changes** — one line per spec §1 ¶4 «Changes current behaviour» bullet and
  what happens to data / callers that rely on the old behaviour. None → omit this block. -->

## 2. Solution strategy

<!-- instruction: 2–5 numbered decisions that shape everything below. Each:
**D<n>. <decision in imperative form>** — why (tie to a spec goal, NFR or constraint); rejected
alternative in one clause. → [ADR-NNNN](adr/NNNN-<title>.md) when the ADR gate fired.
No decision without a reason; no reason that is not in spec/§1. -->

## 3. Building blocks

<!-- instruction: the components this change adds or touches. Table:
| Block | New / changed | Responsibility | Where (path) |
Then 1–3 sentences on how they connect (calls, events, ownership of data). A mermaid `flowchart`
only for M+ or when there are ≥4 blocks. -->

## 4. Runtime flows

<!-- instruction: per references/derivation.md §1. One `### <flow name>` per flow, each a mermaid
`sequenceDiagram` with participants from §3, happy path + one `alt` branch per error /
authorization / invariant AC. Then the AC map:

| AC | Flow / branch |
|---|---|
| AC-01 | <flow> — happy path |
| AC-05 | N/A — <why it has no runtime flow> |

Every spec §5 AC appears exactly once in this table. -->

## 5. Data model

<!-- instruction: per references/derivation.md §2. Nothing persisted changes → one line
«N/A — <reason>» and stop. Otherwise:
- **Entities** — per changed/new entity a table | Field | Type | Constraints | Origin (AC / flow) |.
- **Indexes** — | Index | Fields | Query it serves (flow) |. No index without a query.
- **Existing data** — what happens to rows that exist today.
- **Migration plan** — ordered steps (expand → backfill → contract for breaking changes), each
  reversible or marked irreversible with the reason. The migration files are written by
  /flow:build, not here. -->

## 6. Interface contract

<!-- instruction: per references/derivation.md §3, in the form the surface uses (HTTP operations,
CLI commands, module exports, events). No external or module-level interface change → «N/A — <reason>».
Per operation:

### <operation name>
- **Shape:** <method + path | command + flags | exported signature | event name + version>
- **Input:** fields with type and limits (copied from §5 / spec)
- **Output:** fields on success
- **Errors:** one line per §4 error branch — <condition> → <response>
- **Stories / ACs:** US-NN · AC-NN, AC-NN

HTTP verbs, paths, status codes and error codes belong HERE (they were forbidden in the spec). -->

## 7. Quality and security

<!-- instruction: one row per spec §6 NFR, numbers copied VERBATIM; one row per §6.1 abuse case.
| Requirement (spec ref) | How the design meets it | How it is verified |
Spec §6 is N/A → say so in one line. Never invent a number the spec does not have. -->

## 8. Risks and open questions

<!-- instruction:
| Risk | Severity (high/med/low) | Mitigation | Owner |
Then open questions, one per line:
- [ ] <question>? Default now: <X>. — owner: <who>, due: <date or «before /flow:<command>»>
Spec §8 items due «before /flow:design» are either resolved in §1–§7 (say where) or carried here.
None → «None». -->
