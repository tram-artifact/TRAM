from __future__ import annotations

# Imports Begin
from src.main.org.apache.commons.validator.routines.checkdigit.CheckDigit import (
    CheckDigit,
)

# Imports End


class ISBNCheckDigit(CheckDigit):

    # Class Fields Begin
    __serialVersionUID: int = None
    ISBN10_CHECK_DIGIT: "CheckDigit" = None
    ISBN13_CHECK_DIGIT: "CheckDigit" = None
    ISBN_CHECK_DIGIT: "CheckDigit" = None
    # Class Fields End

    # Class Methods Begin
    def calculate(self, code: str) -> str:
        pass

    def isValid(self, code: str) -> bool:
        pass

    # Class Methods End
