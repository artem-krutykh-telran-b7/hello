import re


OPERAND_PATTERN = r"\(* *-?(?:\d+(?:\.\d+)?|[a-zA-Z_]\w*) *\)*"
OPERAND_VALUE_PATTERN = r"-?(?:\d+(?:\.\d+)?|[a-zA-Z_]\w*)"
OPERATOR_PATTERN = r"//|\*\*|[+\-*/%]"


def __has_balanced_parentheses(expression: str) -> bool:
    balance = 0
    for symbol in expression:
        if symbol == "(":
            balance += 1
        elif symbol == ")":
            balance -= 1
        if balance < 0:
            balance = -1
            break
    return balance == 0


def __get_operands_and_operators(expression: str) -> tuple[list[str], list[str]]:
    operands: list[str] = []
    operators = [""]
    index = 0
    expecting_operand = True

    while index < len(expression):
        if expecting_operand:
            match = re.match(OPERAND_VALUE_PATTERN, expression, index)
            if match is not None:
                operands.append(match.group())
                index = match.end()
                expecting_operand = False
        else:
            match = re.match(OPERATOR_PATTERN, expression, index)
            if match is not None:
                operators.append(match.group())
                index = match.end()
                expecting_operand = True

    operators.append("")
    return operands, operators


def validate_expr(expr: str) -> tuple[str, list[str], list[str]] | None:
    result: tuple[str, list[str], list[str]] | None = None
    pattern = rf" *{OPERAND_PATTERN}(?: *{OPERATOR_PATTERN} *{OPERAND_PATTERN})* *"
    compact_expression = expr.replace(" ", "")

    if (
        __has_balanced_parentheses(expr)
        and "--" not in compact_expression
        and re.fullmatch(pattern, expr) is not None
    ):
        expression = compact_expression.replace("(", "").replace(")", "")
        operands, operators = __get_operands_and_operators(expression)
        result = (expression, operands, operators)

    return result
