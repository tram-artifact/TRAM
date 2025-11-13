from __future__ import annotations

# Imports Begin
import csv
from typing import Optional
import io

# Imports End


class Lexer:

    # Class Fields Begin
    __CR_STRING: str = None
    __LF_STRING: str = None
    __DISABLED: str = None
    __delimiter: str = None
    __delimiterBuf: str = None
    __escapeDelimiterBuf: bytes = None
    __escape: str = None
    __quoteChar: str = None
    __commentStart: str = None
    __ignoreSurroundingSpaces: bool = None
    __ignoreEmptyLines: bool = None
    __reader: "ExtendedBufferedReader" = None
    __firstEol: str = None
    __isLastTokenDelimiter: bool = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, format_: "CSVFormat", reader: "ExtendedBufferedReader") -> None:
        pass

    def close(self) -> None:
        pass

    def getCharacterPosition(self) -> int:
        pass

    def getCurrentLineNumber(self) -> int:
        pass

    def getFirstEol(self) -> str:
        pass

    def isClosed(self) -> bool:
        pass

    def isCommentStart(self, ch: int) -> bool:
        pass

    def isDelimiter(self, ch: int) -> bool:
        pass

    def isEndOfFile(self, ch: int) -> bool:
        pass

    def isEscape(self, ch: int) -> bool:
        pass

    def isEscapeDelimiter(self) -> bool:
        pass

    def __isMetaChar(self, ch: int) -> bool:
        pass

    def isQuoteChar(self, ch: int) -> bool:
        pass

    def isStartOfLine(self, ch: int) -> bool:
        pass

    def __mapNullToDisabled(self, c: Optional[str]) -> Optional[str]:
        pass

    def nextToken(self, token: "Token") -> "Token":
        pass

    def __parseEncapsulatedToken(self, token: "Token") -> "Token":
        pass

    def __parseSimpleToken(self, token: "Token", ch: int) -> "Token":
        pass

    def readEndOfLine(self, ch: int) -> bool:
        pass

    def readEscape(self) -> int:
        pass

    def trimTrailingSpaces(self, buffer: io.StringIO) -> None:
        pass

    # Class Methods End
