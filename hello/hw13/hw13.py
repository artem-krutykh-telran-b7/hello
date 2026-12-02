def __shift_text(text: str, shift: int) -> str:
    result = ""
    for symbol in text:
        code = ord(symbol) - 32
        shifted_code = (code + shift) % 95 + 32
        result += chr(shifted_code)
    return result


def cipher_shift(plain_text: str, shift: int) -> str:
    result = __shift_text(plain_text, shift)
    return result


def decipher_shift(cipher_text: str, shift: int) -> str:
    result = __shift_text(cipher_text, -shift)
    return result
