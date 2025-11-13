from __future__ import annotations

# Imports Begin
from abc import ABC
import array
import typing

# Imports End


class SkippableLongCODEC(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def headlessCompress(
        self,
        in_: list[int],
        inpos: "IntWrapper",
        inlength: int,
        out: typing.List[int],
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

    # Class Methods End
