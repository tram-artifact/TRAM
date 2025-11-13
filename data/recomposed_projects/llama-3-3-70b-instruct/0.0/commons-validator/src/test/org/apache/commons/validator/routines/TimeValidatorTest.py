from __future__ import annotations

# Imports Begin
import unittest
import pytest
from locale import setlocale, LC_ALL
from datetime import timezone, timedelta
from datetime import datetime
from typing import Union
from datetime import datetime
import pytz
from datetime import timezone, datetime, timedelta

# Imports End


class TimeValidatorTest(unittest.TestCase):

    # Class Fields Begin
    __origDefault: str = None
    __defaultZone: timezone = None
    _GMT: timezone = None
    _EST: timezone = None
    _validator: "TimeValidator" = None
    _patternValid: list[str] = None
    _patternExpect: list[datetime] = None
    _localeValid: list[str] = None
    _localeExpect: list[datetime] = None
    _patternInvalid: list[str] = None
    _localeInvalid: list[str] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, name: str) -> None:
        pass

    def setUp(self) -> None:
        pass

    def tearDown(self) -> None:
        pass

    @staticmethod
    def _createTime(zone: timezone, time: int, millisecond: int) -> datetime:
        pass

    @staticmethod
    def _createDate(zone: timezone, time: int, millisecond: int) -> datetime:
        pass

    def testPatternValid_test0_decomposed(self) -> None:
        pass

    def testPatternInvalid_test0_decomposed(self) -> None:
        pass

    def testLocaleValid_test0_decomposed(self) -> None:
        pass

    def testLocaleInvalid_test0_decomposed(self) -> None:
        pass

    def testTimeZone_test0_decomposed(self) -> None:
        pass

    def testTimeZone_test1_decomposed(self) -> None:
        pass

    def testTimeZone_test2_decomposed(self) -> None:
        pass

    def testTimeZone_test3_decomposed(self) -> None:
        pass

    def testTimeZone_test4_decomposed(self) -> None:
        pass

    def testTimeZone_test5_decomposed(self) -> None:
        pass

    def testTimeZone_test6_decomposed(self) -> None:
        pass

    def testTimeZone_test7_decomposed(self) -> None:
        pass

    def testTimeZone_test8_decomposed(self) -> None:
        pass

    def testTimeZone_test9_decomposed(self) -> None:
        pass

    def testTimeZone_test10_decomposed(self) -> None:
        pass

    def testTimeZone_test11_decomposed(self) -> None:
        pass

    def testTimeZone_test12_decomposed(self) -> None:
        pass

    def testTimeZone_test13_decomposed(self) -> None:
        pass

    def testTimeZone_test14_decomposed(self) -> None:
        pass

    def testTimeZone_test15_decomposed(self) -> None:
        pass

    def testTimeZone_test16_decomposed(self) -> None:
        pass

    def testTimeZone_test17_decomposed(self) -> None:
        pass

    def testTimeZone_test18_decomposed(self) -> None:
        pass

    def testTimeZone_test19_decomposed(self) -> None:
        pass

    def testTimeZone_test20_decomposed(self) -> None:
        pass

    def testFormat_test0_decomposed(self) -> None:
        pass

    def testFormat_test1_decomposed(self) -> None:
        pass

    def testFormat_test2_decomposed(self) -> None:
        pass

    def testFormat_test3_decomposed(self) -> None:
        pass

    def testFormat_test4_decomposed(self) -> None:
        pass

    def testCompare_test0_decomposed(self) -> None:
        pass

    def testCompare_test1_decomposed(self) -> None:
        pass

    def testCompare_test2_decomposed(self) -> None:
        pass

    def testCompare_test3_decomposed(self) -> None:
        pass

    def testCompare_test4_decomposed(self) -> None:
        pass

    def testCompare_test5_decomposed(self) -> None:
        pass

    # Class Methods End
