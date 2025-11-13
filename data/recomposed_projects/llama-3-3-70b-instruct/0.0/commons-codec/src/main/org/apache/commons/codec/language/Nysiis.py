from __future__ import annotations

# Imports Begin
from src.main.org.apache.commons.codec.StringEncoder import StringEncoder
import re
from typing import Any
import io

# Imports End


class Nysiis(StringEncoder):

    # Class Fields Begin
    __strict: bool = None
    __CHARS_A: list[str] = None
    __CHARS_AF: str = None
    __CHARS_C: str = None
    __CHARS_FF: str = None
    __CHARS_G: str = None
    __CHARS_N: str = None
    __CHARS_NN: str = None
    __CHARS_S: bytes = None
    __CHARS_SSS: str = None
    __PAT_MAC: re.Pattern = None
    __PAT_KN: re.Pattern = None
    __PAT_K: re.Pattern = None
    __PAT_PH_PF: re.Pattern = None
    __PAT_SCH: re.Pattern = None
    __PAT_EE_IE: re.Pattern = None
    __PAT_DT_ETC: re.Pattern = None
    __SPACE: str = None
    __TRUE_LENGTH: int = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __isVowel(c: str) -> bool:
        pass

    @staticmethod
    def __transcodeRemaining(prev: str, curr: str, next_: str, aNext: str) -> list[str]:
        pass

    def __init__(self, strict: bool) -> None:
        pass

    @staticmethod
    def Nysiis1() -> "Nysiis":
        pass

    def encode0(self, obj: Any) -> Any:
        pass

    def encode1(self, str_: str) -> str:
        pass

    def isStrict(self) -> bool:
        pass

    def nysiis(self, str_: str) -> str:
        pass

    # Class Methods End
