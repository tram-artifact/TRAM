from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import List

# Imports End


class SkippableIntegerCODEC(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def headlessCompress(
        self,
        in_: List[int],
        inpos: "IntWrapper",
        inlength: List[int],
        out: List[int],
        outpos: "IntWrapper",
    ) -> None:
        pass

    def headlessUncompress(
        self,
        in_: List[int],
        inpos: "IntWrapper",
        inlength: List[int],
        out: list[int],
        outpos: "IntWrapper",
        num: List[int],
    ) -> None:
        pass

    # Class Methods End
