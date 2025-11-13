from __future__ import annotations

# Imports Begin
import unittest
import pytest
import numpy as np
import array
from typing import Union
import ctypes

# Imports End


class LongTestUtils:

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def _dumpIntArray(data: list[int], label: str) -> None:
        pass

    @staticmethod
    def _dumpIntArrayAsHex(data: list[int], label: str) -> None:
        pass

    @staticmethod
    def assertSymmetry(codec: "LongCODEC") -> None:
        pass

    @staticmethod
    def _compress1(codec: "LongCODEC", data: np.ndarray) -> np.ndarray:
        pass

    @staticmethod
    def _uncompress0(codec: "LongCODEC", data: np.ndarray, len_: int) -> np.ndarray:
        pass

    @staticmethod
    def _compress0(codec: "ByteLongCODEC", data: np.ndarray) -> bytes:
        pass

    @staticmethod
    def _uncompress1(codec: "ByteLongCODEC", data: bytes, len_: int) -> np.ndarray:
        pass

    @staticmethod
    def _compressHeadless(codec: "SkippableLongCODEC", data: np.ndarray) -> np.ndarray:
        pass

    @staticmethod
    def _uncompressHeadless(
        codec: "SkippableLongCODEC", data: np.ndarray, len_: int
    ) -> np.ndarray:
        pass

    @staticmethod
    def longToBinaryWithLeading(l: ctypes.c_long) -> str:
        pass

    # Class Methods End
