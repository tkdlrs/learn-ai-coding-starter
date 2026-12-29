# parser AGENTS.md

Recursive-descent parser for SlopLang: turns a token list from `sloperator.lexer` into an AST. It has no I/O, evaluation, or type checking.

## Files

- `__init__.py`: exports only `parse(tokens) -> Program`.
- `parser.py`: `parse` and the single-pass `Parser`.
- `ast.py`: frozen dataclass nodes; `Program = list[Stmt]` (there is no wrapper node).

## Conventions

1. **Use one method per grammar rule.** Each grammar rule in `docs/spec.md` gets its own parser method (snake_case in code, e.g. `functionDecl` → `function_decl`, `logicOr` → `logic_or`). Keep the method structure aligned with the spec grammar and precedence chain.
2. **Make syntax errors describe what token was found.** Raise `SlopSyntaxError` through `Parser.error(token, message)`, which appends `, found '<lexeme>'` for ordinary tokens and `, but reached end of file` for `TokenType.EOF`. Error messages should state what was expected and always identify the token encountered. Tests in `tests/test_parser.py` assert exact messages, so update them if wording changes.

## Contract

- Input is `list[Token]` ending in `TokenType.EOF`; output is a top-level `list[Stmt]`.
- Source errors raise `SlopSyntaxError(line, message)` from `sloperator.errors`. Never evaluate or raise non-Slop errors for bad source.
- AST nodes are immutable, child sequences are tuples, and tokens are retained for line/lexeme diagnostics. `Expr` subclasses expose `.line` from a stored token; `Stmt` nodes do not.
- Tests typically call `parse(tokenize(source))`; `tests/test_parser.py` has `parse_source`/`only_expression` helpers.

## Parsing rules and invariants

- `parse` loops over top-level rules: `clanker` declarations are top-level only, while everything else goes through `declaration`.
- `function_decl` parses parameters, rejects duplicates (`duplicate parameter name 'x'`), and increments `function_depth` around the body so `ship` outside a clanker raises `ship is only allowed inside a clanker`. Nested `clanker` declarations inside blocks are rejected with `clanker declarations are only allowed at the top level`.
- `vibe` parses an `If` with a required block and optional `nah` block; `ralph` parses a `While` with a required block. Blocks parse `declaration`s and consume `}` without `✨`.
- `slop` and `loadbearing` both require `=` and an initializer; `VarDecl.mutable` records the difference.
- Assignment is statement-only: `statement` recognizes `IDENTIFIER` followed by `=` via lookahead (`peek_next`). Assignments inside expressions are syntax errors.
- `✨` (`TokenType.SPARKLES`) terminates variable declarations, assignments, `ship`, and expression statements through `terminator`; it never follows a block's closing `}`.
- Expression precedence chain: `logic_or` → `logic_and` → `equality` → `comparison` → `term` → `factor` → `unary` → `call` → `primary`. Calls chain (`f(1)(2)`) and grouping produces `Grouping`.
- Boolean/type rules belong to the evaluator: do not add truthiness or operand-type validation here. `hallucinate` is parsed as an ordinary `Call` on a `Variable`.

## AST maintenance

- Node types: expressions `Literal`, `Variable`, `Unary`, `Binary`, `Logical`, `Call`, `Grouping`; statements `Block`, `VarDecl`, `Assign`, `ExprStmt`, `If`, `While`, `Ship`, `FunctionDecl`.
- Adding or changing a node requires updating AST consumers (notably `sloperator/evaluator/interpreter.py`) and parser tests.
- `docs/spec.md` is the authoritative grammar and semantics. Note that the parser accepts `!` (`TokenType.BANG`) as a unary operator even though the spec only lists unary `-`; check the spec before relying on or changing this behavior.

## Checks

- `uv run pytest tests/test_parser.py` (or full `uv run pytest`)
- `uv run ruff format --check`
- `uv run ruff check`
