from __future__ import annotations

# Imports Begin
from src.main.me.lemire.integercompression.differential.IntegratedIntegerCODEC import (
    IntegratedIntegerCODEC,
)
from src.main.me.lemire.integercompression.differential.SkippableIntegratedIntegerCODEC import (
    SkippableIntegratedIntegerCODEC,
)

# Imports End


class IntegratedBinaryPacking(IntegratedIntegerCODEC, SkippableIntegratedIntegerCODEC):

    # Class Fields Begin
    BLOCK_SIZE: int = None
    # Class Fields End

    # Class Methods Begin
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
