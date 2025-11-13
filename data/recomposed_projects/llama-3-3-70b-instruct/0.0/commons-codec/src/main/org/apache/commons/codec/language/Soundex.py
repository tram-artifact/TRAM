from __future__ import annotations

# Imports Begin
from src.main.org.apache.commons.codec.StringEncoder import StringEncoder
from typing import Any
from typing import NoReturn

# Imports End


class Soundex(StringEncoder):

    # Class Fields Begin
    US_ENGLISH_GENEALOGY: "Soundex" = None
    __maxLength: int = None
    __soundexMapping: str = None
    __specialCaseHW: bool = None
    SILENT_MARKER: str = None
    US_ENGLISH_MAPPING_STRING: str = None
    __US_ENGLISH_MAPPING: str = None
    US_ENGLISH: "Soundex" = None
    US_ENGLISH_SIMPLIFIED: "Soundex" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        constructorId: int,
        specialCaseHW: bool,
        mapping: str,
        mapping1: bytes or bytearray or list[str] or str,
    ) -> None:
        pass

    def __hasMarker(self, mapping: str) -> bool:
        pass

    def difference(self, s1: str, s2: str) -> int:
        pass

    def encode0(self, obj: Any) -> Any:
        pass

    def encode1(self, str_: str) -> str:
        pass

    def getMaxLength(self) -> int:
        pass

    def __map_(self, ch: str) -> str:
        pass

    def setMaxLength(self, maxLength: int) -> None:
        pass

    def soundex(self, str_: str) -> str:
        pass

    # Class Methods End
