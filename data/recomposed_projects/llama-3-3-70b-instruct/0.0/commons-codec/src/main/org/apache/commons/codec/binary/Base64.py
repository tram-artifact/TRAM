from __future__ import annotations

# Imports Begin
import numpy as np
from typing import Union
from decimal import Decimal
from decimal import Decimal, getcontext
from typing import NoReturn
from typing import Optional
from src.main.org.apache.commons.codec.binary.BaseNCodec import BaseNCodec

# Imports End


class Base64(BaseNCodec):

    # Class Fields Begin
    __DECODE_TABLE: bytes = None
    __MASK_6BITS: int = None
    __MASK_4BITS: int = None
    __MASK_2BITS: int = None
    __encodeTable: bytes = None
    __decodeTable: bytes = None
    __lineSeparator: bytes = None
    __decodeSize: int = None
    __encodeSize: int = None
    __BITS_PER_ENCODED_BYTE: int = None
    __BYTES_PER_UNENCODED_BLOCK: int = None
    __BYTES_PER_ENCODED_BLOCK: int = None
    __STANDARD_ENCODE_TABLE: bytes = None
    __URL_SAFE_ENCODE_TABLE: bytes = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def decodeBase640(base64Data: bytes) -> bytes:
        pass

    @staticmethod
    def decodeBase641(base64String: str) -> bytes:
        pass

    @staticmethod
    def decodeInteger(pArray: bytes) -> Decimal:
        pass

    @staticmethod
    def encodeBase640(binaryData: bytes) -> bytes:
        pass

    @staticmethod
    def encodeBase641(binaryData: bytes, isChunked: bool) -> bytes:
        pass

    @staticmethod
    def encodeBase642(binaryData: bytes, isChunked: bool, urlSafe: bool) -> bytes:
        pass

    @staticmethod
    def encodeBase643(
        binaryData: bytes, isChunked: bool, urlSafe: bool, maxResultSize: int
    ) -> bytes:
        pass

    @staticmethod
    def encodeBase64Chunked(binaryData: bytes) -> bytes:
        pass

    @staticmethod
    def encodeBase64String(binaryData: bytes) -> str:
        pass

    @staticmethod
    def encodeBase64URLSafe(binaryData: bytes) -> bytes:
        pass

    @staticmethod
    def encodeBase64URLSafeString(binaryData: bytes) -> str:
        pass

    @staticmethod
    def encodeInteger(bigInteger: Decimal) -> bytes:
        pass

    @staticmethod
    def isArrayByteBase64(arrayOctet: bytes) -> bool:
        pass

    @staticmethod
    def isBase640(octet: int) -> bool:
        pass

    @staticmethod
    def isBase641(arrayOctet: bytes) -> bool:
        pass

    @staticmethod
    def isBase642(base64: str) -> bool:
        pass

    @staticmethod
    def toIntegerBytes(bigInt: int) -> bytes:
        pass

    def __init__(
        self,
        lineLength: int,
        lineSeparator: bytes,
        urlSafe: bool,
        decodingPolicy: "CodecPolicy",
    ) -> None:
        pass

    @staticmethod
    def Base641(lineLength: int, lineSeparator: bytes, urlSafe: bool) -> "Base64":
        pass

    @staticmethod
    def Base642(lineLength: int, lineSeparator: bytes) -> "Base64":
        pass

    @staticmethod
    def Base643(lineLength: int) -> "Base64":
        pass

    @staticmethod
    def Base644(urlSafe: bool) -> "Base64":
        pass

    @staticmethod
    def Base645() -> "Base64":
        pass

    def decode1(self, in_: bytes, inPos: int, inAvail: int, context: "Context") -> None:
        pass

    def encode2(self, in_: bytes, inPos: int, inAvail: int, context: "Context") -> None:
        pass

    def _isInAlphabet0(self, octet: int) -> bool:
        pass

    def isUrlSafe(self) -> bool:
        pass

    def __validateCharacter(self, emptyBitsMask: int, context: "Context") -> None:
        pass

    def __validateTrailingCharacter(self) -> None:
        pass

    # Class Methods End
