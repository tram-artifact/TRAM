from __future__ import annotations

# Imports Begin
from abc import ABC
import unicodedata
import enum
from src.main.org.apache.commons.validator.routines.checkdigit.CheckDigit import (
    CheckDigit,
)

# Imports End


class ModulusCheckDigit(CheckDigit, ABC):

    # Class Fields Begin
    __serialVersionUID: int = None
    __modulus: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, modulus: int) -> None:
        pass

    def getModulus(self) -> int:
        pass

    def isValid(self, code: str) -> bool:
        pass

    def calculate(self, code: str) -> str:
        pass

    def _calculateModulus(self, code: str, includesCheckDigit: bool) -> int:
        pass

    def _weightedValue(self, charValue: int, leftPos: int, rightPos: int) -> int:
        pass

    def _toInt(self, character: str, leftPos: int, rightPos: int) -> int:
        pass

    def _toCheckDigit(self, charValue: int) -> str:
        pass

    @staticmethod
    def sumDigits(number: int) -> int:
        pass

    # Class Methods End
