import hw17
import unittest_print


def __is_accessible(point: int) -> bool:
    result = True
    try:
        hw17.access_point(point)
    except ValueError:
        result = False
    return result


breaking_point = hw17.get_breaking_point()
unittest_print.print_test(
    "breaking point is in range",
    True,
    hw17.MIN_BRAKING_POINT <= breaking_point <= hw17.MAX_BRAKING_POINT,
)
unittest_print.print_test(
    "point before breaking point is accessible",
    True,
    __is_accessible(breaking_point - 1),
)
unittest_print.print_test(
    "breaking point is not accessible",
    False,
    __is_accessible(breaking_point),
)

unittest_print.print_results()
