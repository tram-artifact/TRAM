from __future__ import annotations

# Imports Begin
import numpy as np
import typing
import ctypes

# Imports End


class PForDelta:

    # Class Fields Begin
    __POSSIBLE_B: list[int] = None
    __MAX_BITS: int = None
    __HEADER_NUM: int = None
    __HEADER_SIZE: int = None
    __MASK: list[int] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def compressOneBlockOpt(inBlock: list[int], blockSize: int) -> list[int]:
        pass

    @staticmethod
    def decompressOneBlock(
        outBlock: list[int], inBlock: list[int], blockSize: int
    ) -> int:
        pass

    @staticmethod
    def estimateCompressedSize(inputBlock: list[int], bits: int, blockSize: int) -> int:
        pass

    @staticmethod
    def checkBigNumbers(inputBlock: list[int], bits: int, blockSize: int) -> bool:
        pass

    @staticmethod
    def compressOneBlock(
        inputBlock: np.ndarray, bits: int, blockSize: int
    ) -> np.ndarray:
        pass

    @staticmethod
    def decompressBBitSlots(
        outDecompSlots: list[int], inCompBlock: list[int], blockSize: int, bits: int
    ) -> int:
        pass

    @staticmethod
    def __compressBlockByS16(
        outCompBlock: list[int],
        outStartOffsetInBits: int,
        inBlock: list[int],
        blockSize: int,
    ) -> int:
        pass

    @staticmethod
    def decompressBlockByS16(
        outDecompBlock: list[int],
        inCompBlock: list[int],
        inStartOffsetInBits: int,
        blockSize: int,
    ) -> int:
        pass

    @staticmethod
    def writeBits(
        out: typing.List[int],
        val: ctypes.c_int,
        outOffset: ctypes.c_int,
        bits: ctypes.c_int,
    ) -> None:
        pass

    @staticmethod
    def decompressBBitSlotsWithHardCodes(
        decompressedSlots: list[int], compBlock: list[int], blockSize: int, bits: int
    ) -> int:
        pass

    @staticmethod
    def readBits(
        in_: typing.List[int], inOffset: ctypes.c_int, bits: ctypes.c_int
    ) -> ctypes.c_int:
        pass

    # Class Methods End
