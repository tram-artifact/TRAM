from __future__ import annotations

# Imports Begin
import numpy as np

# Imports End


class S16:

    # Class Fields Begin
    __S16_NUMSIZE: int = None
    __S16_BITSSIZE: int = None
    __S16_NUM: list[int] = None
    __S16_BITS: list[list[int]] = None
    __SHIFTED_S16_BITS: np.ndarray = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def compress(
        in_: list[int], currentPos: int, inlength: int, out: int, tmpoutpos: int
    ) -> int:
        pass

    @staticmethod
    def estimatecompress(in_: list[int], currentPos: int, inlength: int) -> int:
        pass

    @staticmethod
    def compressblock(
        out: list[int], outOffset: int, in_: list[int], inOffset: int, n: int
    ) -> int:
        pass

    @staticmethod
    def __fakecompressblock(in_: list[int], inOffset: int, n: int) -> int:
        pass

    @staticmethod
    def decompressblock(
        out: list[int], outOffset: int, in_: list[int], inOffset: int, n: int
    ) -> int:
        pass

    @staticmethod
    def uncompress(
        in_: list[int],
        tmpinpos: int,
        inlength: int,
        out: list[int],
        currentPos: int,
        outlength: int,
    ) -> None:
        pass

    @staticmethod
    def __shiftme(x: list[list[int]]) -> list[list[int]]:
        pass

    # Class Methods End
