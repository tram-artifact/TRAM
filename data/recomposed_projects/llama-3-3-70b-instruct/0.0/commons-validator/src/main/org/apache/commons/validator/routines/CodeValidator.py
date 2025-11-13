from __future__ import annotations

# Imports Begin
from typing import Any

# Imports End


class CodeValidator:

    # Class Fields Begin
    __serialVersionUID: int = None
    __regexValidator: "RegexValidator" = None
    __minLength: int = None
    __maxLength: int = None
    __checkdigit: "CheckDigit" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        constructorId: int,
        checkdigit: "CheckDigit",
        maxLength: int,
        regexValidator: "RegexValidator",
        minLength: int,
        regex: str,
    ) -> None:
        pass

    @staticmethod
    def CodeValidator1(
        regexValidator: "RegexValidator", length: int, checkdigit: "CheckDigit"
    ) -> "CodeValidator":
        pass

    @staticmethod
    def CodeValidator2(
        regexValidator: "RegexValidator", checkdigit: "CheckDigit"
    ) -> "CodeValidator":
        pass

    @staticmethod
    def CodeValidator4(
        regex: str, length: int, checkdigit: "CheckDigit"
    ) -> "CodeValidator":
        pass

    @staticmethod
    def CodeValidator5(regex: str, checkdigit: "CheckDigit") -> "CodeValidator":
        pass

    def getCheckDigit(self) -> "CheckDigit":
        pass

    def getMinLength(self) -> int:
        pass

    def getMaxLength(self) -> int:
        pass

    def getRegexValidator(self) -> "RegexValidator":
        pass

    def isValid(self, input_: str) -> bool:
        pass

    def validate(self, input_: str) -> Any:
        pass

    # Class Methods End
