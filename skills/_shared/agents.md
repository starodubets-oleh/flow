# Agents — how commands dispatch clean-context subagents

> Reference-only (not a skill). The value of a subagent is **fresh eyes**: it never saw the
> conversation, so it cannot inherit its optimism or blind spots. This file is the contract.

## Dispatch

- Spawn with `subagent_type: "flow:<name>"` (e.g. `flow:critic`). The agent definitions live in
  [`../../agents/`](../../agents/).
- **The prompt is the only channel.** The agent does not see the conversation, earlier tool
  results or files you read. Put in the prompt: the paths it must Read, the mode (if the agent has
  modes), and anything only the conversation knows (the raw idea, the edits-log, owner corrections).
- **Paths, not pastes.** For an artifact already on disk, pass its path — the agent reads it itself.
  Paraphrasing a document into the prompt defeats the clean context.
- **Independent dispatches go in one message** (they run in parallel).
- **Fallback.** If `flow:<name>` is not available, dispatch `general-purpose` with the agent file's
  body prepended to the same prompt.
- **Background runs.** If the host runs the agent in the background, add: «send your full final
  report as a message to the dispatcher». A completion signal without the report is not a verdict.

## Model

- Execution and gathering agents (e.g. `researcher`) use the model in their own frontmatter.
- **Judgment agents** (`critic`, `devils-advocate`, `strategist`, `analyst`) take `judgment_model`
  from the settings file ([`settings.md`](./settings.md)) as the `model` of the dispatch. If the key is
  absent and the session runs a stronger model than `opus`, pass `inherit` — never silently
  downgrade judgment below the session.
- **Unavailable model → retry once with `model: inherit`**, name the degradation in the handoff,
  and suggest setting `judgment_model`. A missing model tier never blocks a command.

## What the dispatcher does with the report

- Findings are **proposals**, not decisions. Resolve each with the owner ([`dialogue.md`](./dialogue.md)).
- An agent that returns `*_BLOCKED` / `MODE_UNCLEAR` is not a pass — fix the input and re-dispatch
  once, else report the gap in the handoff.
- Every finding must cite a location; drop uncited ones rather than act on them.
