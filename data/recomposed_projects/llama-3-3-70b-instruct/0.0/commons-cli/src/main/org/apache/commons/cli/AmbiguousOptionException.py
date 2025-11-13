from __future__ import annotations

# Imports Begin
from typing import Collection
import io
from typing import Iterator
from src.main.org.apache.commons.cli.UnrecognizedOptionException import (
    UnrecognizedOptionException,
)

# Imports End


class AmbiguousOptionException(UnrecognizedOptionException):

    # Class Fields Begin
    __serialVersionUID: int = None
    __matchingOptions: Collection[str] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __createMessage(option: str, matchingOptions: Collection[str]) -> str:
        pass

    def __init__(self, option: str, matchingOptions: Collection[str]) -> None:
        pass

    def getMatchingOptions(self) -> Collection[str]:
        pass

    # Class Methods End
