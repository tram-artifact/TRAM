from __future__ import annotations

# Imports Begin
from src.main.org.apache.commons.validator.routines.checkdigit.ModulusCheckDigit import (
    ModulusCheckDigit,
)

# Imports End


class ABANumberCheckDigit(ModulusCheckDigit):

    # Class Fields Begin
    __serialVersionUID: int = None
    ABAN_CHECK_DIGIT: "CheckDigit" = None
    __POSITION_WEIGHT: list[int] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def _weightedValue(self, charValue: int, leftPos: int, rightPos: int) -> int:
        pass

    # Class Methods End
