import re


OPERAND_PATTERN = r"\(* *-?(?:\d+(?:\.\d+)?|[a-zA-Z_]\w*) *\)*"
OPERAND_VALUE_PATTERN = r"-?(?:\d+(?:\.\d+)?|[a-zA-Z_]\w*)"
OPERATOR_PATTERN = r"//|\*\*|[+\-*/%]"
OPERAND_VALUE_REGEX = re.compile(OPERAND_VALUE_PATTERN)
OPERATOR_REGEX = re.compile(OPERATOR_PATTERN)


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


def __get_operands_and_operators(
    expression: str,
) -> tuple[list[str], list[str], bool]:
    operands: list[str] = []
    operators = [""]
    index = 0
    expecting_operand = True

    while index < len(expression):
        if expecting_operand:
            match = OPERAND_VALUE_REGEX.match(expression, index)
            if match is not None:
                operands.append(match.group())
                index = match.end()
                expecting_operand = False
        else:
            match = OPERATOR_REGEX.match(expression, index)
            if match is not None:
                operators.append(match.group())
                index = match.end()
                expecting_operand = True
        if match is None:
            break

    operators.append("")
    parsed_all = index == len(expression) and not expecting_operand
    return operands, operators, parsed_all


def validate_expr(expr: str) -> tuple[str, list[str], list[str]] | None:
    result: tuple[str, list[str], list[str]] | None = None
    pattern = rf" *{OPERAND_PATTERN}(?: *(?:{OPERATOR_PATTERN}) *{OPERAND_PATTERN})* *"
    compact_expression = expr.replace(" ", "")

    if (
        __has_balanced_parentheses(expr)
        and "--" not in compact_expression
        and re.fullmatch(pattern, expr) is not None
    ):
        expression = compact_expression.replace("(", "").replace(")", "")
        operands, operators, parsed_all = __get_operands_and_operators(expression)
        if parsed_all and len(operators) == len(operands) + 1:
            result = (expression, operands, operators)

    return result
