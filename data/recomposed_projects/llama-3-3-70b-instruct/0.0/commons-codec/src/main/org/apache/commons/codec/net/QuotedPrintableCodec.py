from __future__ import annotations

# Imports Begin
from src.main.org.apache.commons.codec.BinaryEncoder import BinaryEncoder
from src.main.org.apache.commons.codec.BinaryDecoder import BinaryDecoder
from src.main.org.apache.commons.codec.StringEncoder import StringEncoder
from src.main.org.apache.commons.codec.StringDecoder import StringDecoder
import codecs
import numpy as np
from typing import Union
import io
from io import BytesIO
from typing import List
from typing import Optional
from typing import Any

# Imports End


class QuotedPrintableCodec(BinaryEncoder, BinaryDecoder, StringEncoder, StringDecoder):

    # Class Fields Begin
    __charset: str = None
    __strict: bool = None
    __PRINTABLE_CHARS: np.ndarray = None
    __ESCAPE_CHAR: int = None
    __TAB: int = None
    __SPACE: int = None
    __CR: int = None
    __LF: int = None
    __SAFE_LENGTH: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        constructorId: int,
        charsetName: str,
        charset: codecs.CodecInfo,
        strict: bool,
    ) -> None:
        pass

    @staticmethod
    def QuotedPrintableCodec0(charsetName: str) -> "QuotedPrintableCodec":
        pass

    @staticmethod
    def QuotedPrintableCodec2(charset: codecs.CodecInfo) -> "QuotedPrintableCodec":
        pass

    @staticmethod
    def QuotedPrintableCodec3(strict: bool) -> "QuotedPrintableCodec":
        pass

    @staticmethod
    def QuotedPrintableCodec4() -> "QuotedPrintableCodec":
        pass

    @staticmethod
    def __encodeQuotedPrintable0(b: int, buffer: BytesIO) -> int:
        pass

    @staticmethod
    def __getUnsignedOctet(index: np.int32, bytes_: bytes) -> np.int32:
        pass

    @staticmethod
    def __encodeByte(b: int, encode: bool, buffer: BytesIO) -> int:
        pass

    @staticmethod
    def __isWhitespace(b: int) -> bool:
        pass

    @staticmethod
    def encodeQuotedPrintable1(printable: np.ndarray, bytes_: bytes) -> bytes:
        pass

    @staticmethod
    def encodeQuotedPrintable2(printable: set, bytes_: bytes, strict: bool) -> bytes:
        pass

    @staticmethod
    def decodeQuotedPrintable(bytes_: bytes) -> bytes:
        pass

    def encode0(self, bytes_: bytes) -> bytes:
        pass

    def decode0(self, bytes_: bytes) -> bytes:
        pass

    def encode1(self, sourceStr: str) -> str:
        pass

    def decode1(self, sourceStr: str, sourceCharset: str) -> str:
        pass

    def decode2(self, sourceStr: str, sourceCharset: str) -> str:
        pass

    def decode3(self, sourceStr: str) -> str:
        pass

    def encode2(self, obj: Any) -> Any:
        pass

    def decode4(self, obj: Any) -> Any:
        pass

    def getCharset(self) -> codecs.CodecInfo:
        pass

    def getDefaultCharset(self) -> str:
        pass

    def encode3(self, sourceStr: str, sourceCharset: str) -> str:
        pass

    def encode4(self, sourceStr: str, sourceCharset: str) -> str:
        pass

    # Class Methods End
