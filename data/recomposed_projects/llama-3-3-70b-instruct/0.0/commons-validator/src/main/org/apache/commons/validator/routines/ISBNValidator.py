from __future__ import annotations

# Imports Begin
import re

# Imports End


class ISBNValidator:

    # Class Fields Begin
    __ISBN_VALIDATOR: "ISBNValidator" = None
    __ISBN_VALIDATOR_NO_CONVERT: "ISBNValidator" = None
    __isbn10Validator: "CodeValidator" = None
    __isbn13Validator: "CodeValidator" = None
    __convert: bool = None
    __ISBN_10_LEN: int = None
    __serialVersionUID: int = None
    __SEP: str = None
    __GROUP: str = None
    __PUBLISHER: str = None
    __TITLE: str = None
    ISBN10_REGEX: str = None
    ISBN13_REGEX: str = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def getInstance0() -> "ISBNValidator":
        pass

    @staticmethod
    def getInstance1(convert: bool) -> "ISBNValidator":
        pass

    def __init__(self, convert: bool) -> None:
        pass

    @staticmethod
    def ISBNValidator1() -> "ISBNValidator":
        pass

    def isValid(self, code: str) -> bool:
        pass

    def isValidISBN10(self, code: str) -> bool:
        pass

    def isValidISBN13(self, code: str) -> bool:
        pass

    def validate(self, code: str) -> str:
        pass

    def validateISBN10(self, code: str) -> str:
        pass

    def validateISBN13(self, code: str) -> str:
        pass

    def convertToISBN13(self, isbn10: str) -> str:
        pass

    # Class Methods End
