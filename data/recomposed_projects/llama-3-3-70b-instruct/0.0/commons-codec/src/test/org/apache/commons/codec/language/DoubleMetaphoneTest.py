from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import List
import io

# Imports End


class DoubleMetaphoneTest(unittest.TestCase):

    # Class Fields Begin
    __FIXTURE: list[list[str]] = None
    __MATCHES: list[list[str]] = None
    # Class Fields End

    # Class Methods Begin
    def __assertDoubleMetaphone(self, expected: str, source: str) -> None:
        pass

    def assertDoubleMetaphoneAlt(self, expected: str, source: str) -> None:
        pass

    def _createStringEncoder(self) -> "DoubleMetaphone":
        pass

    def doubleMetaphoneEqualTest(
        self, pairs: List[List[str]], useAlternate: bool
    ) -> None:
        pass

    def doubleMetaphoneNotEqualTest(self, alternate: bool) -> None:
        pass

    def validateFixture(self, pairs: List[List[str]]) -> None:
        pass

    def testCCedilla_test0_decomposed(self) -> None:
        pass

    def testCCedilla_test1_decomposed(self) -> None:
        pass

    def testCodec184_test0_decomposed(self) -> None:
        pass

    def testCodec184_test1_decomposed(self) -> None:
        pass

    def testCodec184_test2_decomposed(self) -> None:
        pass

    def testCodec184_test3_decomposed(self) -> None:
        pass

    def testCodec184_test4_decomposed(self) -> None:
        pass

    def testCodec184_test5_decomposed(self) -> None:
        pass

    def testDoubleMetaphone_test0_decomposed(self) -> None:
        pass

    def testDoubleMetaphone_test1_decomposed(self) -> None:
        pass

    def testEmpty_test0_decomposed(self) -> None:
        pass

    def testEmpty_test1_decomposed(self) -> None:
        pass

    def testEmpty_test2_decomposed(self) -> None:
        pass

    def testEmpty_test3_decomposed(self) -> None:
        pass

    def testEmpty_test4_decomposed(self) -> None:
        pass

    def testEmpty_test5_decomposed(self) -> None:
        pass

    def testEmpty_test6_decomposed(self) -> None:
        pass

    def testEmpty_test7_decomposed(self) -> None:
        pass

    def testIsDoubleMetaphoneEqualBasic_test0_decomposed(self) -> None:
        pass

    def testIsDoubleMetaphoneEqualBasic_test1_decomposed(self) -> None:
        pass

    def testIsDoubleMetaphoneEqualExtended2_test0_decomposed(self) -> None:
        pass

    def testIsDoubleMetaphoneEqualExtended3_test0_decomposed(self) -> None:
        pass

    def testIsDoubleMetaphoneEqualExtended3_test1_decomposed(self) -> None:
        pass

    def testIsDoubleMetaphoneEqualExtended3_test2_decomposed(self) -> None:
        pass

    def testIsDoubleMetaphoneEqualExtended3_test3_decomposed(self) -> None:
        pass

    def testIsDoubleMetaphoneEqualExtended3_test4_decomposed(self) -> None:
        pass

    def testIsDoubleMetaphoneEqualWithMATCHES_test0_decomposed(self) -> None:
        pass

    def testIsDoubleMetaphoneEqualWithMATCHES_test1_decomposed(self) -> None:
        pass

    def testIsDoubleMetaphoneNotEqual_test0_decomposed(self) -> None:
        pass

    def testNTilde_test0_decomposed(self) -> None:
        pass

    def testNTilde_test1_decomposed(self) -> None:
        pass

    def testSetMaxCodeLength_test0_decomposed(self) -> None:
        pass

    def testSetMaxCodeLength_test1_decomposed(self) -> None:
        pass

    def testSetMaxCodeLength_test2_decomposed(self) -> None:
        pass

    def testSetMaxCodeLength_test3_decomposed(self) -> None:
        pass

    def testSetMaxCodeLength_test4_decomposed(self) -> None:
        pass

    def testSetMaxCodeLength_test5_decomposed(self) -> None:
        pass

    # Class Methods End
