from __future__ import annotations

# Imports Begin
import typing
from src.main.me.lemire.integercompression.IntegerCODEC import IntegerCODEC

# Imports End


class DeltaZigzagBinaryPacking(IntegerCODEC):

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
        outBuf: list[int],
        outPos: "IntWrapper",
    ) -> None:
        pass

    @staticmethod
    def __pack(
        inBuf: list[int], inOff: int, outBuf: list[int], outOff: int, validBits: int
    ) -> int:
        pass

    @staticmethod
    def __unpack(
        inBuf: list[int], inOff: int, outBuf: list[int], outOff: int, validBits: int
    ) -> int:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
