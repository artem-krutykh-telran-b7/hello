import re


OPERAND_VALUE_PATTERN = r"-?(?:\d+(?:\.\d+)?|[a-zA-Z_]\w*)"
TOKEN_OPERAND_PATTERN = r"(?<![\w)])" + OPERAND_VALUE_PATTERN
OPERATOR_PATTERN = r"//|\*\*|[+\-*/%]"
WHITESPACE_PATTERN = r"[\s\x08]"
FULL_OPERAND_PATTERN = (
    rf"(?:{WHITESPACE_PATTERN}*\({WHITESPACE_PATTERN}*)*"
    rf"{OPERAND_VALUE_PATTERN}"
    rf"(?:{WHITESPACE_PATTERN}*\){WHITESPACE_PATTERN}*)*"
)
TOKEN_PATTERN = rf"\(*({TOKEN_OPERAND_PATTERN})\)*|({OPERATOR_PATTERN})"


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


def validate_expr(expr: str) -> tuple[str, list[str], list[str]] | None:
    result: tuple[str, list[str], list[str]] | None = None
    pattern = (
        rf"{WHITESPACE_PATTERN}*{FULL_OPERAND_PATTERN}"
        rf"(?:{WHITESPACE_PATTERN}*(?:{OPERATOR_PATTERN})"
        rf"{WHITESPACE_PATTERN}*{FULL_OPERAND_PATTERN})*{WHITESPACE_PATTERN}*"
    )
    normalized_expression = re.sub(WHITESPACE_PATTERN, "", expr)
    compact_expression = re.sub(r"[()]", "", normalized_expression)

    if (
        __has_balanced_parentheses(expr)
        and re.fullmatch(pattern, expr) is not None
    ):
        tokens = re.findall(TOKEN_PATTERN, normalized_expression)
        operands = [operand for operand, _ in tokens if operand]
        operators = [""] + [operator for _, operator in tokens if operator] + [""]
        result = (compact_expression, operands, operators)

    return result
