from __future__ import annotations

# Imports Begin
import numpy as np
from typing import List
import typing
import array
import ctypes

# Imports End


class LCPForDelta:

    # Class Fields Begin
    __POSSIBLE_B: list[int] = None
    __POSSIBLE_B_BITS: int = None
    __MAX_BITS: int = None
    __HEADER_NUM: int = None
    __HEADER_SIZE: int = None
    __MASK: list[int] = None
    __compBuffer: list[int] = None
    # Class Fields End

    # Class Methods Begin
    def _getCompBuffer(self) -> list[int]:
        pass

    def _setCompBuffer(self, buffer: List[int]) -> None:
        pass

    def compress(self, inBlock: list[int], blockSize: int) -> int:
        pass

    def compressOneBlockCore(
        self, inputBlock: np.ndarray, blockSize: int, bits: int
    ) -> int:
        pass

    def _compressOneBlockCore2(
        self, inputBlock: np.ndarray, blockSize: int, bits: int
    ) -> int:
        pass

    @staticmethod
    def decompressOneBlock(
        decompBlock: list[int], inBlock: list[int], blockSize: int
    ) -> None:
        pass

    @staticmethod
    def _decompressOneBlockWithSize(
        decompBlock: np.ndarray,
        inBlock: list[int],
        blockSize: int,
        expPosBuffer: np.ndarray,
        expHighBitsBuffer: list[int],
        inBlockLen: int,
    ) -> None:
        pass

    @staticmethod
    def _decompressOneBlockWithSizeWithIntBuffer(
        decompBlock: np.ndarray,
        inBlock: array.array,
        blockSize: int,
        expPosBuffer: np.ndarray,
        expHighBitsBuffer: np.ndarray,
        inBlockLen: int,
    ) -> None:
        pass

    @staticmethod
    def estimateCompressedSize(inputBlock: list[int], blockSize: int, bits: int) -> int:
        pass

    @staticmethod
    def checkBigNumbers(inputBlock: list[int], blockSize: int, bits: int) -> bool:
        pass

    @staticmethod
    def decompressBBitSlots(
        outDecompSlots: list[int], inCompBlock: list[int], blockSize: int, bits: int
    ) -> int:
        pass

    @staticmethod
    def _decompressBBitSlotsWithHardCodes(
        outDecompSlots: list[int] or np.ndarray,
        inCompBlock: list[int] or np.ndarray,
        blockSize: int,
        bits: int,
    ) -> int:
        pass

    @staticmethod
    def _decompressBBitSlotsWithHardCodesWithIntBuffer(
        outDecompSlots: List[int], inCompBlock: array.array, blockSize: int, bits: int
    ) -> int:
        pass

    @staticmethod
    def __compressBlockByS16(
        outCompBlock: list[int],
        outStartOffsetInBits: int,
        inBlock: list[int],
        blockSize: int,
        oriBlockSize: int,
        oriInputBlock: list[int],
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
    def _decompressBlockByS16WithIntBuffer(
        outDecompBlock: np.ndarray, inCompBlock: array.array, blockSize: int
    ) -> None:
        pass

    @staticmethod
    def _decompressBlockByS16WithIntBufferIntegrated(
        outDecompBlock: np.ndarray,
        inCompBlock: array.array,
        blockSize: int,
        expPosBuffer: np.ndarray,
        oribits: int,
    ) -> None:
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
    def readBits(
        in_: typing.List[int], inOffset: ctypes.c_int, bits: ctypes.c_int
    ) -> ctypes.c_int:
        pass

    @staticmethod
    def _readBitsWithBuffer(
        in_: typing.List[int], inOffset: ctypes.c_int, bits: ctypes.c_int
    ) -> ctypes.c_int:
        pass

    # Class Methods End
