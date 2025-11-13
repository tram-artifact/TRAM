from __future__ import annotations

# Imports Begin
import unittest
import pytest
from src.test.org.apache.commons.validator.routines.checkdigit.AbstractCheckDigitTest import (
    AbstractCheckDigitTest,
)

# Imports End


class ModulusTenSedolCheckDigitTest(AbstractCheckDigitTest, unittest.TestCase):

    # Class Fields Begin
    __invalidCheckDigits: list[str] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, name: str) -> None:
        pass

    def setUp(self) -> None:
        pass

    def testVALIDATOR_346_test0_decomposed(self) -> None:
        pass

    # Class Methods End
