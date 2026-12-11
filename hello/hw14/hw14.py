from itertools import batched


ASCII_PRINTABLE = "".join(chr(code) for code in range(32, 127))
PART_PERCENT = 5
PART_MARKER = "xxx"


def __get_digit_number(symbol: str, key: str) -> int:
    return key.index(symbol)


def __get_digit_symbol(digit: int, key: str) -> str:
    return key[digit]


def __num_to_str(number: int, key: str) -> str:
    result = __get_digit_symbol(0, key) if number == 0 else ""

    while number > 0:
        number, digit = divmod(number, len(key))
        result = __get_digit_symbol(digit, key) + result

    return result


def __str_to_num(string: str, key: str) -> int:
    result = 0

    for symbol in string:
        result = result * len(key) + __get_digit_number(symbol, key)

    return result


def __get_list_parts(text: str) -> list[str]:
    part_length = PART_PERCENT * len(text) // 100
    if part_length < 1:
        part_length = 1
    result = ["".join(part) for part in batched(text, part_length)]
    return result


def __get_list_numbers(text: str) -> list[int]:
    parts = __get_list_parts(text)
    # Non-space markers preserve leading and trailing spaces in each part.
    result = [
        __str_to_num(f"{PART_MARKER}{part}{PART_MARKER}", ASCII_PRINTABLE)
        for part in parts
    ]
    return result


def __get_list_ciphers(numbers: list[int], key: str) -> list[str]:
    result = [__num_to_str(number, key) for number in numbers]
    return result


def __decipher_list_ciphers(list_ciphers: list[str], key: str) -> list[int]:
    result = [__str_to_num(cipher, key) for cipher in list_ciphers]
    return result


def __decode_list_parts(code_numbers: list[int]) -> list[str]:
    parts = [__num_to_str(code, ASCII_PRINTABLE) for code in code_numbers]
    result = [
        part[len(PART_MARKER):-len(PART_MARKER)]
        for part in parts
    ]
    return result


def cipher_text(plain_text: str, key: str) -> list[str]:
    if len(key) < 2:
        raise ValueError("key must contain at least two symbols")

    code_numbers = __get_list_numbers(plain_text)
    result = __get_list_ciphers(code_numbers, key)
    return result


def decipher_list_text(list_text: list[str], key: str) -> str:
    if len(key) < 2:
        raise ValueError("key must contain at least two symbols")

    numbers = __decipher_list_ciphers(list(list_text), key)
    parts = __decode_list_parts(numbers)
    result = "".join(parts)
    return result
