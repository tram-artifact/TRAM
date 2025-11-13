from __future__ import annotations

# Imports Begin
from src.main.org.apache.commons.validator.routines.checkdigit.ModulusCheckDigit import (
    ModulusCheckDigit,
)

# Imports End


class ISBN10CheckDigit(ModulusCheckDigit):

    # Class Fields Begin
    __serialVersionUID: int = None
    ISBN10_CHECK_DIGIT: "CheckDigit" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def _weightedValue(self, charValue: int, leftPos: int, rightPos: int) -> int:
        pass

    def _toInt(self, character: str, leftPos: int, rightPos: int) -> int:
        pass

    def _toCheckDigit(self, charValue: int) -> str:
        pass

    # Class Methods End
