import hw16
import unittest_print


unittest_print.print_test(
    "(a+20* (10 - c12) // 1000) ** 3 *-10",
    (
        "a+20*10-c12//1000**3*-10",
        ["a", "20", "10", "c12", "1000", "3", "-10"],
        ["", "+", "*", "-", "//", "**", "*", ""],
    ),
    hw16.validate_expr("(a+20* (10 - c12) // 1000) ** 3 *-10"),
)
unittest_print.print_test(
    "(-abc)",
    ("-abc", ["-abc"], ["", ""]),
    hw16.validate_expr("(-abc)"),
)
unittest_print.print_test(
    " 10.25 //-3 ",
    ("10.25//-3", ["10.25", "-3"], ["", "//", ""]),
    hw16.validate_expr(" 10.25 //-3 "),
)
unittest_print.print_test(
    "space between minus and operand",
    None,
    hw16.validate_expr("(a+20* (10 - c12) // 1000) ** 3 *- 10"),
)
unittest_print.print_test(
    "unbalanced parentheses",
    None,
    hw16.validate_expr("(a+20* ((10 - c12) // 1000) ** 3 *- 10"),
)
unittest_print.print_test(
    "closing parenthesis before operand",
    None,
    hw16.validate_expr("((a+20* )(10 - c12) // 1000) ** 3 *-10"),
)
unittest_print.print_test(
    "double minus is binary minus and negative operand",
    (
        "a--b",
        ["a", "-b"],
        ["", "-", ""],
    ),
    hw16.validate_expr("a--b"),
)
unittest_print.print_test(
    "invalid name",
    None,
    hw16.validate_expr("(-a bc)"),
)
unittest_print.print_test(
    "two decimal points",
    None,
    hw16.validate_expr("10..25 //-3"),
)
unittest_print.print_test(
    "missing operator between operands",
    None,
    hw16.validate_expr("10.25 0 //-3"),
)

unittest_print.print_test(
    "single operand",
    ("-12.5", ["-12.5"], ["", ""]),
    hw16.validate_expr(" -12.5 "),
)
unittest_print.print_test(
    "grouped operands",
    ("a+b", ["a", "b"], ["", "+", ""]),
    hw16.validate_expr(" ((a) + (b)) "),
)
unittest_print.print_test(
    "whitespace between parentheses",
    ("a-b*3", ["a", "b", "3"], ["", "-", "*", ""]),
    hw16.validate_expr(" ( (a - b)*3 ) "),
)
unittest_print.print_test(
    "tab carriage return and backspace whitespace",
    ("a-b*3", ["a", "b", "3"], ["", "-", "*", ""]),
    hw16.validate_expr("\b(\t(a\r-\tb)\b)*3"),
)
unittest_print.print_test(
    "unary minus after another operator",
    ("a+-3", ["a", "-3"], ["", "+", ""]),
    hw16.validate_expr("a + -3"),
)
unittest_print.print_test("empty expression", None, hw16.validate_expr(""))
unittest_print.print_test("operator only", None, hw16.validate_expr("**"))

unittest_print.print_results()
