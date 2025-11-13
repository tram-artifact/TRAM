from __future__ import annotations

# Imports Begin
import numpy as np
import typing
import ctypes

# Imports End


class Simple16WithHardCodes:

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
        oriBlockSize: int,
        oriInputBlock: typing.List[int],
    ) -> int:
        pass

    @staticmethod
    def _s16CompressBackup(
        out: typing.List[int],
        outOffset: int,
        in_: typing.List[int],
        inOffset: int,
        n: int,
        blockSize: int,
        oriBlockSize: int,
        oriInputBlock: typing.List[int],
    ) -> int:
        pass

    @staticmethod
    def _s16Decompress(
        out: list[int], outOffset: int, in_: list[int], inOffset: int, n: int
    ) -> int:
        pass

    @staticmethod
    def _s16DecompressWithIntBufferBackup(
        out: list[int], outOffset: int, value: int, n: int
    ) -> int:
        pass

    @staticmethod
    def _s16DecompressWithIntBuffer(
        out: list[int], outOffset: int, value: int, n: int
    ) -> int:
        pass

    @staticmethod
    def _s16DecompressWithIntBufferWithHardCodes(
        out: list[int], outOffset: int, value: int, n: int
    ) -> int:
        pass

    @staticmethod
    def _s16DecompressWithIntBufferIntegrated(
        out: list[int],
        outOffset: int,
        value: int,
        n: int,
        expPos: list[int],
        oribits: int,
    ) -> int:
        pass

    @staticmethod
    def _s16DecompressWithIntBufferIntegrated2(
        out: list[int],
        outOffset: int,
        value: int,
        n: int,
        expPos: list[int],
        oribits: int,
    ) -> int:
        pass

    @staticmethod
    def _s16DecompressWithIntBufferIntegratedBackup(
        out: list[int],
        outOffset: int,
        value: int,
        n: int,
        expPos: list[int],
        oribits: int,
    ) -> int:
        pass

    @staticmethod
    def _s16DecompressOneNumberWithHardCodes(
        out: typing.List[int], outOffset: int, value: int, numIdx: int
    ) -> int:
        pass

    @staticmethod
    def _s16DecompressOneNumberWithHardCodesIntegrated(
        out: list[int],
        outOffset: int,
        value: int,
        numIdx: int,
        oribits: int,
        expPos: list[int],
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
