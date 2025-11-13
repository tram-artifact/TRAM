from __future__ import annotations

# Imports Begin
import numpy as np
from src.main.me.lemire.integercompression.IntegerCODEC import IntegerCODEC
from src.main.me.lemire.integercompression.SkippableIntegerCODEC import (
    SkippableIntegerCODEC,
)

# Imports End


class BinaryPacking(IntegerCODEC, SkippableIntegerCODEC):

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

    def headlessCompress(
        self,
        in_: np.ndarray,
        inpos: "IntWrapper",
        inlength: int,
        out: np.ndarray,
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
