from __future__ import annotations

# Imports Begin
from typing import List
import unicodedata
from src.main.org.apache.commons.validator.routines.checkdigit.ModulusCheckDigit import (
    ModulusCheckDigit,
)

# Imports End


class ModulusTenCheckDigit(ModulusCheckDigit):

    # Class Fields Begin
    __serialVersionUID: int = None
    __postitionWeight: list[int] = None
    __useRightPos: bool = None
    __sumWeightedDigits: bool = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self, postitionWeight: List[int], useRightPos: bool, sumWeightedDigits: bool
    ) -> None:
        pass

    @staticmethod
    def ModulusTenCheckDigit1(
        postitionWeight: List[int], useRightPos: bool
    ) -> "ModulusTenCheckDigit":
        pass

    @staticmethod
    def ModulusTenCheckDigit2(postitionWeight: List[int]) -> "ModulusTenCheckDigit":
        pass

    def isValid(self, code: str) -> bool:
        pass

    def _toInt(self, character: str, leftPos: int, rightPos: int) -> int:
        pass

    def _weightedValue(self, charValue: int, leftPos: int, rightPos: int) -> int:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
