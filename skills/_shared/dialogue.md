# Dialogue — how every flow command talks to the owner

> Reference-only (not a skill). Every command that asks questions follows this file. It holds
> three things: the **depth dial**, the **validation loop**, and the **question style**.

## 1. Depth dial — easy / medium / hard

One dial per run. It tunes **how much the command decides on its own vs. asks** — never *what*
gets covered. Coverage floors (defined in each command) hold at every level.

**Resolving the level** (highest wins):
1. `--depth=easy|medium|hard` in the invocation → use it silently.
2. Otherwise ask it in the command's **opening question** (bundled with the other opening
   choices), pre-selecting `interview_depth` from the settings file ([`settings.md`](./settings.md)),
   default `medium`. Say in the option text what each level will do to *this* run.

| Axis | easy | medium (default) | hard |
|---|---|---|---|
| Questions | Only irreversible / high-impact / un-inferable decisions. Everything else goes to the **batch-veto list**. | One question per **fork**; decisions with one sensible answer go to the batch-veto list. | Every decision; each question foregrounds the trade-off and the hidden catch. |
| Clean-context analyses | The command's minimum set only (named in the command). | The command's standard set. | The full set. |
| Edge cases | Only those that change blast radius. | The ones the artifact's contract requires. | Hunt for unstated edges; push on every «what if». |

**Fork vs. obvious.** A decision is a **fork** when two or more reasonable answers lead to
different behaviour, scope or cost, or when it is hard to reverse. It is **obvious** when one answer
follows from what the owner already said, the glossary or the contract (e.g. «add the missing
error AC», «replace "fast" with the number the owner gave»). Only forks get their own question at
medium; when unsure, treat it as a fork.

**Batch-veto list (easy and medium).** Every decision taken *for* the owner becomes one line:
`- <id>: <decision> = <value> — because <reason>.` The list is shown in **one** question per
command step (accept all / name the lines to change); a vetoed line becomes a normal question.
Autonomy without silent commitment.

**Question budget** — a ceiling for the whole command, not a quota. Count every question the
owner answers (each item of a multi-question call counts):

| Size | easy | medium | hard |
|---|---|---|---|
| XS / S | ≤ 6 | ≤ 15 | no cap |
| M | ≤ 8 | ≤ 25 | no cap |
| L / XL | ≤ 10 | ≤ 35 | no cap |

Close to the ceiling → move remaining obvious items into the batch-veto list; ask only forks a
coverage floor depends on. Never drop coverage to stay in budget, and never invent an answer —
an unresolved fork becomes an open question with owner and due.

If easy cannot infer a decision that a coverage floor depends on, it **must** ask — dropping
coverage because the level is easy is a bug, not a depth choice.

## 2. Validation loop — section by section

For each section of the artifact, in order:

1. **Show the whole section** in one message — the text plus a numbered list of the decisions in it.
   The owner sees the shape before committing to any single item.
2. **Resolve the decisions** — at easy/medium in **one** question for the section: «Accept the
   section» / «Change items …» (obvious items ride in it), plus a separate question per fork. At hard,
   one question per decision. Each decision ends in one of four actions:
   - **Accept** — keep as is.
   - **Edit** — the owner gives new wording/value; regenerate once and confirm. The second answer is final.
   - **Defer** — move it to the artifact's open-questions list with an **owner and a due point**
     (a date or a trigger like «before `/flow:plan`»). Missing either → it becomes Drop, with a warning.
   - **Drop** — remove it. If the item is mandatory (a coverage floor needs it), reframe and ask
     once more; a second drop becomes Defer with a suggested owner.
3. **Run the command's gate** for this section (e.g. coverage floors) after the resolutions.
4. **Write the resolved section to disk immediately** ([`artifacts.md`](./artifacts.md) §2).
5. **Move on and never come back** to a written section. Cross-section drift is the critic's job.

**Edits-log.** Keep one line per non-Accept action, in order:
`- <id> · edit|defer|drop · before: "<…>" · after: "<…>"`. The critic receives it, so it can tell an
intended change from accidental drift.

## 3. Question style

- **Ask in the owner's language** (the language of the conversation). Option labels name the next
  action («Принять», «Исправить», «В открытые вопросы», «Убрать»), not abstract nouns.
- **Never ask dryly.** Gloss every technical term on first use, in plain words, inline.
- **Question** = context (what we are deciding, with a concrete example) + why it matters
  (reversibility, which goal/NFR it touches) — 2–3 sentences.
- **Option description** = what concretely happens next + what you gain and lose + the hidden catch,
  if any — 2–4 sentences. Put the recommended option first with «(Recommended)».
- **Facts are open questions.** When you need a fact only the owner knows (who uses it, what broke),
  ask it as free text — do not invent a menu of guesses.
- **Never answer for the owner.** No answer is not consent. In a headless run (no human can answer)
  behave as easy depth and put every decision into the batch-veto list, stated in the final message.
