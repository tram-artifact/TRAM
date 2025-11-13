from __future__ import annotations

# Imports Begin
import codecs
import numpy as np
from typing import Union
from typing import Optional
from typing import Any
from src.main.org.apache.commons.codec.net.RFC1522Codec import RFC1522Codec

# Imports End


class QCodec(RFC1522Codec):

    # Class Fields Begin
    __UNDERSCORE: int = None
    __encodeBlanks: bool = None
    __charset: codecs.CodecInfo = None
    __PRINTABLE_CHARS: np.ndarray = None
    __SPACE: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self, constructorId: int, charsetName: str, charset: codecs.CodecInfo
    ) -> None:
        pass

    @staticmethod
    def QCodec0(charsetName: str) -> "QCodec":
        pass

    @staticmethod
    def QCodec2() -> "QCodec":
        pass

    def _getEncoding(self) -> str:
        pass

    def _doEncoding(self, bytes_: bytes) -> bytes:
        pass

    def _doDecoding(self, bytes_: bytes) -> bytes:
        pass

    def encode0(self, sourceStr: str, sourceCharset: str) -> str:
        pass

    def encode1(self, sourceStr: str, sourceCharset: str) -> str:
        pass

    def encode2(self, sourceStr: str) -> str:
        pass

    def decode0(self, str_: str) -> str:
        pass

    def encode3(self, obj: Any) -> Any:
        pass

    def decode1(self, obj: Any) -> Any:
        pass

    def getCharset(self) -> codecs.CodecInfo:
        pass

    def getDefaultCharset(self) -> str:
        pass

    def isEncodeBlanks(self) -> bool:
        pass

    def setEncodeBlanks(self, b: bool) -> None:
        pass

    # Class Methods End
