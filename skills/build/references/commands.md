# Gate commands — detect once, print, reuse

Build needs three commands: **tests** (the whole suite), **lint**, **typecheck**. Detect them once
per run, read-only, first hit wins per command; never install anything.

1. **The project's `CLAUDE.md`** or `flow-docs/architecture-map.md` naming them explicitly.
2. **`package.json` scripts**, run through the package manager the lock file shows
   (`pnpm-lock.yaml` → `pnpm`, `yarn.lock` → `yarn`, `bun.lockb` → `bun`, else `npm`):
   tests ← `test` (`test:unit` if `test` is a wrapper that also starts services); lint ← `lint`;
   typecheck ← `typecheck` · `type-check` · `tsc`. A `test` script that only prints «no test
   specified» does not count.
3. **`Makefile` targets**: `test` · `lint` · `typecheck` / `check`.
4. **Language manifests**: `go.mod` → `go test ./...` / `golangci-lint run` (if installed) /
   `go vet ./...`; `Cargo.toml` → `cargo test` / `cargo clippy` / `cargo check`; `pyproject.toml` →
   `pytest` / `ruff check` (if installed) / `mypy` (if configured).
5. **Bare Node project** with a `test/` or `*.test.js` convention and no script → `node --test`.

No tests command found → ask the owner once («Which command runs the tests?»); TDD cannot run
without one. No lint / typecheck → «not configured», skip with one line in the banner.

Running **one test file** (for RED): use the runner's file argument — `node --test <file>`,
`npx vitest run <file>`, `npx jest <file>`, `pytest <file>`, `go test ./<pkg> -run <Name>`. If the
runner cannot target a file, run the whole suite and read the result for the new tests.

## Baseline — before the first task

Run the tests command once on the untouched tree.

- **Green** → record it; every task must leave it green.
- **Red** → stop and ask: «Fix the suite first» (Recommended — TDD cannot tell new failures from old)
  · «Continue — gate on no NEW failures» (record the failing tests by name in the banner; a task
  passes when the failing set did not grow).
- **Flaky** — a test that fails, then passes on an unchanged re-run: name it in the banner and the
  handoff; never count a flaky pass as the task's green without saying so.
