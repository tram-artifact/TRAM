from __future__ import annotations

# Imports Begin
import numpy as np
import mmap
import array
import typing
from ctypes import c_int
from src.main.me.lemire.integercompression.IntegerCODEC import IntegerCODEC

# Imports End


class DeltaZigzagVariableByte(IntegerCODEC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def toString(self) -> str:
        pass

    def compress0(
        self,
        inBuf: np.ndarray,
        inPos: "IntWrapper",
        inLen: np.int32,
        outBuf: np.ndarray,
        outPos: "IntWrapper",
    ) -> None:
        pass

    def uncompress0(
        self,
        inBuf: list[int],
        inPos: "IntWrapper",
        inLen: int,
        outBuf: typing.List[int],
        outPos: "IntWrapper",
    ) -> None:
        pass

    def _makeBuffer(self, sizeInBytes: c_int) -> mmap.mmap:
        pass

    # Class Methods End
