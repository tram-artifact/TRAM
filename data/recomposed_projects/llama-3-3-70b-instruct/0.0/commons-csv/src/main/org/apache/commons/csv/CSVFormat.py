from __future__ import annotations

# Imports Begin
from typing import Optional
from typing import List
from typing import TypeVar, Any
from typing import TypeVar, List
from typing import Sequence
from typing import Union
from typing import List, Any
from typing import List, Optional
import csv
from io import IOBase
from typing import Callable
from typing import Any
from io import StringIO
import typing
from io import TextIOWrapper
import pathlib
import codecs
import io
from pathlib import Path
from io import TextIOBase
import random
from numbers import Number
from unittest import TestCase
from typing import Set
import enum

# Imports End


class CSVFormat:

    # Class Fields Begin
    ORACLE: "CSVFormat" = None
    POSTGRESQL_CSV: "CSVFormat" = None
    POSTGRESQL_TEXT: "CSVFormat" = None
    RFC4180: "CSVFormat" = None
    __serialVersionUID: int = None
    TDF: "CSVFormat" = None
    __duplicateHeaderMode: "DuplicateHeaderMode" = None
    __allowMissingColumnNames: bool = None
    __autoFlush: bool = None
    __commentMarker: str = None
    __delimiter: str = None
    __escapeCharacter: str = None
    __headers: List[str] = None
    __headerComments: List[str] = None
    __ignoreEmptyLines: bool = None
    __ignoreHeaderCase: bool = None
    __ignoreSurroundingSpaces: bool = None
    __nullString: str = None
    __quoteCharacter: str = None
    __quotedNullString: str = None
    __quoteMode: "QuoteMode" = None
    __recordSeparator: str = None
    __skipHeaderRecord: bool = None
    __trailingDelimiter: bool = None
    __trim: bool = None
    DEFAULT: "CSVFormat" = None
    EXCEL: "CSVFormat" = None
    INFORMIX_UNLOAD: "CSVFormat" = None
    INFORMIX_UNLOAD_CSV: "CSVFormat" = None
    MONGODB_CSV: "CSVFormat" = None
    MONGODB_TSV: "CSVFormat" = None
    MYSQL: "CSVFormat" = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def clone() -> List[TypeVar("T")]:
        pass

    @staticmethod
    def __contains(source: str, searchCh: str) -> bool:
        pass

    @staticmethod
    def __containsLineBreak(source: str) -> bool:
        pass

    @staticmethod
    def isBlank(value: str) -> bool:
        pass

    @staticmethod
    def __isLineBreak0(c: str) -> bool:
        pass

    @staticmethod
    def __isLineBreak1(c: str) -> bool:
        pass

    @staticmethod
    def __isTrimChar0(ch: str) -> bool:
        pass

    @staticmethod
    def __isTrimChar1(charSequence: Sequence[str], pos: int) -> bool:
        pass

    @staticmethod
    def newFormat(delimiter: str) -> "CSVFormat":
        pass

    @staticmethod
    def toStringArray(values: List[Any]) -> List[str]:
        pass

    @staticmethod
    def trim0(charSequence: Union[str, bytes]) -> Union[str, bytes]:
        pass

    @staticmethod
    def valueOf(format_: str) -> "CSVFormat":
        pass

    def __init__(
        self,
        constructorId: int,
        autoFlush: bool,
        skipHeaderRecord: bool,
        delimiter: str,
        nullString: str,
        escape: Optional[str],
        ignoreSurroundingSpaces: bool,
        trim: bool,
        builder: "Builder",
        commentStart: Optional[str],
        ignoreHeaderCase: bool,
        quoteChar: Optional[str],
        quoteMode: "QuoteMode",
        ignoreEmptyLines: bool,
        duplicateHeaderMode: "DuplicateHeaderMode",
        header: List[str],
        allowMissingColumnNames: bool,
        trailingDelimiter: bool,
        headerComments: List[Any],
        recordSeparator: str,
    ) -> None:
        pass

    def __append0(self, c: str, appendable: IOBase) -> None:
        pass

    def __append1(self, csq: Union[str, bytes], appendable: IOBase) -> None:
        pass

    def builder(self) -> "Builder":
        pass

    def copy(self) -> "CSVFormat":
        pass

    def equals(self, obj: Any) -> bool:
        pass

    def format_(self) -> str:
        pass

    def getAllowDuplicateHeaderNames(self) -> bool:
        pass

    def getAllowMissingColumnNames(self) -> bool:
        pass

    def getAutoFlush(self) -> bool:
        pass

    def getCommentMarker(self) -> str:
        pass

    def getDelimiter(self) -> str:
        pass

    def getDelimiterString(self) -> str:
        pass

    def getDuplicateHeaderMode(self) -> "DuplicateHeaderMode":
        pass

    def getEscapeCharacter(self) -> str:
        pass

    def getHeader(self) -> List[str]:
        pass

    def getHeaderComments(self) -> List[str]:
        pass

    def getIgnoreEmptyLines(self) -> bool:
        pass

    def getIgnoreHeaderCase(self) -> bool:
        pass

    def getIgnoreSurroundingSpaces(self) -> bool:
        pass

    def getNullString(self) -> str:
        pass

    def getQuoteCharacter(self) -> str:
        pass

    def getQuoteMode(self) -> "QuoteMode":
        pass

    def getRecordSeparator(self) -> str:
        pass

    def getSkipHeaderRecord(self) -> bool:
        pass

    def getTrailingDelimiter(self) -> bool:
        pass

    def getTrim(self) -> bool:
        pass

    def hashCode(self) -> int:
        pass

    def isCommentMarkerSet(self) -> bool:
        pass

    def __isDelimiter(
        self,
        ch: str,
        charSeq: Sequence[str],
        startIndex: int,
        delimiter: str,
        delimiterLength: int,
    ) -> bool:
        pass

    def isEscapeCharacterSet(self) -> bool:
        pass

    def isNullStringSet(self) -> bool:
        pass

    def isQuoteCharacterSet(self) -> bool:
        pass

    def parse(self, reader: TextIOWrapper) -> "CSVParser":
        pass

    def print0(self, out: IOBase) -> "CSVPrinter":
        pass

    def print1(self, out: pathlib.Path, charset: str) -> "CSVPrinter":
        pass

    def print2(self, value: Any, out: IOBase, newRecord: bool) -> None:
        pass

    def __print3(
        self, object_: Any, value: Union[str, bytes], out: IOBase, newRecord: bool
    ) -> None:
        pass

    def print4(self, out: Path, charset: str) -> "CSVPrinter":
        pass

    def __print5(self, reader: TextIOBase, out: IOBase, newRecord: bool) -> None:
        pass

    def printer(self) -> "CSVPrinter":
        pass

    def println(self, appendable: IOBase) -> None:
        pass

    def printRecord(self, appendable: IOBase) -> None:
        pass

    def __printWithEscapes0(self, charSeq: Sequence[str], appendable: IOBase) -> None:
        pass

    def __printWithEscapes1(self, reader: TextIOBase, appendable: IOBase) -> None:
        pass

    def __printWithQuotes0(
        self,
        object_: Any,
        charSeq: Union[str, bytes],
        out: io.StringIO,
        newRecord: bool,
    ) -> None:
        pass

    def __printWithQuotes1(self, reader: TextIOBase, appendable: IOBase) -> None:
        pass

    def toString(self) -> str:
        pass

    def trim1(self, value: str) -> str:
        pass

    def __validate(self) -> None:
        pass

    def withAllowDuplicateHeaderNames0(self) -> "CSVFormat":
        pass

    def withAllowDuplicateHeaderNames1(
        self, allowDuplicateHeaderNames: bool
    ) -> "CSVFormat":
        pass

    def withAllowMissingColumnNames0(self) -> "CSVFormat":
        pass

    def withAllowMissingColumnNames1(
        self, allowMissingColumnNames: bool
    ) -> "CSVFormat":
        pass

    def withAutoFlush(self, autoFlush: bool) -> "CSVFormat":
        pass

    def withCommentMarker0(self, commentMarker: str) -> "CSVFormat":
        pass

    def withCommentMarker1(self, commentMarker: str) -> "CSVFormat":
        pass

    def withDelimiter(self, delimiter: str) -> "CSVFormat":
        pass

    def withEscape0(self, escape: str) -> "CSVFormat":
        pass

    def withEscape1(self, escape: Optional[str]) -> "CSVFormat":
        pass

    def withHeaderComments(self) -> "CSVFormat":
        pass

    def withIgnoreEmptyLines0(self) -> "CSVFormat":
        pass

    def withIgnoreEmptyLines1(self, ignoreEmptyLines: bool) -> "CSVFormat":
        pass

    def withIgnoreHeaderCase0(self) -> "CSVFormat":
        pass

    def withIgnoreHeaderCase1(self, ignoreHeaderCase: bool) -> "CSVFormat":
        pass

    def withIgnoreSurroundingSpaces0(self) -> "CSVFormat":
        pass

    def withIgnoreSurroundingSpaces1(
        self, ignoreSurroundingSpaces: bool
    ) -> "CSVFormat":
        pass

    def withNullString(self, nullString: str) -> "CSVFormat":
        pass

    def withQuote0(self, quoteChar: str) -> "CSVFormat":
        pass

    def withQuote1(self, quoteChar: Optional[str]) -> "CSVFormat":
        pass

    def withQuoteMode(self, quoteMode: "QuoteMode") -> "CSVFormat":
        pass

    def withRecordSeparator0(self, recordSeparator: str) -> "CSVFormat":
        pass

    def withRecordSeparator1(self, recordSeparator: str) -> "CSVFormat":
        pass

    def withSkipHeaderRecord0(self) -> "CSVFormat":
        pass

    def withSkipHeaderRecord1(self, skipHeaderRecord: bool) -> "CSVFormat":
        pass

    def withSystemRecordSeparator(self) -> "CSVFormat":
        pass

    def withTrailingDelimiter0(self) -> "CSVFormat":
        pass

    def withTrailingDelimiter1(self, trailingDelimiter: bool) -> "CSVFormat":
        pass

    def withTrim0(self) -> "CSVFormat":
        pass

    def withTrim1(self, trim: bool) -> "CSVFormat":
        pass

    # Class Methods End


