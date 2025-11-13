from __future__ import annotations

# Imports Begin
from src.main.me.lemire.integercompression.differential.SkippableIntegratedIntegerCODEC import (
    SkippableIntegratedIntegerCODEC,
)

# Imports End


class SkippableIntegratedComposition(SkippableIntegratedIntegerCODEC):

    # Class Fields Begin
    F1: "SkippableIntegratedIntegerCODEC" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        f1: "SkippableIntegratedIntegerCODEC",
        f2: "SkippableIntegratedIntegerCODEC",
    ) -> None:
        pass

    def toString(self) -> str:
        pass

    def headlessCompress(
        self,
        in_: list[int],
        inpos: "IntWrapper",
        inlength: int,
        out: list[int],
        outpos: "IntWrapper",
        initvalue: "IntWrapper",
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
        initvalue: "IntWrapper",
    ) -> None:
        pass

    # Class Methods End
