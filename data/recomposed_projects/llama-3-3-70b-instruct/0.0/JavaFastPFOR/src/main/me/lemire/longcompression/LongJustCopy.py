from __future__ import annotations

# Imports Begin
import array
import typing
from src.main.me.lemire.longcompression.LongCODEC import LongCODEC
from src.main.me.lemire.longcompression.SkippableLongCODEC import SkippableLongCODEC

# Imports End


class LongJustCopy(LongCODEC, SkippableLongCODEC):

    # Class Fields Begin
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

    def uncompress1(
        self,
        in_: typing.List[int],
        inpos: "IntWrapper",
        inlength: int,
        out: typing.List[int],
        outpos: "IntWrapper",
    ) -> None:
        pass

    def toString(self) -> str:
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

    def compress0(
        self,
        in_: list[int],
        inpos: "IntWrapper",
        inlength: int,
        out: list[int],
        outpos: "IntWrapper",
    ) -> None:
        pass

    # Class Methods End
