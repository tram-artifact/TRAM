from __future__ import annotations

# Imports Begin
from src.main.org.apache.commons.codec.BinaryDecoder import BinaryDecoder
from src.main.org.apache.commons.codec.BinaryEncoder import BinaryEncoder
from typing import List
from typing import Any
from typing import Union
from typing import Optional

# Imports End


class BinaryCodec(BinaryDecoder, BinaryEncoder):

    # Class Fields Begin
    __EMPTY_CHAR_ARRAY: tuple = None
    __EMPTY_BYTE_ARRAY: bytes = None
    __BIT_0: int = None
    __BIT_1: int = None
    __BIT_2: int = None
    __BIT_3: int = None
    __BIT_4: int = None
    __BIT_5: int = None
    __BIT_6: int = None
    __BIT_7: int = None
    __BITS: List[int] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def fromAscii0(ascii_: bytes) -> bytes:
        pass

    @staticmethod
    def fromAscii1(ascii_: str) -> bytes:
        pass

    @staticmethod
    def __isEmpty(array: bytes) -> bool:
        pass

    @staticmethod
    def toAsciiBytes(raw: bytes) -> bytes:
        pass

    @staticmethod
    def toAsciiChars(raw: bytes) -> str:
        pass

    @staticmethod
    def toAsciiString(raw: bytes) -> str:
        pass

    def decode0(self, ascii_: bytes) -> bytes:
        pass

    def decode1(self, ascii_: Any) -> Any:
        pass

    def encode0(self, raw: bytes) -> bytes:
        pass

    def encode1(self, raw: Any) -> Any:
        pass

    def toByteArray(self, ascii_: str) -> bytes:
        pass

    # Class Methods End
