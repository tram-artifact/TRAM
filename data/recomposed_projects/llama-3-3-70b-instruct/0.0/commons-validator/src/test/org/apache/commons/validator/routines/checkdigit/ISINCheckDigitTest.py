from __future__ import annotations

# Imports Begin
import unittest
import pytest
from src.test.org.apache.commons.validator.routines.checkdigit.AbstractCheckDigitTest import (
    AbstractCheckDigitTest,
)

# Imports End


class ISINCheckDigitTest(AbstractCheckDigitTest, unittest.TestCase):

    # Class Fields Begin
    __invalidCheckDigits: str = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, name: str) -> None:
        pass

    def setUp(self) -> None:
        pass

    def testVALIDATOR_345_test0_decomposed(self) -> None:
        pass

    # Class Methods End
