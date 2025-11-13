from __future__ import annotations

# Imports Begin
import enum

# Imports End


class RuleType(enum.Enum):

    # Class Fields Begin
    APPROX: object = None
    EXACT: object = None
    RULES: object = None
    __name: str = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, name: str) -> None:
        pass

    def getName(self) -> str:
        pass

    # Class Methods End
