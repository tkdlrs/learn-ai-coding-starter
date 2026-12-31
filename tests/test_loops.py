from sloperator.runner import run_source


def test_false_ralph_condition_does_not_execute_body():
    source = """ralph ❌ {
    hallucinate(“never”)✨
}"""
    result = run_source(source)
    assert result.exit_code == 0
    assert result.stderr == ""
    assert result.stdout == ""
