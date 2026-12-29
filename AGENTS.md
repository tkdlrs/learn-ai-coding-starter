# AGENTS.md

Sloperator is a Python 3.13 tree-walking interpreter for SlopLang, managed with `uv` (no runtime dependencies).

## Commands

- Run a program: `uv run sloperator.py [--check] path/to/program.slop` (`--check` lexes/parses only).
- Tests: `uv run pytest` (single test: `uv run pytest tests/test_parser.py::test_name`).
- Format check: `uv run ruff format --check` (auto-fix: drop `--check`).
- Lint: `uv run ruff check`.
- Typecheck: `uv run ty check`.
- Playground: `uv run playground/server.py [port]` (default `http://localhost:8080`, POST `/run` runs source with a 5s timeout and appends JSON lines to `logs/runs.log`).

Validation order used by `.agents/skills/validate/SKILL.md`: `pytest` → `ruff format --check` → `ruff check`; README also lists `ty check`.

## Architecture

- `sloperator.py`: CLI entrypoint; prints diagnostics to stderr, exit code 1, never a Python traceback.
- Pipeline: `sloperator/lexer/` (`tokenize`) → `sloperator/parser/` (`parse`; AST is frozen dataclasses in `ast.py`) → `sloperator/evaluator/` (`Interpreter`). `sloperator/runner.py` wires the stages (`run_program`, `check_program`, `run_source`) and raises Python's recursion limit to 20,000.
- Errors are `SlopError` subclasses in `sloperator/errors.py`; stages raise them, `runner.py` catches and returns them. Use `SlopError` formats (`SlopLang <kind> error at line N: ...`) for new diagnostics.
- `docs/spec.md` is the authoritative language spec (grammar, semantics, non-goals). Keep code and tests aligned with it.

## SlopLang quirks

- Source uses smart quotes `“ ”`, em dash `—` comments, and emoji tokens `✨ ✅ ❌`; straight quotes/ASCII punctuation are lexical errors with hints. Variation selectors (U+FE0F) are accepted after emoji tokens.
- `✨` terminates declarations, assignments, `ship`, and expression statements, but never a block's closing `}`.
- Division truncates toward zero (`-7 / 2 == -3`), conditions must be booleans (no truthiness), call depth is capped at 500 with a runtime error (`stack overflow`).
- Every `examples/*.slop` file is auto-parametrized by `tests/test_examples.py` and must run cleanly with non-empty stdout; any new example must pass this test.

## Repo/OpenCode notes

- Ruff: line length 100, lint `E,F,I,UP,B`. Pytest: `pythonpath = ["."]`, tests under `tests/`.
- `.opencode/plugins/run-slop.ts` exposes a `run_slop` tool (allowed in `opencode.jsonc`) that runs `uv run --no-active sloperator.py <path>`.
- `.opencode/agents/review.md` defines a read-only `review` primary agent (denies all actions except read/glob/grep).
- Reading `*.env` is denied by `opencode.jsonc`; `.env` contains a fake course example value (`SLOP_API_KEY`) — do not rely on or leak it.
