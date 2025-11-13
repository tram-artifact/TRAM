from __future__ import annotations

# Imports Begin
import enum

# Imports End


class NameType(enum.Enum):

    # Class Fields Begin
    ASHKENAZI: object = None
    GENERIC: object = None
    SEPHARDIC: object = None
    __name: str = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, name: str) -> None:
        pass

    def getName(self) -> str:
        pass

    # Class Methods End
