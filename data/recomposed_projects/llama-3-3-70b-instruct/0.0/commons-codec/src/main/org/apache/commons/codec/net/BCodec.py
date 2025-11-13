from __future__ import annotations

# Imports Begin
import codecs
from charset_normalizer import from_path
from typing import Optional
from typing import NoReturn
from typing import Any
from src.main.org.apache.commons.codec.net.RFC1522Codec import RFC1522Codec

# Imports End


class BCodec(RFC1522Codec):

    # Class Fields Begin
    __DECODING_POLICY_DEFAULT: "CodecPolicy" = None
    __charset: str = None
    __decodingPolicy: "CodecPolicy" = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def BCodec0() -> "BCodec":
        pass

    @staticmethod
    def BCodec1(charset: codecs.CodecInfo) -> "BCodec":
        pass

    def __init__(self, charset: str, decodingPolicy: "CodecPolicy") -> None:
        pass

    @staticmethod
    def BCodec2(charsetName: str) -> "BCodec":
        pass

    def isStrictDecoding(self) -> bool:
        pass

    def _getEncoding(self) -> str:
        pass

    def _doEncoding(self, bytes_: Optional[bytes]) -> Optional[bytes]:
        pass

    def _doDecoding(self, bytes_: bytes) -> bytes:
        pass

    def encode0(self, strSource: str, sourceCharset: str) -> str:
        pass

    def encode1(self, strSource: str, sourceCharset: str) -> str:
        pass

    def encode2(self, strSource: str) -> str:
        pass

    def decode0(self, value: str) -> str:
        pass

    def encode3(self, value: Any) -> Any:
        pass

    def decode1(self, value: Any) -> Any:
        pass

    def getCharset(self) -> codecs.CodecInfo:
        pass

    def getDefaultCharset(self) -> str:
        pass

    # Class Methods End
