from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import List
import ctypes
from ctypes import c_int
import typing
from typing import Tuple

# Imports End


class ByteLongCODEC(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def compress1(
        self,
        in_: List[int],
        inpos: "IntWrapper",
        inlength: int,
        out: bytes,
        outpos: "IntWrapper",
    ) -> None:
        pass

    def uncompress1(
        self,
        in_: bytes,
        inpos: "IntWrapper",
        inlength: c_int,
        out: list[int],
        outpos: "IntWrapper",
    ) -> None:
        pass

    # Class Methods End