class Builder:

    # Class Fields Begin
    __allowMissingColumnNames: bool = None
    __autoFlush: bool = None
    __commentMarker: str = None
    __delimiter: str = None
    __duplicateHeaderMode: "DuplicateHeaderMode" = None
    __escapeCharacter: str = None
    __headerComments: List[str] = None
    __headers: List[str] = None
    __ignoreEmptyLines: bool = None
    __ignoreHeaderCase: bool = None
    __ignoreSurroundingSpaces: bool = None
    __nullString: str = None
    __quoteCharacter: str = None
    __quotedNullString: str = None
    __quoteMode: "QuoteMode" = None
    __recordSeparator: str = None
    __skipHeaderRecord: bool = None
    __trailingDelimiter: bool = None
    __trim: bool = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def create0() -> "Builder":
        pass

    @staticmethod
    def create1(csvFormat: "CSVFormat") -> "Builder":
        pass

    def __init__(self, csvFormat: "CSVFormat") -> None:
        pass

    def build(self) -> "CSVFormat":
        pass

    def setAllowDuplicateHeaderNames(
        self, allowDuplicateHeaderNames: bool
    ) -> "Builder":
        pass

    def setAllowMissingColumnNames(self, allowMissingColumnNames: bool) -> "Builder":
        pass

    def setAutoFlush(self, autoFlush: bool) -> "Builder":
        pass

    def setCommentMarker0(self, commentMarker: str) -> "Builder":
        pass

    def setCommentMarker1(self, commentMarker: str) -> "Builder":
        pass

    def setDelimiter0(self, delimiter: str) -> "Builder":
        pass

    def setDelimiter1(self, delimiter: str) -> "Builder":
        pass

    def setDuplicateHeaderMode(
        self, duplicateHeaderMode: "DuplicateHeaderMode"
    ) -> "Builder":
        pass

    def setEscape0(self, escapeCharacter: str) -> "Builder":
        pass

    def setEscape1(self, escapeCharacter: str) -> "Builder":
        pass

    def setHeaderComments0(self) -> "Builder":
        pass

    def setHeaderComments1(self) -> "Builder":
        pass

    def setIgnoreEmptyLines(self, ignoreEmptyLines: bool) -> "Builder":
        pass

    def setIgnoreHeaderCase(self, ignoreHeaderCase: bool) -> "Builder":
        pass

    def setIgnoreSurroundingSpaces(self, ignoreSurroundingSpaces: bool) -> "Builder":
        pass

    def setNullString(self, nullString: str) -> "Builder":
        pass

    def setQuote0(self, quoteCharacter: str) -> "Builder":
        pass

    def setQuote1(self, quoteCharacter: str) -> "Builder":
        pass

    def setQuoteMode(self, quoteMode: "QuoteMode") -> "Builder":
        pass

    def setRecordSeparator0(self, recordSeparator: str) -> "Builder":
        pass

    def setRecordSeparator1(self, recordSeparator: str) -> "Builder":
        pass

    def setSkipHeaderRecord(self, skipHeaderRecord: bool) -> "Builder":
        pass

    def setTrailingDelimiter(self, trailingDelimiter: bool) -> "Builder":
        pass

    def setTrim(self, trim: bool) -> "Builder":
        pass

    # Class Methods End


class Predefined(enum.Enum):

    # Class Fields Begin
    Default: object = None
    Excel: object = None
    InformixUnload: object = None
    InformixUnloadCsv: object = None
    MongoDBCsv: object = None
    MongoDBTsv: object = None
    MySQL: object = None
    Oracle: object = None
    PostgreSQLCsv: object = None
    PostgreSQLText: object = None
    RFC4180: object = None
    TDF: object = None
    __format: "CSVFormat" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, format_: "CSVFormat") -> None:
        pass

    def getFormat(self) -> "CSVFormat":
        pass

    # Class Methods End
