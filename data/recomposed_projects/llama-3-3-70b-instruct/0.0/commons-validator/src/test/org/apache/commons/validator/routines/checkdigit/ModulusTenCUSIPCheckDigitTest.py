from __future__ import annotations

# Imports Begin
import unittest
import pytest
from src.test.org.apache.commons.validator.routines.checkdigit.AbstractCheckDigitTest import (
    AbstractCheckDigitTest,
)

# Imports End


class ModulusTenCUSIPCheckDigitTest(AbstractCheckDigitTest, unittest.TestCase):

    # Class Fields Begin
    __invalidCheckDigits: list[str] = None
    __validCheckDigits: list[str] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, name: str) -> None:
        pass

    def setUp(self) -> None:
        pass

    def testVALIDATOR_336_InvalidCheckDigits_test0_decomposed(self) -> None:
        pass

    def testVALIDATOR_336_ValidCheckDigits_test0_decomposed(self) -> None:
        pass

    # Class Methods End
