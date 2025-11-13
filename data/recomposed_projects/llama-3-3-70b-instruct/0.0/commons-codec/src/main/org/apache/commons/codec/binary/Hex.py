from __future__ import annotations

# Imports Begin
from src.main.org.apache.commons.codec.BinaryEncoder import BinaryEncoder
from src.main.org.apache.commons.codec.BinaryDecoder import BinaryDecoder
import codecs
from enum import Enum
from typing import List
import ctypes
from typing import Union
import binascii
import unicodedata
import enum
from io import BytesIO
from typing import Any

# Imports End


class Hex(BinaryEncoder, BinaryDecoder):

    # Class Fields Begin
    __charset: str = None
    DEFAULT_CHARSET: str = None
    DEFAULT_CHARSET_NAME: str = None
    __DIGITS_LOWER: str = None
    __DIGITS_UPPER: str = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def decodeHex0(data: List[str]) -> bytes:
        pass

    @staticmethod
    def decodeHex1(
        data: List[str], out: bytes, outOffset: ctypes.c_int
    ) -> ctypes.c_int:
        pass

    @staticmethod
    def decodeHex2(data: str) -> bytes:
        pass

    @staticmethod
    def encodeHex0(data: bytes) -> List[str]:
        pass

    @staticmethod
    def encodeHex1(data: bytes, toLowerCase: bool) -> List[str]:
        pass

    @staticmethod
    def _encodeHex2(data: bytes, toDigits: str) -> str:
        pass

    @staticmethod
    def encodeHex3(
        data: bytes, dataOffset: int, dataLen: int, toLowerCase: bool
    ) -> str:
        pass

    @staticmethod
    def encodeHex4(
        data: bytes,
        dataOffset: int,
        dataLen: int,
        toLowerCase: bool,
        out: str,
        outOffset: int,
    ) -> None:
        pass

    @staticmethod
    def __encodeHex5(
        data: bytes,
        dataOffset: int,
        dataLen: int,
        toDigits: str,
        out: str,
        outOffset: int,
    ) -> None:
        pass

    @staticmethod
    def encodeHex6(data: Union[bytes, bytearray, memoryview]) -> List[str]:
        pass

    @staticmethod
    def encodeHex7(
        data: Union[bytes, bytearray, memoryview], toLowerCase: bool
    ) -> List[str]:
        pass

    @staticmethod
    def _encodeHex8(
        byteBuffer: Union[bytes, bytearray, memoryview], toDigits: List[str]
    ) -> List[str]:
        pass

    @staticmethod
    def encodeHexString0(data: bytes) -> str:
        pass

    @staticmethod
    def encodeHexString1(data: bytes, toLowerCase: bool) -> str:
        pass

    @staticmethod
    def encodeHexString2(data: Union[bytes, bytearray, memoryview]) -> str:
        pass

    @staticmethod
    def encodeHexString3(
        data: Union[bytes, bytearray, memoryview], toLowerCase: bool
    ) -> str:
        pass

    @staticmethod
    def __toByteArray(byteBuffer: Union[bytes, bytearray, memoryview]) -> bytes:
        pass

    @staticmethod
    def _toDigit(ch: str, index: int) -> int:
        pass

    def __init__(self, constructorId: int, charsetName: str, charset: str) -> None:
        pass

    @staticmethod
    def Hex0(charsetName: str) -> "Hex":
        pass

    def decode0(self, array: bytes) -> bytes:
        pass

    def decode1(self, buffer: BytesIO) -> bytes:
        pass

    def decode2(self, object_: Any) -> Any:
        pass

    def encode0(self, array: bytes) -> bytes:
        pass

    def encode1(self, array: Union[bytes, bytearray, memoryview]) -> bytes:
        pass

    def encode2(self, object_: Any) -> Any:
        pass

    def getCharset(self) -> codecs.CodecInfo:
        pass

    def getCharsetName(self) -> str:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
