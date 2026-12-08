# Ideation — grounding the approach (§1 ¶3) with clean-context agents

Runs after discovery, before drafting. Its only output is a **confirmed approach** written into
§1 ¶3 (plus seeds for §3, §6.1 and §8). Everything stays product-level: no datastore / broker /
framework / library names — tell every agent so.

## Reuse first

If `flow-docs/idea-brief.md` already settled the direction (accepted decisions + evidence), reuse and
cite it. Run an agent only for a gap that is **missing, changed, contradictory or explicitly
reopened** by the owner. Depth is a ceiling, not a quota — never fabricate approaches, competitors
or scores to fill a table.

## What runs at each depth

| Depth | Dispatch | Then |
|---|---|---|
| easy | nothing | pick the obvious approach from discovery; it goes into the batch-veto list |
| medium | `flow:researcher` (competitive) + `flow:devils-advocate` (mode: failure) — one message, in parallel | recommend an approach citing the biggest gap + the sharpest failure vector |
| hard | `flow:researcher` + `flow:strategist` + `flow:devils-advocate` in one message; when strategist returns → `flow:analyst` over its three approaches | recommend one of the three citing the analyst matrix + researcher gap + sharpest vector |

Size trims volume inside a level (an XS internal tool: the researcher may honestly return
`N/A — internal tool`), it never switches a level off.

## Dispatch prompts (each agent sees only this — see [`../../_shared/agents.md`](../../_shared/agents.md))

Inline in every prompt: the raw idea in the owner's words · the discovery answers · paths to
`flow-docs/glossary.md` / `flow-docs/idea-brief.md` if they exist · «product level only — no technology names».

- **researcher** — `mode: competitive`. «How is this problem already solved? Return the cited table.»
  No web access → accept `RESEARCH_LIMITED` as a noted gap; never invent rows.
- **devils-advocate** — `mode: failure`. «There is no spec yet. How does this fail in production?»
  At hard, also inline the strategist's approaches once available (a second dispatch is fine).
- **strategist** — «Three genuinely different approaches: Simplicity / Differentiation / Balanced.»
- **analyst** — inline the three approaches verbatim: «Score each through Engineer / Executive / UX.»

## Recommendation

Propose **one** approach in 3–5 sentences citing what actually ran, and confirm with the owner
(Accept / Pick another / Defer). The accepted approach becomes §1 ¶3. Feed the rest forward:

- researcher gap → cited in ¶3; a deliberate omission by competitors may become a §3 non-goal;
- devils-advocate sharpest vector → §6.1 abuse cases; the other vectors → candidate §8 questions;
- analyst «−» cells → a §6 NFR or a §8 question to watch;
- runner-up approaches → mentioned in ¶4 only if the owner wants them tracked.
