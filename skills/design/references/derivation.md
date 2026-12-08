# Derivation — flows, data model, contract (design §4–§6)

The three sections are **derived**, in this order, each from the one before it plus the spec:
flows from the spec's stories and ACs, the data model from the flows, the contract from the data
model and the flows. Nothing appears in a later section without an origin in an earlier one.

## 1. Runtime flows (§4)

- **Which flows.** Group the spec's ACs by user action: usually one flow per story, sometimes one
  per main action. Every AC maps to a flow, an `alt` branch of a flow, or `N/A — <reason>` (e.g. a
  pure invariant enforced on input with no multi-step runtime). The AC map table is the coverage floor.
- **Participants** are the §3 blocks, named exactly as in §3 (plus the actor role from the
  glossary). A participant that is not in §3 means §3 is incomplete — fix §3 first.
- **Shape.** Happy path first, then one `alt` per error / authorization / invariant AC. Messages are
  verb-first business actions («restore task»), not code. Mark every write with
  `Note over <block>: persists <entity>` — §5 uses these notes.
- **Async** (job, queue, timer, webhook): first handler step checks idempotency; say what happens
  on retry and on final failure.
- **Validation.** If `mmdc` is installed, validate each diagram with it. Otherwise check by eye:
  every `alt` / `opt` / `loop` closed by `end`, every participant declared before use.
- **Asking.** Describe each flow in prose (never paste raw mermaid as the question). At easy /
  medium all flows go in **one** section question; a flow with two genuinely different designs is a
  fork.

## 2. Data model (§5)

- **When.** Only if the stored records change — wherever the system of record lives (database,
  files, or an in-memory store that holds the records): a new entity, field, constraint, index or
  retention rule. Caches and per-request state are §3, not §5.
- **Fields.** Every new or changed field has an origin: an AC, a flow note or a spec §6 / §6.1
  rule. Types and limits come from the spec (e.g. «1–200 characters» → that limit, not a guess).
- **Indexes.** One per query a flow actually runs, named with the query. Foreign keys follow the
  repo's convention. No index «just in case».
- **Existing data.** Say what happens to rows that exist today — especially when the spec changes
  current behaviour.
- **Migration plan.** Steps in order. A breaking change (new required field, rename, removal) is
  split into expand → backfill → contract steps. Each step is reversible or says why not. The
  migration files themselves are a `/flow:plan` task written by `/flow:build` in the repo's own
  migration format — design never writes them.

## 3. Interface contract (§6)

- **Form follows `surfaces`**: HTTP operations (method, path, status codes, error codes in the
  repo's format), CLI commands, exported module functions, or events (name with version, payload,
  delivery guarantee). A UI consumes a contract; it does not author one.
- **Derived, not invented.** Every input / output field traces to a §5 field or an existing one;
  limits are copied from §5. Every operation traces to a story and ≥1 AC. Every §4 error branch has
  an error line. An AC with no operation and no `N/A` in the §4 map is a gap — fix §4 or §6.
- **Conflicts.** If the spec, §5 and an existing contract disagree on a limit, take the stricter
  value and name the conflict in §8.
- **Compatibility.** Changing an existing operation that callers already use is a fork: additive
  (new optional field, new operation) vs. breaking (needs a version or a migration path).
