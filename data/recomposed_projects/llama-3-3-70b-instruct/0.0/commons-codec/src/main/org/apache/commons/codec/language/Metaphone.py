from __future__ import annotations

# Imports Begin
from src.main.org.apache.commons.codec.StringEncoder import StringEncoder
from typing import Union
import io
from typing import Any

# Imports End


class Metaphone(StringEncoder):

    # Class Fields Begin
    __VOWELS: str = None
    __FRONTV: str = None
    __VARSON: str = None
    __maxCodeLen: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    def metaphone(self, txt: str) -> str:
        pass

    def __isVowel(self, string: str, index: int) -> bool:
        pass

    def __isPreviousChar(self, string: str, index: int, c: str) -> bool:
        pass

    def __isNextChar(self, string: str, index: int, c: str) -> bool:
        pass

    def __regionMatch(self, string: str, index: int, test: str) -> bool:
        pass

    def __isLastChar(self, wdsz: int, n: int) -> bool:
        pass

    def encode0(self, obj: Any) -> Any:
        pass

    def encode1(self, str_: str) -> str:
        pass

    def isMetaphoneEqual(self, str1: str, str2: str) -> bool:
        pass

    def getMaxCodeLen(self) -> int:
        pass

    def setMaxCodeLen(self, maxCodeLen: int) -> None:
        pass

    # Class Methods End
