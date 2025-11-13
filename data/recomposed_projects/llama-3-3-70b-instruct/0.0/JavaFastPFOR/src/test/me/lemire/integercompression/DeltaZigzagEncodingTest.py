from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import List

# Imports End


class DeltaZigzagEncodingTest(unittest.TestCase):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def _zigzagEncode(e: "DeltaZigzagEncoding.Encoder", value: int) -> int:
        pass

    @staticmethod
    def _zigzagDecode(d: "DeltaZigzagEncoding.Decoder", value: int) -> int:
        pass

    @staticmethod
    def _checkEncode(
        e: "DeltaZigzagEncoding.Encoder", data: List[int], expected: List[int]
    ) -> None:
        pass

    @staticmethod
    def _checkDecode(
        d: "DeltaZigzagEncoding.Decoder", data: List[int], expected: List[int]
    ) -> None:
        pass

    def checkZigzagEncode_test0_decomposed(self) -> None:
        pass

    def checkZigzagEncode_test1_decomposed(self) -> None:
        pass

    def checkZigzagDecoder_test0_decomposed(self) -> None:
        pass

    def checkZigzagDecoder_test1_decomposed(self) -> None:
        pass

    def checkEncodeSimple_test0_decomposed(self) -> None:
        pass

    def checkEncodeSimple_test1_decomposed(self) -> None:
        pass

    def checkDecodeSimple_test0_decomposed(self) -> None:
        pass

    def checkDecodeSimple_test1_decomposed(self) -> None:
        pass

    def checkSpots_test0_decomposed(self) -> None:
        pass

    def checkSpots_test1_decomposed(self) -> None:
        pass

    # Class Methods End


class SpotChecker:

    # Class Fields Begin
    __encoder: "DeltaZigzagEncoding.Encoder" = None
    __decoder: "DeltaZigzagEncoding.Decoder" = None
    # Class Fields End

    # Class Methods Begin
    def check(self, value: int) -> None:
        pass

    # Class Methods End
