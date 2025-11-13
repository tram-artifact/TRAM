from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import List, Tuple
from typing import List, Any
import io

# Imports End


class UrlTest(unittest.TestCase):

    # Class Fields Begin
    testUrlScheme: List[Tuple[str, bool]] = None
    testUrlAuthority: List[Tuple[str, bool]] = None
    testUrlPort: List[ResultPair] = None
    testPath: List[ResultPair] = None
    testUrlPathOptions: List[Tuple[str, bool]] = None
    testUrlQuery: List[ResultPair] = None
    testUrlParts: List[Any] = None
    testUrlPartsOptions: List[Any] = None
    testPartsIndex: list[int] = None
    testScheme: List[ResultPair] = None
    __printStatus: bool = None
    __printIndex: bool = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, testName: str) -> None:
        pass

    def setUp(self) -> None:
        pass

    def testIsValid1(self, testObjects: List[Any], options: int) -> None:
        pass

    @staticmethod
    def incrementTestPartsIndex(
        testPartsIndex: List[int], testParts: List[Any]
    ) -> bool:
        pass

    def __testPartsIndextoString(self) -> str:
        pass

    @staticmethod
    def main(argv: list[str]) -> None:
        pass

    def testIsValid0_test0_decomposed(self) -> None:
        pass

    def testIsValid0_test1_decomposed(self) -> None:
        pass

    def testIsValid0_test2_decomposed(self) -> None:
        pass

    def testIsValidScheme_test0_decomposed(self) -> None:
        pass

    def testIsValidScheme_test1_decomposed(self) -> None:
        pass

    def testIsValidScheme_test2_decomposed(self) -> None:
        pass

    def testValidator202_test0_decomposed(self) -> None:
        pass

    def testValidator202_test1_decomposed(self) -> None:
        pass

    def testValidator204_test0_decomposed(self) -> None:
        pass

    def testValidator204_test1_decomposed(self) -> None:
        pass

    def testValidateUrl_test0_decomposed(self) -> None:
        pass

    # Class Methods End
