from __future__ import annotations

# Imports Begin
import sys
import numpy as np
import math
import ctypes

# Imports End


class Util:

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def _smallerorequalthan(x: int, y: int) -> bool:
        pass

    @staticmethod
    def maxbits(i: list[int], pos: int, length: int) -> int:
        pass

    @staticmethod
    def _maxbits32(i: list[int], pos: int) -> int:
        pass

    @staticmethod
    def maxdiffbits(initoffset: int, i: list[int], pos: int, length: int) -> int:
        pass

    @staticmethod
    def bits(i: int) -> int:
        pass

    @staticmethod
    def _packsize(num: int, b: int) -> int:
        pass

    @staticmethod
    def _pack(
        outputarray: list[int],
        arraypos: int,
        data: list[int],
        datapos: int,
        num: int,
        b: int,
    ) -> int:
        pass

    @staticmethod
    def _unpack(
        sourcearray: list[int],
        arraypos: ctypes.c_int,
        data: list[int],
        datapos: int,
        num: ctypes.c_int,
        b: int,
    ) -> int:
        pass

    @staticmethod
    def _packsizew(num: int, b: int) -> int:
        pass

    @staticmethod
    def _packw(
        outputarray: list[int],
        arraypos: ctypes.c_int,
        data: list[int],
        num: int,
        b: ctypes.c_int,
    ) -> ctypes.c_int:
        pass

    @staticmethod
    def _unpackw(
        sourcearray: list[int], arraypos: int, data: list[int], num: int, b: int
    ) -> int:
        pass

    @staticmethod
    def greatestMultiple(value: int, factor: int) -> int:
        pass

    # Class Methods End
