from __future__ import annotations

# Imports Begin
from decimal import Decimal, getcontext
import ctypes
from functools import total_ordering
from typing import Callable
import random

# Imports End


class RoaringIntPacking:

    # Class Fields Begin
    __TWO_64: int = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def high(id_: ctypes.c_ulong) -> int:
        pass

    @staticmethod
    def low(id_: int) -> int:
        pass

    @staticmethod
    def pack(high: ctypes.c_int, low: ctypes.c_int) -> ctypes.c_ulonglong:
        pass

    @staticmethod
    def highestHigh(signedLongs: bool) -> int:
        pass

    @staticmethod
    def unsignedComparator() -> Callable[[int, int], int]:
        pass

    @staticmethod
    def compareUnsigned(x: ctypes.c_uint, y: ctypes.c_uint) -> ctypes.c_uint:
        pass

    @staticmethod
    def toUnsignedString(l: int) -> str:
        pass

    # Class Methods End
