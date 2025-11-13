from __future__ import annotations

# Imports Begin
import ctypes
import re
from typing import Union
from typing import List

# Imports End


class InetAddressValidator:

    # Class Fields Begin
    __IPV4_MAX_OCTET_VALUE: int = None
    __MAX_UNSIGNED_SHORT: ctypes.c_uint16 = None
    __BASE_16: int = None
    __serialVersionUID: int = None
    __IPV4_REGEX: str = None
    __IPV6_MAX_HEX_GROUPS: int = None
    __IPV6_MAX_HEX_DIGITS_PER_GROUP: int = None
    __VALIDATOR: "InetAddressValidator" = None
    __ipv4Validator: "RegexValidator" = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def getInstance() -> "InetAddressValidator":
        pass

    def isValid(self, inetAddress: str) -> bool:
        pass

    def isValidInet4Address(self, inet4Address: str) -> bool:
        pass

    def isValidInet6Address(self, inet6Address: str) -> bool:
        pass

    # Class Methods End
