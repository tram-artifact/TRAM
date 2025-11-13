from __future__ import annotations

# Imports Begin
import enum

# Imports End


class AnsiColors(enum.Enum):

    # Class Fields Begin
    Colors16: object = None
    Colors256: object = None
    TrueColor: object = None
    __description: str = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, description: str) -> None:
        pass

    def getDescription(self) -> str:
        pass

    # Class Methods End
