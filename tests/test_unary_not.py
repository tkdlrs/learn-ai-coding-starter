import pytest

from sloperator.runner import run_source


def test_unary_not_negates_booleans():
    result = run_source("hallucinate(!✅, !❌, !!✅)✨")
    assert result.exit_code == 0
    assert result.stdout == "❌ ✅ ✅\n"
    assert result.stderr == ""


def test_unary_not_chains_even_and_odd_times():
    result = run_source("hallucinate(!!!❌, !!!!❌)✨")
    assert result.exit_code == 0
    assert result.stdout == "✅ ❌\n"
    assert result.stderr == ""


def test_unary_not_binds_tighter_than_equality():
    result = run_source("hallucinate(!✅ == ❌)✨")
    assert result.exit_code == 0
    assert result.stdout == "✅\n"
    assert result.stderr == ""


@pytest.mark.parametrize(
    ("source", "line", "type_name"),
    [
        ("hallucinate(!1)✨", 1, "number"),
        ("hallucinate(!“a”)✨", 1, "string"),
        ("clanker nothing() { }\nslop x = nothing()✨\nhallucinate(!x)✨", 3, "nil"),
        ("hallucinate(!hallucinate)✨", 1, "clanker"),
    ],
)
def test_unary_not_rejects_non_booleans(source: str, line: int, type_name: str):
    result = run_source(source)
    assert result.exit_code == 1
    assert result.stdout == ""
    assert result.stderr == (
        f"SlopLang runtime error at line {line}: "
        f"operand of unary '!' must be a boolean, got {type_name}\n"
    )
