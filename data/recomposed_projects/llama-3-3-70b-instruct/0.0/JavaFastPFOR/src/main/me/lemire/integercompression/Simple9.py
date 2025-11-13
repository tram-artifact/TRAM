from __future__ import annotations

# Imports Begin
import typing
import numpy as np
from src.main.me.lemire.integercompression.IntegerCODEC import IntegerCODEC
from src.main.me.lemire.integercompression.SkippableIntegerCODEC import (
    SkippableIntegerCODEC,
)

# Imports End


class Simple9(IntegerCODEC, SkippableIntegerCODEC):

    # Class Fields Begin
    __bitLength: int = None
    __codeNum: list[int] = None
    # Class Fields End

    # Class Methods Begin
    def headlessCompress(
        self,
        in_: typing.List[int],
        inpos: "IntWrapper",
        inlength: int,
        out: int,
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
        outlength: int,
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
