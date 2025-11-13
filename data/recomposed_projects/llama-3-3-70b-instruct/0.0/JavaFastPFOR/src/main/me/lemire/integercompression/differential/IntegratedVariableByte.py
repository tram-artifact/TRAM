from __future__ import annotations

# Imports Begin
import ctypes
import numpy as np
import mmap
import array
from ctypes import c_int
from src.main.me.lemire.integercompression.differential.IntegratedIntegerCODEC import (
    IntegratedIntegerCODEC,
)
from src.main.me.lemire.integercompression.differential.IntegratedByteIntegerCODEC import (
    IntegratedByteIntegerCODEC,
)
from src.main.me.lemire.integercompression.differential.SkippableIntegratedIntegerCODEC import (
    SkippableIntegratedIntegerCODEC,
)

# Imports End


class IntegratedVariableByte(
    IntegratedIntegerCODEC, IntegratedByteIntegerCODEC, SkippableIntegratedIntegerCODEC
):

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
        in_: np.ndarray,
        inpos: "IntWrapper",
        inlength: int,
        out: np.ndarray,
        outpos: "IntWrapper",
    ) -> None:
        pass

    def compress1(
        self,
        in_: np.ndarray,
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
        out: list[int],
        outpos: "IntWrapper",
    ) -> None:
        pass

    def uncompress1(
        self,
        in_: bytes,
        inpos: "IntWrapper",
        inlength: int,
        out: np.ndarray,
        outpos: "IntWrapper",
    ) -> None:
        pass

    def toString(self) -> str:
        pass

    def headlessCompress(
        self,
        in_: np.ndarray,
        inpos: "IntWrapper",
        inlength: np.int32,
        out: np.ndarray,
        outpos: "IntWrapper",
        initvalue: "IntWrapper",
    ) -> None:
        pass

    def headlessUncompress(
        self,
        in_: list[int],
        inpos: "IntWrapper",
        inlength: ctypes.c_int,
        out: list[int],
        outpos: "IntWrapper",
        num: ctypes.c_int,
        initvalue: "IntWrapper",
    ) -> None:
        pass

    def _makeBuffer(self, sizeInBytes: c_int) -> mmap.mmap:
        pass

    # Class Methods End
