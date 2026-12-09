## Summary

<1–3 sentences: what this ships and why — from spec §1 ¶1 and §2.>

## Acceptance criteria

<every spec AC, one line each, with the area id it now has:>
- AC-01 — <business outcome> ✓ (`<area>` AC-NN)

## Changes current behaviour

<one line per spec «Changes current behaviour» bullet, or «None».>

## Design

- Spec / design / tasks: `flow-docs/changes/archive/<YYYY-MM-DD>-<slug>/`
- Decisions: <ADR titles, or «no ADRs»>
- Current truth updated: `flow-docs/areas/<area>.md`

## Tasks

<`git log --format='- %h %s' --grep '^Flow-Task:' <base>..HEAD`>

## Verification

- Tests: <result> · Lint: <result> · Typecheck: <result>
- Ran it: <the live checks from ship.md §2, or why not>

## Operational notes

- Migration: <steps and rollback from design §5, or «none»>
- Config / flags: <any, or «none»>

## Follow-ups

<stage-2 review findings deferred by the owner, or «None».>

🤖 Generated with [Claude Code](https://claude.com/claude-code)
