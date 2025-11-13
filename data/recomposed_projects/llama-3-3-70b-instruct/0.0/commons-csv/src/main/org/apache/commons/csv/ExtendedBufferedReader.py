from __future__ import annotations

# Imports Begin
from io import TextIOBase
import io
import csv
import random

# Imports End


class ExtendedBufferedReader:

    # Class Fields Begin
    __lastChar: int = None
    __eolCounter: int = None
    __position: int = None
    __closed: bool = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, reader: TextIOBase) -> None:
        pass

    def close(self) -> None:
        pass

    def getCurrentLineNumber(self) -> int:
        pass

    def getLastChar(self) -> int:
        pass

    def getPosition(self) -> int:
        pass

    def isClosed(self) -> bool:
        pass

    def lookAhead0(self) -> int:
        pass

    def lookAhead1(self, buf: bytes) -> bytes:
        pass

    def lookAhead2(self, n: int) -> list[str]:
        pass

    def read0(self) -> int:
        pass

    def read1(self, buf: list[str], offset: int, length: int) -> int:
        pass

    def readLine(self) -> str:
        pass

    # Class Methods End
