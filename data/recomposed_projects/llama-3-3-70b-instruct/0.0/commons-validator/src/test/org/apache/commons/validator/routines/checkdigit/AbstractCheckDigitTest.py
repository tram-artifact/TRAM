from __future__ import annotations

# Imports Begin
from abc import ABC
import unittest
import pytest
import logging
from typing import List
import io
import pickle

# Imports End


class AbstractCheckDigitTest(ABC):

    # Class Fields Begin
    __POSSIBLE_CHECK_DIGITS: str = None
    _log: logging.Logger = None
    _checkDigitLth: int = None
    _routine: "CheckDigit" = None
    _valid: List[str] = None
    _invalid: list[str] = None
    _zeroSum: str = None
    _missingMessage: str = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, name: str) -> None:
        pass

    def tearDown(self) -> None:
        pass

    def testIsValidTrue(self) -> None:
        pass

    def testIsValidFalse(self) -> None:
        pass

    def testCalculateValid(self) -> None:
        pass

    def testCalculateInvalid(self) -> None:
        pass

    def testMissingCode(self) -> None:
        pass

    def testZeroSum(self) -> None:
        pass

    def testSerialization(self) -> None:
        pass

    def _createInvalidCodes(self, codes: List[str]) -> List[str]:
        pass

    def _removeCheckDigit(self, code: str) -> str:
        pass

    def _checkDigit(self, code: str) -> str:
        pass

    # Class Methods End
