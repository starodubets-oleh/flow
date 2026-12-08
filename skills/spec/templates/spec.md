---
status: draft            # draft | reviewed
size: "<XS|S|M|L|XL>"
areas: [<area>]          # product areas this change touches → flow-docs/areas/<area>.md
depth: "<easy|medium|hard>"
updated_at: "<YYYY-MM-DD>"
---

# Spec — <slug>

<!-- instruction: one line naming the inputs actually used, e.g.
> **Inputs:** flow-docs/idea-brief.md §2–§5 · flow-docs/glossary.md · flow-docs/architecture-map.md · flow-docs/areas/<area>.md · <paths the owner pointed at>
Name only what was read. -->

## 1. Context

<!-- instruction: 3–4 short paragraphs. WHAT + WHY, never HOW.
¶1 Problem — the concrete problem and for whom.
¶2 Why now — the trigger (incident, deadline, request, strategic shift).
¶3 Approach — the committed approach in 1–2 sentences (from the ideation step, or the obvious direction for XS/S).
¶4 (optional) Traceability — sources quoted; «Changes current behaviour: <area> AC-NN — <what changes>» bullets when this change alters an area's current truth; and «Decision override: <headline> — rationale: <reason>» bullets from the review step.
No implementation choices (datastore / broker / framework / library) — that is /flow:design.
Competitors from research and existing constraints of the repo are fine. -->

## 2. Goals

<!-- instruction: 2–3 outcomes as bullets, each a consequence of the ¶3 approach. Numbers live in §7. -->

## 3. Non-goals

<!-- instruction: 3–4 bullets, each «<what> — <why not now>». Keeps scope honest. -->

## 4. User stories

<!-- instruction: as many as needed to cover every role touched and every §2 goal (XS may have 1–2).
Roles ONLY from flow-docs/glossary.md — no invented generic «user»/«admin». Format:

### US-NN: <3–6 word title>
**As a** <role> **I want** <action> **so that** <observable benefit>. -->

## 5. Acceptance criteria

<!-- instruction: contract in skills/spec/references/acceptance-criteria.md.
Floors: ≥1 AC per retained user story; ≥1 AC of each coverage type (happy, error, authorization,
domain-invariant, cross-context — a type that genuinely cannot occur is written as an explicit
«N/A — <reason>» line instead of an AC). Business-observable only — no HTTP/URL/status code/
error-code string/JSON/SQL. Format:

### AC-NN (US-NN) — <coverage type>
**Given** <business preconditions>
**When** <actor's action>
**Then** <what the actor observes / what the system blocks and explains / what it records> -->

## 6. Non-functional requirements

<!-- instruction: only aspects this feature actually affects. Target is a NUMBER, measurement is a
concrete signal. Unknown number → an open question in §8, never an adjective («fast»).
Nothing affected → one line «N/A — <reason>». -->

| Aspect | Target | Measurement |
|---|---|---|

### 6.1 Security / privacy

<!-- instruction:
- Data classification: public / internal / confidential / regulated — one word + why.
- Personal data touched: none, or the new fields and their sensitivity.
- Access impact: which permission checks are added or rely on (no endpoint language).
- Abuse cases: 2–5, each with the business response (deny vs. hide existence) — or N/A with reason. -->

## 7. Metrics

<!-- instruction: 1–3 KPIs (XS may say «N/A — <reason>»). Each: baseline → target within a timeframe.
baseline TBD requires an inline measurement plan. -->

## 8. Open questions

<!-- instruction: every deferred decision. Format:
- [ ] <question>? Default now: <X>. — owner: <who>, due: <date or «before /flow:<command>»>
No owner or no due → it is not a deferral. Empty → «None». -->
