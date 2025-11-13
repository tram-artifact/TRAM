from __future__ import annotations

# Imports Begin
from src.main.me.lemire.integercompression.IntegerCODEC import IntegerCODEC
from src.main.me.lemire.integercompression.SkippableIntegerCODEC import (
    SkippableIntegerCODEC,
)
from typing import List
import numpy as np
import typing
from ctypes import c_int
import mmap

# Imports End


class VectorFastPFOR(IntegerCODEC, SkippableIntegerCODEC):

    # Class Fields Begin
    __OVERHEAD_OF_EACH_EXCEPT: int = None
    DEFAULT_PAGE_SIZE: int = None
    BLOCK_SIZE: int = None
    __INTS_PER_BLOCK: int = None
    __pageSize: int = None
    __dataTobePacked: List[List[int]] = None
    __exceptData: list[int] = None
    __dataPointers: list[int] = None
    __freqs: list[int] = None
    __bem: bytes = None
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

    def __getBestBitSize(self, in_: np.ndarray, pos: int, index: int) -> None:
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

    def __loadMetaData(
        self, in_: typing.List[int], inexcept: int, bytesize: int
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
