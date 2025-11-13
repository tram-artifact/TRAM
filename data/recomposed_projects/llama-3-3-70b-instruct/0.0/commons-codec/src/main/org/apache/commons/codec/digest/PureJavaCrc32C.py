from __future__ import annotations

# Imports Begin
import numpy as np
import ctypes

# Imports End


class PureJavaCrc32C:

    # Class Fields Begin
    __T8_0_start: int = None
    __T8_1_start: int = None
    __T8_2_start: int = None
    __T8_3_start: int = None
    __T8_4_start: int = None
    __T8_5_start: int = None
    __T8_6_start: int = None
    __T8_7_start: int = None
    __T: np.ndarray = None
    __crc: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def getValue(self) -> ctypes.c_ulong:
        pass

    def reset(self) -> None:
        pass

    def update0(self, b: bytes, off: int, len_: int) -> None:
        pass

    def update1(self, b: int) -> None:
        pass

    # Class Methods End
