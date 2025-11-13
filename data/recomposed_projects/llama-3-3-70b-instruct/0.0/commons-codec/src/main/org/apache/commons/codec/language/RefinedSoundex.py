from __future__ import annotations

# Imports Begin
from src.main.org.apache.commons.codec.StringEncoder import StringEncoder
from typing import Any
import unicodedata
import io

# Imports End


class RefinedSoundex(StringEncoder):

    # Class Fields Begin
    US_ENGLISH_MAPPING_STRING: str = None
    __US_ENGLISH_MAPPING: str = None
    __soundexMapping: str = None
    US_ENGLISH: "RefinedSoundex" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, constructorId: int, mapping: str, mapping1: bytes) -> None:
        pass

    def difference(self, s1: str, s2: str) -> int:
        pass

    def encode0(self, obj: Any) -> Any:
        pass

    def encode1(self, str_: str) -> str:
        pass

    def getMappingCode(self, c: str) -> str:
        pass

    def soundex(self, str_: str) -> str:
        pass

    # Class Methods End
