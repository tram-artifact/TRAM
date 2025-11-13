from __future__ import annotations

# Imports Begin
import re
from typing import List
from typing import List, Optional
import io

# Imports End


class RegexValidator:

    # Class Fields Begin
    __serialVersionUID: int = None
    __patterns: list[re.Pattern] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, regexs: List[str], caseSensitive: bool) -> None:
        pass

    @staticmethod
    def RegexValidator1(regexs: List[str]) -> "RegexValidator":
        pass

    @staticmethod
    def RegexValidator2(regex: str, caseSensitive: bool) -> "RegexValidator":
        pass

    @staticmethod
    def RegexValidator3(regex: str) -> "RegexValidator":
        pass

    def isValid(self, value: str) -> bool:
        pass

    def match(self, value: str) -> List[str]:
        pass

    def validate(self, value: str) -> str:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
