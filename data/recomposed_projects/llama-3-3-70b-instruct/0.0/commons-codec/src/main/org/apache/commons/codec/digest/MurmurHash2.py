from __future__ import annotations

# Imports Begin
import codecs
import sys
import ctypes
import struct

# Imports End


class MurmurHash2:

    # Class Fields Begin
    __M32: int = None
    __R32: int = None
    __M64: int = None
    __R64: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    @staticmethod
    def hash320(data: bytes, length: int, seed: int) -> int:
        pass

    @staticmethod
    def hash321(data: bytes, length: int) -> int:
        pass

    @staticmethod
    def hash322(text: str) -> int:
        pass

    @staticmethod
    def hash323(text: str, from_: int, length: int) -> int:
        pass

    @staticmethod
    def hash640(data: bytes, length: int, seed: ctypes.c_int) -> ctypes.c_long:
        pass

    @staticmethod
    def hash641(data: bytes, length: int) -> int:
        pass

    @staticmethod
    def hash642(text: str) -> ctypes.c_long:
        pass

    @staticmethod
    def hash643(text: str, from_: int, length: int) -> int:
        pass

    @staticmethod
    def __getLittleEndianInt(data: bytes, index: int) -> int:
        pass

    @staticmethod
    def __getLittleEndianLong(data: bytes, index: ctypes.c_int) -> int:
        pass

    # Class Methods End
