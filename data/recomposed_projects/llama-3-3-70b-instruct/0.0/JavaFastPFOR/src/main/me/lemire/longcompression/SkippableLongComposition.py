from __future__ import annotations

# Imports Begin
import array
from src.main.me.lemire.longcompression.SkippableLongCODEC import SkippableLongCODEC

# Imports End


class SkippableLongComposition(SkippableLongCODEC):

    # Class Fields Begin
    F1: "SkippableLongCODEC" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, f1: "SkippableLongCODEC", f2: "SkippableLongCODEC") -> None:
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
