from __future__ import annotations

# Imports Begin
from typing import Union
import io
from src.main.org.apache.commons.validator.routines.checkdigit.ModulusCheckDigit import (
    ModulusCheckDigit,
)

# Imports End


class ISINCheckDigit(ModulusCheckDigit):

    # Class Fields Begin
    __serialVersionUID: int = None
    __MAX_ALPHANUMERIC_VALUE: int = None
    ISIN_CHECK_DIGIT: "CheckDigit" = None
    __POSITION_WEIGHT: list[int] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def _calculateModulus(self, code: str, includesCheckDigit: bool) -> int:
        pass

    def _weightedValue(self, charValue: int, leftPos: int, rightPos: int) -> int:
        pass

    # Class Methods End
