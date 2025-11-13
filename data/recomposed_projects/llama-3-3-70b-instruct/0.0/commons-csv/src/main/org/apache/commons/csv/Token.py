from __future__ import annotations

# Imports Begin
import enum

# Imports End


class Token:

    # Class Fields Begin
    __INITIAL_TOKEN_LENGTH: int = None
    type: "Token.Type" = None
    content: list = None
    isReady: bool = None
    isQuoted: bool = None
    # Class Fields End

    # Class Methods Begin
    def reset(self) -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End


class Type(enum.Enum):

    # Class Fields Begin
    INVALID: object = None
    TOKEN: object = None
    EOF: object = None
    EORECORD: object = None
    COMMENT: object = None
    # Class Fields End

    # Class Methods Begin
    # Class Methods End
