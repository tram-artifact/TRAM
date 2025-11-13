from __future__ import annotations

# Imports Begin
import re
from locale import getdefaultlocale
from typing import Union, List

# Imports End


class ISINValidator:

    # Class Fields Begin
    __serialVersionUID: int = None
    __ISIN_REGEX: str = None
    __VALIDATOR: "CodeValidator" = None
    __ISIN_VALIDATOR_FALSE: "ISINValidator" = None
    __ISIN_VALIDATOR_TRUE: "ISINValidator" = None
    __CCODES: list[str] = None
    __SPECIALS: list[str] = None
    __checkCountryCode: bool = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def getInstance(checkCountryCode: bool) -> "ISINValidator":
        pass

    def __init__(self, checkCountryCode: bool) -> None:
        pass

    def isValid(self, code: str) -> bool:
        pass

    def validate(self, code: str) -> object:
        pass

    def __checkCode(self, code: str) -> bool:
        pass

    # Class Methods End
