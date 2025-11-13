from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import List

# Imports End


class IntegerCODEC(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def compress0(
        self,
        in_: List[int],
        inpos: "IntWrapper",
        inlength: int,
        out: List[int],
        outpos: "IntWrapper",
    ) -> None:
        pass

    def uncompress0(
        self,
        in_: List[int],
        inpos: "IntWrapper",
        inlength: List[int],
        out: List[int],
        outpos: "IntWrapper",
    ) -> None:
        pass

    # Class Methods End
