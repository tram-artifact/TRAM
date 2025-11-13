from __future__ import annotations

# Imports Begin
import numpy as np
from typing import Union
import random
from typing import NoReturn
import io
import codecs
import struct

# Imports End


class UnixCrypt:

    # Class Fields Begin
    __SPTRANS: np.ndarray = None
    __CON_SALT: np.ndarray = None
    __COV2CHAR: int = None
    __SALT_CHARS: str = None
    __SHIFT2: bool = None
    __SKB: np.ndarray = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def crypt0(original: bytes) -> str:
        pass

    @staticmethod
    def crypt1(original: bytes, salt: str) -> str:
        pass

    @staticmethod
    def crypt2(original: str) -> str:
        pass

    @staticmethod
    def crypt3(original: str, salt: str) -> str:
        pass

    @staticmethod
    def __body(schedule: int, eSwap0: int, eSwap1: int) -> list[int]:
        pass

    @staticmethod
    def __byteToUnsigned(b: np.int8) -> np.int32:
        pass

    @staticmethod
    def __dEncrypt(el: int, r: int, s: int, e0: int, e1: int, sArr: int) -> int:
        pass

    @staticmethod
    def __desSetKey(key: int) -> list[int]:
        pass

    @staticmethod
    def __fourBytesToInt(b: int, offset: int) -> int:
        pass

    @staticmethod
    def __hPermOp(a: int, n: int, m: int) -> int:
        pass

    @staticmethod
    def __intToFourBytes(iValue: int, b: int, offset: int) -> None:
        pass

    @staticmethod
    def __permOp(a: int, b: int, n: int, m: int, results: int) -> None:
        pass

    # Class Methods End
