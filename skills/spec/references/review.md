# Independent review — critic + ambiguity hunt (spec step 6)

The ambiguity hunt is part of `spec`, not a separate stage, **but keeps a clean context**: both agents
are dispatched fresh, read `spec.md` from disk, and never see the conversation that wrote it.

| Agent | Question it answers | Mode |
|---|---|---|
| `flow:critic` | Does the spec still hang together after the owner's edits? (drift, silent edits, broken floors, leaks) | — |
| `flow:devils-advocate` | Where would two competent engineers build different things from this spec? | `mode: ambiguity` |

Dispatch both **in one message** (parallel), model per [`../../_shared/agents.md`](../../_shared/agents.md).

## Prompt for critic

```
Artifact: product spec — flow-docs/changes/<slug>/spec.md (Read it from disk).
Upstream to Read yourself: flow-docs/glossary.md (if present), flow-docs/idea-brief.md (if it was used),
flow-docs/areas/<area>.md for each area in the spec's `areas:` that exists (current truth),
<any paths the owner pointed at>.
Current-truth check (part of F1): an AC that contradicts an AC already in force in a touched area,
without a matching «Changes current behaviour: <area> AC-NN» line in §1 ¶4, is drift.
Contract to check against: <absolute path = this skill's base directory + /references/acceptance-criteria.md>.
Edits-log:
<the edits-log lines, or "empty">
Owner corrections not in any file:
<bullets, or "none">
Committed approach (§1 ¶3) as accepted by the owner: "<text>"
F5 floors for this artifact: every retained US has ≥1 AC; each coverage type has an AC or a true
N/A line; every §6 row has a numeric target + measurement; every §8 item has owner + due.
F6 for this artifact: forbidden implementation tokens in §5 (list every hit) and implementation
technology *choices* in §1–§3. Competitor/market product names and existing constraints of the
repo are allowed there — do not flag them.
```

## Prompt for devils-advocate

```
mode: ambiguity
Spec to Read: flow-docs/changes/<slug>/spec.md
Glossary to Read (if present): flow-docs/glossary.md — a term defined there is not an ambiguity.
Current truth to Read (if present): flow-docs/areas/<area>.md for the spec's `areas:` — behaviour
already defined there is context, not ambiguity in this spec.
Business-language ACs without HTTP/SQL detail are correct by contract, not ambiguous.
Depth: <easy → only forks that change behaviour | medium → balanced | hard → every fork>.
```

## Resolving the findings

1. **Merge and dedupe** (same §ref + same problem = one finding). Order: conflicts > drift/silent
   edits > under-specified AC > unmeasured NFR > undefined term > missing actor > scope creep > the rest.
2. **Empty on both sides** (`NO_CONTESTED_DECISIONS` + `NO_AMBIGUITIES`) → say so and go to the self-check.
3. **Per finding, one question** (style per [`../../_shared/dialogue.md`](../../_shared/dialogue.md)):
   - **Fix now** — the proposed tightening, or the owner dictates it; patch the native section on disk immediately.
   - **Defer** — a §8 line with owner + due.
   - **Keep as is (override)** — for a critic finding, add «Decision override: <headline> — rationale:
     <reason>» to §1 ¶4 so later stages see it was deliberate.
   - **Not a problem** — false positive, nothing written.
   **Volume per depth** ([`../../_shared/dialogue.md`](../../_shared/dialogue.md) §1): at easy and
   medium, a finding with one obvious fix is applied right away and listed in **one** batch-veto
   question for the whole review (the owner can veto any line); only forks — two or more reasonable
   fixes that change behaviour or scope — get their own question. At hard, every finding is asked.
   **No finding is left dangling** at any depth.
4. A new domain term defined while resolving → add it to `flow-docs/glossary.md` now.
5. Fixes must keep the §5 contract — never tighten an AC by adding a status code or an endpoint.
6. Re-check both §5 floors after the last fix. Do **not** re-dispatch the agents for a second round —
   one independent pass per run; a further pass is `/flow:spec <slug>` again.
