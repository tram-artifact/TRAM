from __future__ import annotations

# Imports Begin
from src.main.me.lemire.integercompression.IntegerCODEC import IntegerCODEC

# Imports End


class Composition(IntegerCODEC):

    # Class Fields Begin
    F1: "IntegerCODEC" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, f1: "IntegerCODEC", f2: "IntegerCODEC") -> None:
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
