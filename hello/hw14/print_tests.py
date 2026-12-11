import hw14
import unittest_print


key = "lmn1$*/a9^%()+-xyz"
text = (
    "  Python is a popular programming language known for clear, readable code."
    "Programs combine instructions, functions,and reusable modules."
    " The standard library offers many features,and community packages add much more."
    " Good code uses clear names,small functions with only one return statement, and tests. "
)
encrypted = hw14.cipher_text(text, key)
unittest_print.print_test("assignment example round trip", text, hw14.decipher_list_text(encrypted, key))

unittest_print.print_test("empty text", [], hw14.cipher_text("", key))
unittest_print.print_test("empty cipher", "", hw14.decipher_list_text([], key))
unittest_print.print_test("short text", "Hi!", hw14.decipher_list_text(hw14.cipher_text("Hi!", key), key))
unittest_print.print_test("leading and trailing spaces", "  hello  ", hw14.decipher_list_text(hw14.cipher_text("  hello  ", key), key))
unittest_print.print_test("all spaces", " " * 40, hw14.decipher_list_text(hw14.cipher_text(" " * 40, key), key))
unittest_print.print_test("marker-like plaintext", "xxx  xxx", hw14.decipher_list_text(hw14.cipher_text("xxx  xxx", key), key))
unittest_print.print_test(
    "binary key",
    "  binary  ",
    hw14.decipher_list_text(hw14.cipher_text("  binary  ", ".-"), ".-"),
)
unittest_print.print_test(
    "key with space as zero digit",
    "space key",
    hw14.decipher_list_text(hw14.cipher_text("space key", " !"), " !"),
)
printable_ascii = "".join(chr(code) for code in range(32, 127))
unittest_print.print_test(
    "all printable ASCII symbols",
    printable_ascii,
    hw14.decipher_list_text(hw14.cipher_text(printable_ascii, key), key),
)

unittest_print.print_results()
