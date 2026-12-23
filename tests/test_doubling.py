from pathlib import Path

import pytest

from sloperator.runner import run_source

EXAMPLE = Path(__file__).resolve().parent.parent / "examples" / "doubling.slop"
SOURCE = EXAMPLE.read_text(encoding="utf-8")


def test_example_doubles_13():
    result = run_source(SOURCE)
    assert result.stderr == ""
    assert result.exit_code == 0
    assert result.stdout == "13 doubled =\n26\n"


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (0, "0"),
        (1, "2"),
        (13, "26"),
        (-7, "-14"),
        (100000000000000000000, "200000000000000000000"),
    ],
)
def test_double_returns_twice_the_input(value: int, expected: str):
    result = run_source(SOURCE + f"\nhallucinate(double({value}))✨\n")
    assert result.stderr == ""
    assert result.exit_code == 0
    assert result.stdout == f"13 doubled =\n26\n{expected}\n"
