from __future__ import annotations

# Imports Begin
from src.main.org.apache.commons.cli.ParseException import ParseException

# Imports End


class UnrecognizedOptionException(ParseException):

    # Class Fields Begin
    __serialVersionUID: int = None
    __option: str = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, message: str, option: str) -> None:
        pass

    @staticmethod
    def UnrecognizedOptionException1(message: str) -> "UnrecognizedOptionException":
        pass

    def getOption(self) -> str:
        pass

    # Class Methods End
