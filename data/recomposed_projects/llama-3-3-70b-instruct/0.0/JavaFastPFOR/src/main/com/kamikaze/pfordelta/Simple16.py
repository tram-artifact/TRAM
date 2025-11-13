from __future__ import annotations

# Imports Begin
import numpy as np
import typing
import ctypes

# Imports End


class Simple16:

    # Class Fields Begin
    __S16_NUMSIZE: int = None
    __S16_BITSSIZE: int = None
    __S16_NUM: list[int] = None
    __S16_BITS: np.ndarray = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def s16Compress(
        out: typing.List[int],
        outOffset: int,
        in_: typing.List[int],
        inOffset: int,
        n: int,
        blockSize: int,
    ) -> int:
        pass

    @staticmethod
    def s16Decompress(
        out: list[int], outOffset: int, in_: list[int], inOffset: int, n: int
    ) -> int:
        pass

    @staticmethod
    def __readBitsForS16(
        in_: list[int],
        inIntOffset: ctypes.c_int,
        inWithIntOffset: ctypes.c_int,
        bits: ctypes.c_int,
    ) -> ctypes.c_int:
        pass

    # Class Methods End
