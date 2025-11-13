from __future__ import annotations

# Imports Begin
from typing import Union
from typing import Optional
import charset_normalizer
import codecs

# Imports End


class StringUtils:

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def equals(cs1: Union[str, bytes], cs2: Union[str, bytes]) -> bool:
        pass

    @staticmethod
    def __getByteBuffer(
        string: str, charset: str
    ) -> Union[bytes, bytearray, memoryview]:
        pass

    @staticmethod
    def getByteBufferUtf8(string: str) -> Union[bytes, bytearray, memoryview]:
        pass

    @staticmethod
    def __getBytes(string: str, charset: str) -> bytes:
        pass

    @staticmethod
    def getBytesIso8859_1(string: str) -> bytes:
        pass

    @staticmethod
    def getBytesUnchecked(string: str, charsetName: str) -> bytes:
        pass

    @staticmethod
    def getBytesUsAscii(string: str) -> bytes:
        pass

    @staticmethod
    def getBytesUtf16(string: str) -> bytes:
        pass

    @staticmethod
    def getBytesUtf16Be(string: str) -> bytes:
        pass

    @staticmethod
    def getBytesUtf16Le(string: str) -> bytes:
        pass

    @staticmethod
    def getBytesUtf8(string: str) -> bytes:
        pass

    @staticmethod
    def __newIllegalStateException(
        charsetName: str, e: UnicodeEncodeError
    ) -> RuntimeError:
        pass

    @staticmethod
    def __newString0(bytes_: bytes, charset: str) -> Optional[str]:
        pass

    @staticmethod
    def newString1(bytes_: bytes, charsetName: str) -> str:
        pass

    @staticmethod
    def newStringIso8859_1(bytes_: bytes) -> str:
        pass

    @staticmethod
    def newStringUsAscii(bytes_: bytes) -> str:
        pass

    @staticmethod
    def newStringUtf16(bytes_: bytes) -> str:
        pass

    @staticmethod
    def newStringUtf16Be(bytes_: bytes) -> str:
        pass

    @staticmethod
    def newStringUtf16Le(bytes_: bytes) -> str:
        pass

    @staticmethod
    def newStringUtf8(bytes_: bytes) -> str:
        pass

    # Class Methods End
