from functools import reduce
from itertools import islice


def __get_occurrences_dict(strings: list[str]) -> dict[str, int]:
    result: dict[str, int] = {}
    for string in strings:
        count = result.get(string, 0)
        result[string] = count + 1
    return result


def __get_sorted_occurrence_tuples(strings: list[str]) -> list[tuple[str, int]]:
    occurrences = __get_occurrences_dict(strings)
    result = sorted(occurrences.items(), key=lambda item: (-item[1], item[0]))
    return result


def minMaxAvg(numbers: list[int]) -> dict[str, int]:
    result: dict[str, int] = {}

    if len(numbers) > 0:
        initial = {"min": numbers[0], "max": numbers[0], "sum": 0}
        result = reduce(
            lambda values, number: {
                "min": min(values["min"], number),
                "max": max(values["max"], number),
                "sum": values["sum"] + number,
            },
            numbers,
            initial,
        )
        average = result["sum"] / len(numbers)
        if average >= 0:
            result["avg"] = int(average + 0.5)
        else:
            result["avg"] = int(average - 0.5)
        del result["sum"]

    return result


def get_occurrences_counts(strings: list[str]) -> list[str]:
    occurrence_tuples = __get_sorted_occurrence_tuples(strings)
    result = [f"{item[0]}=>{item[1]}" for item in occurrence_tuples]
    return result


def get_counts_strings(strings: list[str]) -> dict[int, list[str]]:
    occurrence_tuples = __get_sorted_occurrence_tuples(strings)
    result: dict[int, list[str]] = {}

    for string, count in occurrence_tuples:
        result.setdefault(count, []).append(string)

    return result


def update_with_first_removing[K, V](
    cache: dict[K, V],
    entry: tuple[K, V],
    limit: int,
) -> None:
    is_new_entry = entry[0] not in cache
    cache.update({entry[0]: entry[1]})
    if is_new_entry and len(cache) > limit:
        del cache[next(islice(cache, 1))]
