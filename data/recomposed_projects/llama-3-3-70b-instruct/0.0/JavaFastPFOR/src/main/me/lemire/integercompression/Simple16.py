from __future__ import annotations

# Imports Begin
import typing
import numpy as np
from src.main.me.lemire.integercompression.IntegerCODEC import IntegerCODEC
from src.main.me.lemire.integercompression.SkippableIntegerCODEC import (
    SkippableIntegerCODEC,
)

# Imports End


class Simple16(IntegerCODEC, SkippableIntegerCODEC):

    # Class Fields Begin
    __S16_NUMSIZE: int = None
    __S16_BITSSIZE: int = None
    __S16_NUM: list[int] = None
    __S16_BITS: typing.List[typing.List[int]] = None
    __SHIFTED_S16_BITS: np.ndarray = None
    # Class Fields End

    # Class Methods Begin
    def headlessCompress(
        self,
        in_: list[int],
        inpos: "IntWrapper",
        inlength: int,
        out: int,
        outpos: "IntWrapper",
    ) -> None:
        pass

    @staticmethod
    def compressblock(
        out: list[int], outOffset: int, in_: list[int], inOffset: int, n: int
    ) -> int:
        pass

    @staticmethod
    def decompressblock(
        out: list[int], outOffset: int, in_: list[int], inOffset: int, n: int
    ) -> int:
        pass

    def headlessUncompress(
        self,
        in_: list[int],
        inpos: "IntWrapper",
        inlength: int,
        out: list[int],
        outpos: "IntWrapper",
        num: int,
    ) -> None:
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

    def compress0(
        self,
        in_: list[int],
        inpos: "IntWrapper",
        inlength: int,
        out: list[int],
        outpos: "IntWrapper",
    ) -> None:
        pass

    def uncompress0(
        self,
        in_: list[int],
        inpos: "IntWrapper",
        inlength: int,
        out: list[int],
        outpos: "IntWrapper",
    ) -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
