from __future__ import annotations

# Imports Begin
import unittest
import pytest

# Imports End


class ISINValidatorTest(unittest.TestCase):

    # Class Fields Begin
    __VALIDATOR_TRUE: "ISINValidator" = None
    __VALIDATOR_FALSE: "ISINValidator" = None
    __validFormat: list[str] = None
    __invalidFormat: list[str] = None
    __invalidFormatTrue: list[str] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, name: str) -> None:
        pass

    def testIsValidTrue_test0_decomposed(self) -> None:
        pass

    def testInvalidTrue_test0_decomposed(self) -> None:
        pass

    def testIsValidFalse_test0_decomposed(self) -> None:
        pass

    def testInvalidFalse_test0_decomposed(self) -> None:
        pass

    # Class Methods End
