from __future__ import annotations

# Imports Begin
from abc import ABC
import unittest
import pytest
from numbers import Number
from typing import List
from locale import LC_ALL, setlocale
import decimal
from decimal import Decimal
import io
import pickle

# Imports End


class AbstractNumberValidatorTest(ABC):

    # Class Fields Begin
    _validator: "AbstractNumberValidator" = None
    _strictValidator: "AbstractNumberValidator" = None
    _max: Number = None
    _maxPlusOne: Number = None
    _min: Number = None
    _minMinusOne: Number = None
    _invalid: List[str] = None
    _valid: List[str] = None
    _validCompare: list[Number] = None
    _invalidStrict: List[str] = None
    _validStrict: List[str] = None
    _validStrictCompare: list[Number] = None
    _testPattern: str = None
    _testNumber: Number = None
    _testZero: Number = None
    _testStringUS: str = None
    _testStringDE: str = None
    _localeValue: str = None
    _localePattern: str = None
    _testLocale: str = None
    _localeExpected: Number = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, name: str) -> None:
        pass

    def setUp(self) -> None:
        pass

    def tearDown(self) -> None:
        pass

    def testFormatType(self) -> None:
        pass

    def testValidateMinMax(self) -> None:
        pass

    def testInvalidStrict(self) -> None:
        pass

    def testInvalidNotStrict(self) -> None:
        pass

    def testValidStrict(self) -> None:
        pass

    def testValidNotStrict(self) -> None:
        pass

    def testValidateLocale(self) -> None:
        pass

    def testFormat(self) -> None:
        pass

    def testRangeMinMax(self) -> None:
        pass

    def testSerialization(self) -> None:
        pass

    # Class Methods End
