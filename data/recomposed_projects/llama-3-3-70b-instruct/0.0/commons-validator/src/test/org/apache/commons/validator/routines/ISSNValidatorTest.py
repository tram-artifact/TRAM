from __future__ import annotations

# Imports Begin
import unittest
import pytest
import random

# Imports End


class ISSNValidatorTest(unittest.TestCase):

    # Class Fields Begin
    __VALIDATOR: "ISSNValidator" = None
    __validFormat: list[str] = None
    __invalidFormat: list[str] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, name: str) -> None:
        pass

    def testIsValidISSN_test0_decomposed(self) -> None:
        pass

    def testNull_test0_decomposed(self) -> None:
        pass

    def testInvalid_test0_decomposed(self) -> None:
        pass

    def testIsValidISSNConvertNull_test0_decomposed(self) -> None:
        pass

    def testIsValidISSNConvertSuffix_test0_decomposed(self) -> None:
        pass

    def testIsValidISSNConvert_test0_decomposed(self) -> None:
        pass

    def testIsValidISSNConvert_test1_decomposed(self) -> None:
        pass

    def testConversionErrors_test0_decomposed(self) -> None:
        pass

    def testConversionErrors_test1_decomposed(self) -> None:
        pass

    def testValidCheckDigitEan13_test0_decomposed(self) -> None:
        pass

    def testIsValidExtract_test0_decomposed(self) -> None:
        pass

    # Class Methods End
