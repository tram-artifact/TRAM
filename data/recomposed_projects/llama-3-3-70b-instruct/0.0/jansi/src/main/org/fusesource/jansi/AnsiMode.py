from __future__ import annotations

# Imports Begin
import enum

# Imports End


class AnsiMode(enum.Enum):

    # Class Fields Begin
    Strip: object = None
    Default: object = None
    Force: object = None
    __description: str = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, description: str) -> None:
        pass

    def getDescription(self) -> str:
        pass

    # Class Methods End
