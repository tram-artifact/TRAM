from __future__ import annotations

# Imports Begin
import unittest
import pytest
import numpy as np
import typing
from typing import List

# Imports End


class TestUtils(unittest.TestCase):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def _dumpIntArray(data: list[int] or np.ndarray, label: str) -> None:
        pass

    @staticmethod
    def _dumpIntArrayAsHex(data: typing.List[int], label: str) -> None:
        pass

    @staticmethod
    def assertSymmetry(codec: "IntegerCODEC") -> None:
        pass

    @staticmethod
    def compress1(codec: "IntegerCODEC", data: List[int]) -> List[int]:
        pass

    @staticmethod
    def _uncompress0(
        codec: "IntegerCODEC", data: List[int], len_: List[int]
    ) -> List[int]:
        pass

    @staticmethod
    def _compress0(codec: "ByteIntegerCODEC", data: np.ndarray) -> bytes:
        pass

    @staticmethod
    def _uncompress1(
        codec: "ByteIntegerCODEC", data: bytes, len_: np.int32
    ) -> np.ndarray:
        pass

    @staticmethod
    def _compressHeadless(codec: "SkippableIntegerCODEC", data: List[int]) -> List[int]:
        pass

    @staticmethod
    def _uncompressHeadless(
        codec: "SkippableIntegerCODEC", data: List[int], len_: List[int]
    ) -> List[int]:
        pass

    def testPacking_test0_decomposed(self) -> None:
        pass

    def testPackingw_test0_decomposed(self) -> None:
        pass

    # Class Methods End
