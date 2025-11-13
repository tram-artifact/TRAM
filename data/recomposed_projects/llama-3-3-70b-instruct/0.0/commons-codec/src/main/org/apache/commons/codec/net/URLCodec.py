from __future__ import annotations

# Imports Begin
from src.main.org.apache.commons.codec.BinaryEncoder import BinaryEncoder
from src.main.org.apache.commons.codec.BinaryDecoder import BinaryDecoder
from src.main.org.apache.commons.codec.StringEncoder import StringEncoder
from src.main.org.apache.commons.codec.StringDecoder import StringDecoder
from typing import Set
import numpy as np
from io import BytesIO
from typing import Union
import codecs
from typing import Any

# Imports End


class URLCodec(BinaryEncoder, BinaryDecoder, StringEncoder, StringDecoder):

    # Class Fields Begin
    _charset: str = None
    _ESCAPE_CHAR: int = None
    _WWW_FORM_URL: set = None
    __WWW_FORM_URL_SAFE: np.ndarray = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, charset: str) -> None:
        pass

    @staticmethod
    def URLCodec1() -> "URLCodec":
        pass

    @staticmethod
    def encodeUrl(urlsafe: set, bytes_: bytes) -> bytes:
        pass

    @staticmethod
    def decodeUrl(bytes_: bytes) -> bytes:
        pass

    def encode0(self, bytes_: bytes) -> bytes:
        pass

    def decode0(self, bytes_: bytes) -> bytes:
        pass

    def encode1(self, str_: str, charsetName: str) -> str:
        pass

    def encode2(self, str_: str) -> str:
        pass

    def decode1(self, str_: str, charsetName: str) -> str:
        pass

    def decode2(self, str_: str) -> str:
        pass

    def encode3(self, obj: Any) -> Any:
        pass

    def decode3(self, obj: Any) -> Any:
        pass

    def getDefaultCharset(self) -> str:
        pass

    def getEncoding(self) -> str:
        pass

    # Class Methods End
