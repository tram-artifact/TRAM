from __future__ import annotations

# Imports Begin
from src.main.me.lemire.integercompression.SkippableIntegerCODEC import (
    SkippableIntegerCODEC,
)
from src.main.me.lemire.integercompression.IntegerCODEC import IntegerCODEC

# Imports End


class Kamikaze(SkippableIntegerCODEC, IntegerCODEC):

    # Class Fields Begin
    __BLOCK_SIZE: int = None
    # Class Fields End

    # Class Methods Begin
    def headlessCompress(
        self,
        in_: list[int],
        inpos: "IntWrapper",
        inlength: int,
        out: list[int],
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
        num: int,
    ) -> None:
        pass

    def toString(self) -> str:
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

    # Class Methods End
