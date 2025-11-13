from __future__ import annotations

# Imports Begin
from typing import List
from typing import Optional
from enum import Enum
from typing import Union
from typing import Dict
from collections import OrderedDict
from unittest import TestCase
from typing import Iterator
from typing import TypeVar, Dict
from typing import Iterable

# Imports End


class CSVRecord:

    # Class Fields Begin
    __serialVersionUID: int = None
    __characterPosition: int = None
    __comment: str = None
    __recordNumber: int = None
    __values: List[str] = None
    __parser: "CSVParser" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        parser: "CSVParser",
        values: List[str],
        comment: str,
        recordNumber: int,
        characterPosition: int,
    ) -> None:
        pass

    def get0(self, e: Enum) -> str:
        pass

    def get1(self, i: int) -> str:
        pass

    def get2(self, name: str) -> str:
        pass

    def getCharacterPosition(self) -> int:
        pass

    def getComment(self) -> str:
        pass

    def __getHeaderMapRaw(self) -> Dict[str, int]:
        pass

    def getParser(self) -> "CSVParser":
        pass

    def getRecordNumber(self) -> int:
        pass

    def hasComment(self) -> bool:
        pass

    def isConsistent(self) -> bool:
        pass

    def isMapped(self, name: str) -> bool:
        pass

    def isSet0(self, index: int) -> bool:
        pass

    def isSet1(self, name: str) -> bool:
        pass

    def iterator(self) -> Iterator[str]:
        pass

    def putIn(self, map_: Dict[str, str]) -> Dict[str, str]:
        pass

    def size(self) -> int:
        pass

    def stream(self) -> Iterable[str]:
        pass

    def toList(self) -> List[str]:
        pass

    def toMap(self) -> Dict[str, str]:
        pass

    def toString(self) -> str:
        pass

    def values(self) -> List[str]:
        pass

    # Class Methods End
