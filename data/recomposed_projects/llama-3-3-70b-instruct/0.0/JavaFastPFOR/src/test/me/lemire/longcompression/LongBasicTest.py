from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import List
import array
import numpy as np
import importlib

# Imports End


class LongBasicTest(unittest.TestCase):

    # Class Fields Begin
    codecs: List[LongCODEC] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __testSpurious(c: "LongCODEC") -> None:
        pass

    @staticmethod
    def __testZeroInZeroOut(c: "LongCODEC") -> None:
        pass

    @staticmethod
    def __testCodec(
        c: "LongCODEC", co: "LongCODEC", data: np.ndarray, max_: int
    ) -> None:
        pass

    def testUnsorted(self, codec: "LongCODEC") -> None:
        pass

    def __testUnsorted2(self, codec: "LongCODEC") -> None:
        pass

    def __testUnsorted3(self, codec: "LongCODEC") -> None:
        pass

    def saulTest_test0_decomposed(self) -> None:
        pass

    def varyingLengthTest_test0_decomposed(self) -> None:
        pass

    def varyingLengthTest2_test0_decomposed(self) -> None:
        pass

    def fastPforTest_test0_decomposed(self) -> None:
        pass

    def fastPfor128Test_test0_decomposed(self) -> None:
        pass

    # Class Methods End
