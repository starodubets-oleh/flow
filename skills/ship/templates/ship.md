---
status: draft            # draft | ready | shipped
branch: "<branch>"
base: "<base sha>"
reviewed_to: "<sha of the last commit the reviewer saw>"
updated_at: "<YYYY-MM-DD>"
---

# Ship — <slug>

<!-- instruction: the change's ship record. Written as ship goes; archived with the change. -->

## 1. Review

<!-- instruction: one block per review round:
### Round <n> — <date>, range <base>..<sha>
- **[stage-1] <headline>** — <file>:<line>; AC-NN → fix task T0N | de-scoped (<why>) | not an issue (<why>)
- **[stage-2] <headline>** — … → fix task T0N | follow-up (in the PR) | not an issue (<why>)
Or «REVIEW_CLEAN». -->

## 2. Verification

<!-- instruction:
- Tests: <command> → <result>
- Lint: <command> → <result | not configured>
- Typecheck: <command> → <result | not configured>
- Ran it: one line per AC checked live — «AC-NN: <what was done> → <what was observed>» (≥3 of the
  most important ACs), or «Not runnable here — <why>; covered by tests only». -->

## 3. Merged into current truth

<!-- instruction: per area, the id mapping:
**<area>** (`flow-docs/areas/<area>.md`)
- spec US-01 → <area> US-NN
- spec AC-01 → <area> AC-NN (new) | AC-NN (replaced) -->

## 4. Pull request

<!-- instruction: **Title:** <title>; then the full PR body under a «### Body» heading; then the PR
URL, or the exact commands for the owner and why they were not run. -->
