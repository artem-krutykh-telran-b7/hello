import hw12
import unittest_print


unittest_print.print_test(
    "min max and rounded average",
    {"min": 5, "max": 100, "avg": 27},
    hw12.minMaxAvg([10, 5, 8, 11, 100]),
)
unittest_print.print_test("empty numbers", {}, hw12.minMaxAvg([]))
unittest_print.print_test("rounded average", {"min": 10, "max": 11, "avg": 11}, hw12.minMaxAvg([10, 11]))
unittest_print.print_test(
    "negative numbers",
    {"min": -8, "max": -2, "avg": -5},
    hw12.minMaxAvg([-2, -5, -8]),
)
unittest_print.print_test(
    "negative rounded average",
    {"min": -3, "max": -2, "avg": -3},
    hw12.minMaxAvg([-2, -3]),
)

strings = ["lmn", "vs", "y", "y", "ab", "a", "lmn", "lmn"]
unittest_print.print_test(
    "occurrences ordered by count then string",
    ["lmn=>3", "y=>2", "a=>1", "ab=>1", "vs=>1"],
    hw12.get_occurrences_counts(strings),
)
unittest_print.print_test(
    "counts mapped to sorted strings",
    {3: ["lmn"], 2: ["y"], 1: ["a", "ab", "vs"]},
    hw12.get_counts_strings(strings),
)
unittest_print.print_test("empty occurrences", [], hw12.get_occurrences_counts([]))
unittest_print.print_test("empty count dictionary", {}, hw12.get_counts_strings([]))

cache = {"a": 10, "b": 20}
hw12.update_with_first_removing(cache, ("c", 30), 3)
unittest_print.print_test("add without exceeding limit", {"a": 10, "b": 20, "c": 30}, cache)

hw12.update_with_first_removing(cache, ("a", 40), 3)
unittest_print.print_test("update existing key without changing order", {"a": 40, "b": 20, "c": 30}, cache)

hw12.update_with_first_removing(cache, ("d", 40), 3)
unittest_print.print_test("add over limit removes oldest", {"b": 20, "c": 30, "d": 40}, cache)

cache = {"a": 1}
hw12.update_with_first_removing(cache, ("b", 2), 1)
unittest_print.print_test("limit one", {"b": 2}, cache)

unittest_print.print_results()
