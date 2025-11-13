from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import List
import io
from src.test.org.apache.commons.validator.routines.checkdigit.AbstractCheckDigitTest import (
    AbstractCheckDigitTest,
)

# Imports End


class IBANCheckDigitTest(AbstractCheckDigitTest, unittest.TestCase):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def __init__(self, name: str) -> None:
        pass

    def setUp(self) -> None:
        pass

    def testZeroSum(self) -> None:
        pass

    def _createInvalidCodes(self, codes: List[str]) -> List[str]:
        pass

    def _removeCheckDigit(self, code: str) -> str:
        pass

    def _checkDigit(self, code: str) -> str:
        pass

    def testOther_test0_decomposed(self) -> None:
        pass

    # Class Methods End
