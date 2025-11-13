from __future__ import annotations

# Imports Begin
import ctypes
import numpy as np
import mmap
import array
import typing
from ctypes import c_int
from src.main.me.lemire.integercompression.IntegerCODEC import IntegerCODEC
from src.main.me.lemire.integercompression.ByteIntegerCODEC import ByteIntegerCODEC
from src.main.me.lemire.integercompression.SkippableIntegerCODEC import (
    SkippableIntegerCODEC,
)

# Imports End


class VariableByte(IntegerCODEC, ByteIntegerCODEC, SkippableIntegerCODEC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __extract7bits(i: int, val: int) -> ctypes.c_byte:
        pass

    @staticmethod
    def __extract7bitsmaskless(i: int, val: int) -> ctypes.c_byte:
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
        in_: np.ndarray,
        inpos: "IntWrapper",
        inlength: np.int32,
        out: np.ndarray,
        outpos: "IntWrapper",
    ) -> None:
        pass

    def compress1(
        self,
        in_: typing.List[int],
        inpos: "IntWrapper",
        inlength: int,
        out: bytes,
        outpos: "IntWrapper",
    ) -> None:
        pass

    def uncompress0(
        self,
        in_: list[int],
        inpos: "IntWrapper",
        inlength: ctypes.c_int,
        out: np.ndarray,
        outpos: "IntWrapper",
    ) -> None:
        pass

    def uncompress1(
        self,
        in_: bytes,
        inpos: "IntWrapper",
        inlength: np.int32,
        out: list[int],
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

    def _makeBuffer(self, sizeInBytes: c_int) -> mmap.mmap:
        pass

    # Class Methods End
