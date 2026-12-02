import hw13
import unittest_print


unittest_print.print_test("empty text", "", hw13.cipher_shift("", 1))
unittest_print.print_test("positive shift by one", "ifmmp", hw13.cipher_shift("hello", 1))
unittest_print.print_test("negative shift by one", "gdkkn", hw13.cipher_shift("hello", -1))
unittest_print.print_test("cipher wraps at upper boundary", " ", hw13.cipher_shift("~", 1))
unittest_print.print_test("cipher wraps at lower boundary", "~", hw13.cipher_shift(" ", -1))

unittest_print.print_test("large positive shift", "s", hw13.cipher_shift("A", 1000))
unittest_print.print_test("large negative shift", "n", hw13.cipher_shift("A", -1000))
unittest_print.print_test("shift by full character range", "A", hw13.cipher_shift("A", 95))

unittest_print.print_test("decipher positive shift", "hello", hw13.decipher_shift("ifmmp", 1))
unittest_print.print_test("decipher negative shift", "hello", hw13.decipher_shift("gdkkn", -1))
unittest_print.print_test("decipher wraps at lower boundary", "~", hw13.decipher_shift(" ", 1))
unittest_print.print_test("decipher wraps at upper boundary", " ", hw13.decipher_shift("~", -1))
unittest_print.print_test("decipher large positive shift", "A", hw13.decipher_shift("s", 1000))
unittest_print.print_test("decipher large negative shift", "A", hw13.decipher_shift("n", -1000))

text = "Hello, World! ~}"
cipher_text = hw13.cipher_shift(text, 1000)
unittest_print.print_test(
    "cipher and decipher are inverse",
    text,
    hw13.decipher_shift(cipher_text, 1000),
)

unittest_print.print_results()
