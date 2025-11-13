from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import Set
import re
import locale
from typing import List

# Imports End


class ColognePhoneticTest(unittest.TestCase):

    # Class Fields Begin
    __TESTSET: Set[str] = None
    __MATCHES: str = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __hasTestCase(re: str) -> bool:
        pass

    @staticmethod
    def finishTests() -> None:
        pass

    def checkEncoding(self, expected: str, source: str) -> None:
        pass

    def _createStringEncoder(self) -> "ColognePhonetic":
        pass

    @staticmethod
    def main(args: str) -> None:
        pass

    def testCanFail_test0_decomposed(self) -> None:
        pass

    def testAabjoe_test0_decomposed(self) -> None:
        pass

    def testAaclan_test0_decomposed(self) -> None:
        pass

    def testAychlmajrForCodec122_test0_decomposed(self) -> None:
        pass

    def testEdgeCases_test0_decomposed(self) -> None:
        pass

    def testExamples_test0_decomposed(self) -> None:
        pass

    def testHyphen_test0_decomposed(self) -> None:
        pass

    def testIsEncodeEquals_test0_decomposed(self) -> None:
        pass

    def testVariationsMella_test0_decomposed(self) -> None:
        pass

    def testVariationsMeyer_test0_decomposed(self) -> None:
        pass

    def testSpecialCharsBetweenSameLetters_test0_decomposed(self) -> None:
        pass

    # Class Methods End
