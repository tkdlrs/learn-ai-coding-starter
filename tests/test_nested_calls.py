from sloperator.lexer import tokenize
from sloperator.parser import parse
from sloperator.parser.ast import Call, ExprStmt, Literal, Variable
from sloperator.runner import run_source


def only_expression(source: str):
    (statement,) = parse(tokenize(source))
    assert isinstance(statement, ExprStmt)
    return statement.expression


def test_call_as_argument_is_nested_inside_outer_call():
    expression = only_expression("hallucinate(add(1, 2))✨")

    assert isinstance(expression, Call)
    assert isinstance(expression.callee, Variable)
    assert expression.callee.name.lexeme == "hallucinate"
    assert len(expression.arguments) == 1

    (argument,) = expression.arguments
    assert isinstance(argument, Call)
    assert isinstance(argument.callee, Variable)
    assert argument.callee.name.lexeme == "add"
    assert len(argument.arguments) == 2

    left, right = argument.arguments
    assert isinstance(left, Literal) and left.value == 1
    assert isinstance(right, Literal) and right.value == 2


def test_nested_call_argument_survives_alongside_other_arguments():
    expression = only_expression("combine(1, add(2, 3), 4)✨")

    assert isinstance(expression, Call)
    assert isinstance(expression.callee, Variable)
    assert expression.callee.name.lexeme == "combine"
    assert len(expression.arguments) == 3

    first, middle, last = expression.arguments
    assert isinstance(first, Literal) and first.value == 1
    assert isinstance(middle, Call)
    assert isinstance(middle.callee, Variable) and middle.callee.name.lexeme == "add"
    assert len(middle.arguments) == 2

    left, right = middle.arguments
    assert isinstance(left, Literal) and left.value == 2
    assert isinstance(right, Literal) and right.value == 3
    assert isinstance(last, Literal) and last.value == 4


def test_nested_call_argument_evaluates_before_outer_call():
    source = """clanker add(left, right) {
    ship left + right✨
}
hallucinate(add(1, 2))✨"""

    result = run_source(source)

    assert result.stderr == ""
    assert result.exit_code == 0
    assert result.stdout == "3\n"
