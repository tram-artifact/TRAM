from __future__ import annotations

# Imports Begin
import array
from src.main.me.lemire.longcompression.LongCODEC import LongCODEC

# Imports End


class LongComposition(LongCODEC):

    # Class Fields Begin
    F1: "LongCODEC" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, f1: "LongCODEC", f2: "LongCODEC") -> None:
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

    def uncompress1(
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
