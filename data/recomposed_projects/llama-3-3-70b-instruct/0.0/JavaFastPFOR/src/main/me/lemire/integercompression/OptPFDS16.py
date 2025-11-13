from __future__ import annotations

# Imports Begin
import numpy as np
import typing
from src.main.me.lemire.integercompression.IntegerCODEC import IntegerCODEC
from src.main.me.lemire.integercompression.SkippableIntegerCODEC import (
    SkippableIntegerCODEC,
)

# Imports End


class OptPFDS16(IntegerCODEC, SkippableIntegerCODEC):

    # Class Fields Begin
    BLOCK_SIZE: int = None
    exceptbuffer: np.ndarray = None
    __bits: list[int] = None
    __invbits: list[int] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def headlessCompress(
        self,
        in_: list[int],
        inpos: "IntWrapper",
        inlength: int,
        out: list[int],
        outpos: "IntWrapper",
    ) -> None:
        pass

    def __getBestBFromData(
        self,
        in_: typing.List[int],
        pos: int,
        bestb: "IntWrapper",
        bestexcept: "IntWrapper",
    ) -> None:
        pass

    def __encodePage(
        self,
        in_: np.ndarray,
        inpos: "IntWrapper",
        thissize: int,
        out: np.ndarray,
        outpos: "IntWrapper",
    ) -> None:
        pass

    def headlessUncompress(
        self,
        in_: list[int],
        inpos: "IntWrapper",
        inlength: int,
        out: list[int],
        outpos: "IntWrapper",
        mynvalue: int,
    ) -> None:
        pass

    def __decodePage(
        self,
        in_: list[int],
        inpos: "IntWrapper",
        out: list[int],
        outpos: "IntWrapper",
        thissize: int,
    ) -> None:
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
