from __future__ import annotations

# Imports Begin
import ctypes
import numpy as np
import mmap
import array
from ctypes import c_int
from src.main.me.lemire.longcompression.LongCODEC import LongCODEC
from src.main.me.lemire.longcompression.ByteLongCODEC import ByteLongCODEC
from src.main.me.lemire.longcompression.SkippableLongCODEC import SkippableLongCODEC

# Imports End


class LongVariableByte(LongCODEC, ByteLongCODEC, SkippableLongCODEC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __extract7bits(i: int, val: int) -> ctypes.c_byte:
        pass

    @staticmethod
    def __extract7bitsmaskless(i: int, val: int) -> int:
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

    def headlessCompress(
        self,
        in_: np.ndarray[np.int64],
        inpos: "IntWrapper",
        inlength: int,
        out: np.ndarray[np.int64],
        outpos: "IntWrapper",
    ) -> None:
        pass

    def compress1(
        self,
        in_: list[int],
        inpos: "IntWrapper",
        inlength: int,
        out: bytes,
        outpos: "IntWrapper",
    ) -> None:
        pass

    def toString(self) -> str:
        pass

    def headlessUncompress(
        self,
        in_: np.ndarray,
        inpos: "IntWrapper",
        inlength: int,
        out: np.ndarray,
        outpos: "IntWrapper",
        num: int,
    ) -> None:
        pass

    def _makeBuffer(self, sizeInBytes: c_int) -> mmap.mmap:
        pass

    # Class Methods End
