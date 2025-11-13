from __future__ import annotations

# Imports Begin
import unittest
import pytest

# Imports End


class CreditCardValidatorTest(unittest.TestCase):

    # Class Fields Begin
    __VALID_VISA: str = None
    __VALID_SHORT_VISA: str = None
    __VALID_AMEX: str = None
    __VALID_MASTERCARD: str = None
    __VALID_DISCOVER: str = None
    __VALID_DINERS: str = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, name: str) -> None:
        pass

    def testIsValid_test0_decomposed(self) -> None:
        pass

    def testIsValid_test1_decomposed(self) -> None:
        pass

    def testIsValid_test2_decomposed(self) -> None:
        pass

    def testIsValid_test3_decomposed(self) -> None:
        pass

    def testAddAllowedCardType_test0_decomposed(self) -> None:
        pass

    def testAddAllowedCardType_test1_decomposed(self) -> None:
        pass

    def testAddAllowedCardType_test2_decomposed(self) -> None:
        pass

    def testAddAllowedCardType_test3_decomposed(self) -> None:
        pass

    # Class Methods End


class DinersClub:

    # Class Fields Begin
    __PREFIX: str = None
    # Class Fields End

    # Class Methods Begin
    def matches(self, card: str) -> bool:
        pass

    # Class Methods End
