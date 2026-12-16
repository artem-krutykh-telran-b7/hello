import re


def ip_octet_pattern() -> str:
    result = r"(25[0-5]|2[0-4][0-9]|1[0-9][0-9]|[1-9]?[0-9])"
    return result


def is_ip_octet(ip_octet: str) -> bool:
    return re.fullmatch(ip_octet_pattern(), ip_octet) is not None


def ipv4_pattern() -> str:
    octet = ip_octet_pattern()
    result = fr"{octet}(\.{octet}){{3}}"
    return result


def is_ipv4(ip_address: str) -> bool:
    return re.fullmatch(ipv4_pattern(), ip_address) is not None


def mobile_israel_pattern() -> str:
    result = r"(\+972-5[0-9]|05[0-9])-?[0-9]{7}"
    return result


def is_mobile_israel(phone_number: str) -> bool:
    return re.fullmatch(mobile_israel_pattern(), phone_number) is not None
