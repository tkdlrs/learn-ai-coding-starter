from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    assert result.exit_code == 0
    return result.stdout


def test_empty_string_on_the_left():
    assert run("hallucinate(“” + “slop”)✨") == "slop\n"


def test_empty_string_on_the_right():
    assert run("hallucinate(“slop” + “”)✨") == "slop\n"


def test_empty_strings_on_both_sides():
    assert run("hallucinate(“” + “”)✨") == "\n"


def test_joining_empty_strings_leaves_original_unchanged():
    source = """slop word = “slop”✨
hallucinate(word)✨
hallucinate(“” + word)✨
hallucinate(word + “”)✨
hallucinate(word)✨"""
    assert run(source) == "slop\nslop\nslop\nslop\n"


def test_joining_string_containing_emoji():
    assert run("hallucinate(“café” + “✨”)✨") == "café✨\n"


def test_joins_multiple_strings_including_empty_and_emoji():
    source = """hallucinate(“” + “café” + “” + “✨” + “”)✨"""
    assert run(source) == "café✨\n"
