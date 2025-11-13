from __future__ import annotations

# Imports Begin
from src.main.me.lemire.integercompression.SkippableIntegerCODEC import (
    SkippableIntegerCODEC,
)

# Imports End


class SkippableComposition(SkippableIntegerCODEC):

    # Class Fields Begin
    F1: "SkippableIntegerCODEC" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self, f1: "SkippableIntegerCODEC", f2: "SkippableIntegerCODEC"
    ) -> None:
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

    # Class Methods End
