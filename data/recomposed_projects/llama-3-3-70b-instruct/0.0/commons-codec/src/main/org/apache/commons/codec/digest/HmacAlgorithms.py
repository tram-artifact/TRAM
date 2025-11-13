from __future__ import annotations

# Imports Begin
import enum

# Imports End


class HmacAlgorithms(enum.Enum):

    # Class Fields Begin
    HMAC_MD5: object = None
    HMAC_SHA_1: object = None
    HMAC_SHA_224: object = None
    HMAC_SHA_256: object = None
    HMAC_SHA_384: object = None
    HMAC_SHA_512: object = None
    __name: str = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, algorithm: str) -> None:
        pass

    def getName(self) -> str:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
