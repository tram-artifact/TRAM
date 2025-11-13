from __future__ import annotations

# Imports Begin
from src.main.org.apache.commons.cli.ParseException import ParseException

# Imports End


class MissingArgumentException(ParseException):

    # Class Fields Begin
    __serialVersionUID: int = None
    __option: "Option" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, constructorId: int, message: str, option: "Option") -> None:
        pass

    @staticmethod
    def MissingArgumentException1(
        constructorId: int, message: str, option: "Option"
    ) -> "MissingArgumentException":
        pass

    def getOption(self) -> "Option":
        pass

    # Class Methods End
