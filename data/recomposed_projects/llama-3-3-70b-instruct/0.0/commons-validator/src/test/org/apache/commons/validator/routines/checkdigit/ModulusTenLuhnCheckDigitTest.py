from __future__ import annotations

# Imports Begin
import unittest
import pytest
from src.test.org.apache.commons.validator.routines.checkdigit.AbstractCheckDigitTest import (
    AbstractCheckDigitTest,
)

# Imports End


class ModulusTenLuhnCheckDigitTest(AbstractCheckDigitTest):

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

    def setUp(self) -> None:
        pass

    # Class Methods End
