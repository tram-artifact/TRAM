from __future__ import annotations

# Imports Begin
from typing import List
from typing import List, Any
from typing import List, Iterator, Any
import io
from typing import Iterator, Any
from src.main.org.apache.commons.cli.ParseException import ParseException

# Imports End


class MissingOptionException(ParseException):

    # Class Fields Begin
    __serialVersionUID: int = None
    __missingOptions: list = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __createMessage(missingOptions: List[Any]) -> str:
        pass

    def __init__(self, constructorId: int, missingOptions: list, message: str) -> None:
        pass

    @staticmethod
    def MissingOptionException1(
        constructorId: int, missingOptions: list, message: str
    ) -> "MissingOptionException":
        pass

    def getMissingOptions(self) -> list:
        pass

    # Class Methods End
