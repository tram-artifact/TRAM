from __future__ import annotations

# Imports Begin
from typing import List
import mmap
import numpy as np
import ctypes
from ctypes import c_int
from src.main.me.lemire.integercompression.IntegerCODEC import IntegerCODEC
from src.main.me.lemire.integercompression.SkippableIntegerCODEC import (
    SkippableIntegerCODEC,
)

# Imports End


class FastPFOR(IntegerCODEC, SkippableIntegerCODEC):

    # Class Fields Begin
    OVERHEAD_OF_EACH_EXCEPT: int = None
    DEFAULT_PAGE_SIZE: int = None
    BLOCK_SIZE: int = None
    pageSize: int = None
    dataTobePacked: List[List[int]] = None
    byteContainer: mmap.mmap = None
    dataPointers: list[int] = None
    freqs: list[int] = None
    bestbbestcexceptmaxb: list[int] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, pagesize: np.int32) -> None:
        pass

    @staticmethod
    def FastPFOR1() -> "FastPFOR":
        pass

    def headlessCompress(
        self,
        in_: ctypes.POINTER(ctypes.c_int),
        inpos: "IntWrapper",
        inlength: int,
        out: ctypes.POINTER(ctypes.c_int),
        outpos: "IntWrapper",
    ) -> None:
        pass

    def __getBestBFromData(self, in_: np.ndarray, pos: int) -> None:
        pass

    def __encodePage(
        self,
        in_: np.ndarray,
        inpos: "IntWrapper",
        thissize: int,
        out: np.ndarray,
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
        mynvalue: int,
    ) -> None:
        pass

    def __decodePage(
        self,
        in_: np.ndarray,
        inpos: "IntWrapper",
        out: np.ndarray,
        outpos: "IntWrapper",
        thissize: int,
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

    def uncompress0(
        self,
        in_: list[int],
        inpos: "IntWrapper",
        inlength: int,
        out: list[int],
        outpos: "IntWrapper",
    ) -> None:
        pass

    def toString(self) -> str:
        pass

    def _makeBuffer(self, sizeInBytes: c_int) -> mmap.mmap:
        pass

    # Class Methods End
