from __future__ import annotations

# Imports Begin
import enum

# Imports End


class AnsiType(enum.Enum):

    # Class Fields Begin
    Native: object = None
    Unsupported: object = None
    VirtualTerminal: object = None
    Emulation: object = None
    Redirected: object = None
    __description: str = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, description: str) -> None:
        pass

    def getDescription(self) -> str:
        pass

    # Class Methods End
