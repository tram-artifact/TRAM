from __future__ import annotations

# Imports Begin
from typing import Dict
from typing import List
import codecs

# Imports End


class ParameterParser:

    # Class Fields Begin
    __chars: str = None
    __pos: int = None
    __len: int = None
    __i1: int = None
    __i2: int = None
    __lowerCaseNames: bool = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def __hasChar(self) -> bool:
        pass

    def __getToken(self, quoted: bool) -> str:
        pass

    def __isOneOf(self, ch: str, charray: list[str]) -> bool:
        pass

    def __parseToken(self, terminators: str) -> str:
        pass

    def __parseQuotedToken(self, terminators: str) -> str:
        pass

    def isLowerCaseNames(self) -> bool:
        pass

    def setLowerCaseNames(self, b: bool) -> None:
        pass

    def parse0(self, str_: str, separators: list[str]) -> Dict[str, str]:
        pass

    def parse1(self, str_: str, separator: str) -> Dict[str, str]:
        pass

    def parse2(self, charArray: List[str], separator: str) -> Dict[str, str]:
        pass

    def parse3(
        self, charArray: str, offset: int, length: int, separator: str
    ) -> Dict[str, str]:
        pass

    # Class Methods End
