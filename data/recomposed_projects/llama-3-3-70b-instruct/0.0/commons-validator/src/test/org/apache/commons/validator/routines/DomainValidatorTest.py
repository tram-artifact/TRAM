from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import Set
import pathlib
import io
from typing import Dict, List
from typing import Iterator, Dict
from typing import Tuple
import re
from typing import Union
from datetime import datetime
import urllib.request
import numpy as np
from contextlib import closing
from io import IOBase
from typing import Union, List, Set
from typing import List
import locale

# Imports End


class DomainValidatorTest(unittest.TestCase):

    # Class Fields Begin
    __validator: "DomainValidator" = None
    # Class Fields End

    # Class Methods Begin
    def setUp(self) -> None:
        pass

    @staticmethod
    def main(a: str) -> None:
        pass

    @staticmethod
    def __printMap(header: str, map_: Dict[str, str], string: str) -> None:
        pass

    @staticmethod
    def __getHtmlInfo(f: pathlib.Path) -> Dict[str, List[str]]:
        pass

    @staticmethod
    def __download(f: pathlib.Path, tldurl: str, timestamp: int) -> int:
        pass

    @staticmethod
    def __isNotInRootZone(domain: str) -> bool:
        pass

    @staticmethod
    def __closeQuietly(in_: IOBase) -> None:
        pass

    @staticmethod
    def __isInIanaList0(arrayName: str, ianaTlds: Set[str]) -> bool:
        pass

    @staticmethod
    def __isInIanaList1(name: str, array: List[str], ianaTlds: Set[str]) -> bool:
        pass

    @staticmethod
    def __isSortedLowerCase0(arrayName: str) -> bool:
        pass

    @staticmethod
    def __isLowerCase(string: str) -> bool:
        pass

    @staticmethod
    def __isSortedLowerCase1(name: str, array: list[str]) -> bool:
        pass

    def testValidDomains_test0_decomposed(self) -> None:
        pass

    def testInvalidDomains_test0_decomposed(self) -> None:
        pass

    def testTopLevelDomains_test0_decomposed(self) -> None:
        pass

    def testTopLevelDomains_test1_decomposed(self) -> None:
        pass

    def testTopLevelDomains_test2_decomposed(self) -> None:
        pass

    def testTopLevelDomains_test3_decomposed(self) -> None:
        pass

    def testTopLevelDomains_test4_decomposed(self) -> None:
        pass

    def testAllowLocal_test0_decomposed(self) -> None:
        pass

    def testAllowLocal_test1_decomposed(self) -> None:
        pass

    def testAllowLocal_test2_decomposed(self) -> None:
        pass

    def testIDN_test0_decomposed(self) -> None:
        pass

    def testIDNJava6OrLater_test0_decomposed(self) -> None:
        pass

    def testIDNJava6OrLater_test1_decomposed(self) -> None:
        pass

    def testIDNJava6OrLater_test2_decomposed(self) -> None:
        pass

    def testRFC2396domainlabel_test0_decomposed(self) -> None:
        pass

    def testRFC2396toplabel_test0_decomposed(self) -> None:
        pass

    def testDomainNoDots_test0_decomposed(self) -> None:
        pass

    def testValidator297_test0_decomposed(self) -> None:
        pass

    def testValidator306_test0_decomposed(self) -> None:
        pass

    def testValidator306_test1_decomposed(self) -> None:
        pass

    def testValidator306_test2_decomposed(self) -> None:
        pass

    def testValidator306_test3_decomposed(self) -> None:
        pass

    def testUnicodeToASCII_test0_decomposed(self) -> None:
        pass

    def testUnicodeToASCII_test1_decomposed(self) -> None:
        pass

    def testIsIDNtoASCIIBroken_test0_decomposed(self) -> None:
        pass

    def testIsIDNtoASCIIBroken_test1_decomposed(self) -> None:
        pass

    def testIsIDNtoASCIIBroken_test2_decomposed(self) -> None:
        pass

    def test_INFRASTRUCTURE_TLDS_sortedAndLowerCase_test0_decomposed(self) -> None:
        pass

    def test_INFRASTRUCTURE_TLDS_sortedAndLowerCase_test1_decomposed(self) -> None:
        pass

    def test_COUNTRY_CODE_TLDS_sortedAndLowerCase_test0_decomposed(self) -> None:
        pass

    def test_COUNTRY_CODE_TLDS_sortedAndLowerCase_test1_decomposed(self) -> None:
        pass

    def test_GENERIC_TLDS_sortedAndLowerCase_test0_decomposed(self) -> None:
        pass

    def test_GENERIC_TLDS_sortedAndLowerCase_test1_decomposed(self) -> None:
        pass

    def test_LOCAL_TLDS_sortedAndLowerCase_test0_decomposed(self) -> None:
        pass

    def test_LOCAL_TLDS_sortedAndLowerCase_test1_decomposed(self) -> None:
        pass

    def testEnumIsPublic_test0_decomposed(self) -> None:
        pass

    def testGetArray_test0_decomposed(self) -> None:
        pass

    # Class Methods End
