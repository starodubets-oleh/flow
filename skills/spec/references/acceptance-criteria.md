# Acceptance criteria — the §5 contract

An AC describes a **business-observable outcome from the actor's point of view**, in
Given / When / Then. It says WHAT the actor can observe, never HOW the system encodes it — the
technical mapping belongs to `/flow:design`.

## Two floors (checked at draft time and after every §5 resolution)

1. **Use-case floor** — every *retained* §4 user story has ≥1 AC. If a Drop/Defer leaves a retained
   story without an AC, draft a replacement and ask about it. (Dropping the whole story is a
   legitimate de-scope and does not trigger this.)
2. **Coverage floor** — each of the five types below has ≥1 AC, **or** an explicit line
   `N/A — <coverage type>: <reason>` when the type genuinely cannot occur in this feature (e.g.
   no permissions exist; a single bounded context). The N/A reason must be true of the spec — the
   critic checks it. Deferred ACs do not count toward either floor.

Both floors hold at every depth. Depth changes how many ACs you *ask about*, not how many exist.

## Five coverage types

| Type | Shape |
|---|---|
| **happy** | actor does the main flow → the system records the outcome and confirms it |
| **error** | actor gives invalid input → the system blocks it and says what must be different |
| **authorization** | actor lacks the right (other tenant, other role, not the owner) → the system denies or hides existence; say which and why in business terms |
| **domain-invariant** | the action would break a named rule → the system blocks it and names the rule in plain words |
| **cross-context** | the action depends on state owned elsewhere (another module, team or system) → the system enforces that rule |

**One AC = one observable behaviour.** If a Then needs «; if …» or «also …» to state a second rule
(a concurrency variant, an edge case, a different actor), that rule is its own AC. Ids run
`AC-01`, `AC-02`, … in order with no gaps and no letter suffixes (`AC-06b` is wrong); renumber
after an insert or a drop.

## Forbidden in §5 (zero tolerance)

| Forbidden | Examples | Where it belongs |
|---|---|---|
| HTTP verbs | GET, POST, PUT, PATCH, DELETE | design |
| URL paths | `/orders`, `/api/v1/items/{id}` | design |
| status codes | 200, 201, 400, 401, 403, 404, 409, 422, 500 | design |
| error-code strings | `order.not_owner`, `validation.too_long` | design |
| JSON / payload fragments | `{title, description}`, `{status: "draft"}` | design |
| SQL / storage constructs | UNIQUE, FK, INSERT/SELECT/UPDATE, constraint names, driver/ORM errors | design |

Allowed: glossary roles, glossary domain objects, invariant names as plain phrases («a course
needs at least one lesson»).

**Mechanical scan** (part of the self-check) — run over the §5 section only, from disk:

```bash
awk '/^## 5\./{f=1;next} /^## 6\./{f=0} f' flow-docs/changes/<slug>/spec.md \
  | grep -nE '\b(GET|POST|PUT|PATCH|DELETE)\b|(^|[[:space:]`(])/[a-z][a-z0-9_/{}-]*|\b(HTTP|[Ss]tatus|[Cc]ode|returns|responds|статус|код ответа|код ошибки|возвращает)[^0-9]{0,12}[1-5][0-9][0-9]\b|\b[1-5]xx\b|\b[a-z_]+\.[a-z_]+\b|\{[^}]*:[^}]*\}|\b(UNIQUE|FOREIGN KEY|INSERT INTO|SELECT .* FROM|UPDATE .* SET)\b'
```

No output = pass. Each hit is rewritten into business form, or the detail is moved to an open
question for `/flow:design`. Status codes are matched only next to words like HTTP / status /
returns / код ответа, so business numbers («не длиннее 500 символов») do not trigger it. A hit
that is still a false positive is noted in the handoff, not silently ignored.

## §1–§3 hygiene

No **implementation technology choices** (datastore, broker, framework, library, cloud service
we would build *with*) in Context, Goals, Non-goals — choosing them is `/flow:design`'s job.

Allowed, and not a leak:
- **Market products and competitors** named by the research («Taskwarrior and Remind already do
  X; our gap is Y») — §1 ¶3 is supposed to cite them.
- **Existing technical constraints** from the architecture map, the brief or the repo, phrased as
  constraints («must run inside the existing billing service», «the project is Node.js»), not chosen.
