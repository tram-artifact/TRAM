from __future__ import annotations

# Imports Begin
import array
import numpy as np
from typing import NoReturn
from src.main.org.apache.commons.codec.binary.BaseNCodec import BaseNCodec

# Imports End


class Base16(BaseNCodec):

    # Class Fields Begin
    __UPPER_CASE_ENCODE_TABLE: bytes = None
    __LOWER_CASE_DECODE_TABLE: bytes = None
    __LOWER_CASE_ENCODE_TABLE: bytes = None
    __MASK_4BITS: int = None
    __decodeTable: bytes = None
    __encodeTable: bytes = None
    __BITS_PER_ENCODED_BYTE: int = None
    __BYTES_PER_ENCODED_BLOCK: int = None
    __BYTES_PER_UNENCODED_BLOCK: int = None
    __UPPER_CASE_DECODE_TABLE: bytes = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, lowerCase: bool, decodingPolicy: "CodecPolicy") -> None:
        pass

    @staticmethod
    def Base161(lowerCase: bool) -> "Base16":
        pass

    @staticmethod
    def Base162() -> "Base16":
        pass

    def decode1(
        self, data: bytes, offset: int, length: int, context: "Context"
    ) -> None:
        pass

    def __decodeOctet(self, octet: int) -> int:
        pass

    def encode2(
        self, data: bytes, offset: int, length: int, context: "Context"
    ) -> None:
        pass

    def isInAlphabet0(self, octet: int) -> bool:
        pass

    def __validateTrailingCharacter(self) -> None:
        pass

    # Class Methods End
