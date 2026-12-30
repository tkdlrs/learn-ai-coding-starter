# AGENTS.md

Sloperator is a Python 3.13 tree-walking interpreter for SlopLang, managed with `uv` (no runtime dependencies).

## Project layout

- `sloperator.py`: CLI entrypoint; prints diagnostics to stderr with exit code 1.
- `sloperator/lexer/`: tokenizes source text.
- `sloperator/parser/`: recursive-descent parser; AST nodes are frozen dataclasses in `ast.py`.
- `sloperator/evaluator/`: walks the AST (values, environments, interpreter).
- `sloperator/runner.py`: wires the stages together (`run_program`, `check_program`, `run_source`); errors live in `sloperator/errors.py`.
- `docs/spec.md`: authoritative language spec (grammar, semantics, non-goals).
- `examples/`: example SlopLang programs, auto-parametrized by `tests/test_examples.py` (must run cleanly with non-empty stdout).
- `tests/`: pytest suite.
- `playground/`: web server and editor page, default `http://localhost:8080`.

## Validation

After any code changes, run the formatter:

```bash
uv run ruff format
```

Run all four before finishing:

```bash
uv run pytest
uv run ruff format --check
uv run ruff check
uv run ty check
```

## Regression tests

Run comparison tests with:

```bash
uv run pytest tests/test_comparisons.py
```

Add a regression test under `tests/` whenever you fix a bug: the test should reproduce the failure (fail before the fix, pass after) and cover the specific input that triggered it. Also add or update tests when changing lexer/parser/evaluator behavior or error messages. New `examples/*.slop` files are automatically tested by `tests/test_examples.py`.

## Language behavior

For grammar, semantics, and non-goals, follow [docs/spec.md](docs/spec.md). Keep code and tests aligned with it.
