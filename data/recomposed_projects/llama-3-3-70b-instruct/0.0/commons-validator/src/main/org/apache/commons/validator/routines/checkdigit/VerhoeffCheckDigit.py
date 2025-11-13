from __future__ import annotations

# Imports Begin
import numpy as np
from src.main.org.apache.commons.validator.routines.checkdigit.CheckDigit import (
    CheckDigit,
)

# Imports End


class VerhoeffCheckDigit(CheckDigit):

    # Class Fields Begin
    __serialVersionUID: int = None
    VERHOEFF_CHECK_DIGIT: "CheckDigit" = None
    __D_TABLE: list[list[int]] = None
    __P_TABLE: list[list[int]] = None
    __INV_TABLE: list[int] = None
    # Class Fields End

    # Class Methods Begin
    def isValid(self, code: str) -> bool:
        pass

    def calculate(self, code: str) -> str:
        pass

    def __calculateChecksum(self, code: str, includesCheckDigit: bool) -> int:
        pass

    # Class Methods End
