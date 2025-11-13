from __future__ import annotations

# Imports Begin
from typing import List
from pathlib import Path
import codecs
import io
from io import TextIOWrapper
from typing import Union
from io import StringIO
from urllib.parse import urlparse
from typing import Optional
from typing import IO
from typing import Dict
from collections import OrderedDict
from typing import Dict
import functools
import csv
from unittest import TestCase
from typing import Iterator
from typing import Iterable
from typing import Type
from typing import NoReturn

# Imports End


class CSVParser:

    # Class Fields Begin
    __headerComment: str = None
    __trailerComment: str = None
    __format: "CSVFormat" = None
    __headers: "Headers" = None
    __lexer: "Lexer" = None
    __csvRecordIterator: "CSVRecordIterator" = None
    __recordList: List[str] = None
    __recordNumber: int = None
    __characterOffset: int = None
    __reusableToken: "Token" = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def parse0(file: Path, charset: str, format_: "CSVFormat") -> "CSVParser":
        pass

    @staticmethod
    def parse1(
        inputStream: io.BytesIO, charset: str, format_: "CSVFormat"
    ) -> "CSVParser":
        pass

    @staticmethod
    def parse2(path: Path, charset: str, format_: "CSVFormat") -> "CSVParser":
        pass

    @staticmethod
    def parse3(reader: TextIOWrapper, format_: "CSVFormat") -> "CSVParser":
        pass

    @staticmethod
    def parse4(string: str, format_: "CSVFormat") -> "CSVParser":
        pass

    @staticmethod
    def parse5(url: Optional[str], charset: str, format_: "CSVFormat") -> "CSVParser":
        pass

    def __init__(
        self,
        reader: IO[str],
        format_: "CSVFormat",
        characterOffset: int,
        recordNumber: int,
    ) -> None:
        pass

    @staticmethod
    def CSVParser1(reader: TextIOWrapper, format_: "CSVFormat") -> "CSVParser":
        pass

    def __addRecordValue(self, lastRecord: bool) -> None:
        pass

    def close(self) -> None:
        pass

    def __createEmptyHeaderMap(self) -> Dict[str, int]:
        pass

    def __createHeaders(self) -> "Headers":
        pass

    def getCurrentLineNumber(self) -> int:
        pass

    def getFirstEndOfLine(self) -> str:
        pass

    def getHeaderComment(self) -> str:
        pass

    def getHeaderMap(self) -> Dict[str, int]:
        pass

    def getHeaderMapRaw(self) -> Dict[str, int]:
        pass

    def getHeaderNames(self) -> List[str]:
        pass

    def getRecordNumber(self) -> int:
        pass

    def getRecords(self) -> List[CSVRecord]:
        pass

    def getTrailerComment(self) -> str:
        pass

    def __handleNull(self, input_: str) -> str:
        pass

    def hasHeaderComment(self) -> bool:
        pass

    def hasTrailerComment(self) -> bool:
        pass

    def isClosed(self) -> bool:
        pass

    def __isStrictQuoteMode(self) -> bool:
        pass

    def iterator(self) -> Iterator[CSVRecord]:
        pass

    def nextRecord(self) -> "CSVRecord":
        pass

    def stream(self) -> Iterable[CSVRecord]:
        pass

    # Class Methods End


class CSVRecordIterator:

    # Class Fields Begin
    __current: "CSVRecord" = None
    # Class Fields End

    # Class Methods Begin
    def __getNextRecord(self) -> "CSVRecord":
        pass

    def hasNext(self) -> bool:
        pass

    def next_(self) -> "CSVRecord":
        pass

    def remove(self) -> None:
        pass

    # Class Methods End


class Headers:

    # Class Fields Begin
    headerMap: Dict[str, int] = None
    headerNames: List[str] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, headerMap: Dict[str, int], headerNames: List[str]) -> None:
        pass

    # Class Methods End
