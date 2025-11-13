from __future__ import annotations

# Imports Begin
import typing
import numpy as np
import ctypes
from src.main.me.lemire.integercompression.differential.IntegratedIntegerCODEC import (
    IntegratedIntegerCODEC,
)

# Imports End


class XorBinaryPacking(IntegratedIntegerCODEC):

    # Class Fields Begin
    __BLOCK_LENGTH: int = None
    # Class Fields End

    # Class Methods Begin
    def compress0(
        self,
        inBuf: typing.List[int],
        inPos: "IntWrapper",
        inLen: int,
        outBuf: typing.List[int],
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

    def toString(self) -> str:
        pass

    @staticmethod
    def __xorMaxBits(
        buf: list[int],
        offset: ctypes.c_int,
        length: ctypes.c_int,
        context: ctypes.c_int,
    ) -> ctypes.c_int:
        pass

    @staticmethod
    def __xorPack(
        inBuf: list[int],
        inOff: int,
        outBuf: list[int],
        outOff: int,
        validBits: int,
        context: int,
        work: list[int],
    ) -> int:
        pass

    @staticmethod
    def __xorUnpack(
        inBuf: list[int],
        inOff: int,
        outBuf: list[int],
        outOff: int,
        validBits: int,
        context: int,
        work: list[int],
    ) -> int:
        pass

    # Class Methods End
