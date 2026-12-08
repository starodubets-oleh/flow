# Decisions — surfaces, conventions and the ADR gate (design)

## 1. Surfaces — decided once

`surfaces:` in the frontmatter names what this change ships as: `backend-service`, `web-frontend`,
`mobile-app`, `cli`, `worker`, `library`. Infer it from the repo (explorer map, package manifest,
entry points) and the spec, propose it in the opening question, and write it to the frontmatter.
**Offer only surfaces the repo already has or the spec explicitly asks for** — never a menu of
everything that could be built. If the owner names a new one anyway, that is a scope change (§5).
Later commands read it and never re-derive it. It decides the form of §6 (HTTP operations, CLI
commands, module exports, events) and which task layers `/flow:plan` may emit. More than one
surface is always a fork and usually an ADR.

## 2. Conventions — detect and follow

The repo's existing conventions (error handling, ids, validation, logging, test style, migration
tool and naming, folder layout) come from the explorer map, `flow-docs/architecture-map.md` and the
project's `CLAUDE.md`. Follow them; they are **obvious** decisions and go into the batch-veto list
as «keep the repo's convention for X». Deviating from a convention is a **fork** and needs a reason.
Greenfield (no convention to follow) → each foundational choice (stack, layout, persistence) is a
fork; say that `/flow:survey` (not built yet) will own this later.

## 3. Fork or obvious (design-specific)

Per [`../../_shared/dialogue.md`](../../_shared/dialogue.md) §1. In design, forks are typically:
storage shape, sync vs. async, where a rule is enforced, data retention / deletion strategy,
identifier strategy, contract shape that callers will depend on, anything with two real options and
a different cost. Obvious: following a repo convention, copying a spec number, an index that a flow
already requires, naming.

## 4. The ADR gate

Run it on every **accepted fork** (never on obvious decisions). Three tests:

1. **Hard to reverse** — choosing differently in three months would cost ≥3 days of rework
   (storage shape, sync/async coupling, id strategy, auth model, retention). A library swap, a config
   value or a name is not.
2. **Crosses modules** — the decision fixes a contract seen by ≥2 modules or callers (an event
   schema, an error format, a field others read).
3. **Real alternative** — a reader in six months will ask «why not X?» and X is genuinely viable
   (not ruled out by an existing constraint).

**2 or 3 of 3 → write an ADR. 1 of 3 → ask «Record as ADR / Keep inline» (inside the fork's
question, not a new one). 0 → inline in §2 only.** Expected volume: XS/S 0–2, M 2–5, L/XL 4–10.
More than that usually means ADRs are being written for obvious decisions.

**Writing an ADR.** File `adr/NNNN-<decision-kebab>.md` (NNNN = existing files + 1, 4 digits) from
[`../templates/adr.md`](../templates/adr.md). The title is the decision, not the topic
(`0002-keep-deleted-tasks-for-30-days`, not `0002-deletion`). Status is `Accepted` — the owner just
accepted it. Considered options = the options of the question that produced it. Link it from the §2
decision line. Write it to disk the moment the fork resolves.

## 5. Scope — the spec's stories are the boundary

The design delivers exactly the spec's stories and ACs. It decides HOW, never WHAT.

- **Never recommend** a capability, screen, endpoint or surface the spec's stories do not need —
  not even as a «useful extra». A fork whose options differ in scope gets the within-spec option as
  the recommended one.
- **Scope change detected** — the owner picks a new surface, or delivering the stories in the chosen
  form needs capabilities the spec lacks (a UI that must first create items, a login to know who the
  owner is, a server where there is none), or the design clearly outgrows the spec's `size` → stop
  and ask one fork:
  - **«Update the spec first» (Recommended)** — write nothing more; the handoff points to
    `/flow:spec <slug>` → «Rework sections» (new stories, ACs, size), then `/flow:design` again.
  - **«Stay within the spec»** — drop the extra surface / capability and continue.
  - **«Proceed anyway»** — continue, and record in §8 «Decision override: scope beyond spec —
    <what> — rationale: <owner's reason>» plus a high-severity risk that the spec does not cover it.
