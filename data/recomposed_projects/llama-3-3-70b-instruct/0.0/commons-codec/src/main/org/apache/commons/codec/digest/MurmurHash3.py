from __future__ import annotations

# Imports Begin
import sys
import ctypes
import hashlib
import numpy as np
import typing
import struct

# Imports End


class MurmurHash3:

    # Class Fields Begin
    NULL_HASHCODE: int = None
    DEFAULT_SEED: int = None
    LONG_BYTES: int = None
    INTEGER_BYTES: int = None
    SHORT_BYTES: int = None
    __C1_32: int = None
    __C2_32: int = None
    __R1_32: int = None
    __R2_32: int = None
    __M_32: int = None
    __N_32: int = None
    __C1: int = None
    __C2: int = None
    __R1: int = None
    __R2: int = None
    __R3: int = None
    __M: int = None
    __N1: int = None
    __N2: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self) -> None:
        pass

    @staticmethod
    def hash320(data1: int, data2: int) -> int:
        pass

    @staticmethod
    def hash321(
        data1: ctypes.c_long, data2: ctypes.c_long, seed: ctypes.c_int
    ) -> ctypes.c_int:
        pass

    @staticmethod
    def hash322(data: int) -> int:
        pass

    @staticmethod
    def hash323(data: ctypes.c_long, seed: ctypes.c_int) -> ctypes.c_int:
        pass

    @staticmethod
    def hash324(data: bytes) -> int:
        pass

    @staticmethod
    def hash325(data: str) -> int:
        pass

    @staticmethod
    def hash326(data: bytes, length: int) -> int:
        pass

    @staticmethod
    def hash327(data: bytes, length: int, seed: int) -> int:
        pass

    @staticmethod
    def hash328(
        data: bytes, offset: ctypes.c_int, length: ctypes.c_int, seed: ctypes.c_int
    ) -> ctypes.c_int:
        pass

    @staticmethod
    def hash32x860(data: bytes) -> int:
        pass

    @staticmethod
    def hash32x861(
        data: bytes, offset: ctypes.c_int, length: ctypes.c_int, seed: ctypes.c_int
    ) -> ctypes.c_int:
        pass

    @staticmethod
    def hash640(data: ctypes.c_long) -> ctypes.c_long:
        pass

    @staticmethod
    def hash641(data: ctypes.c_int) -> ctypes.c_long:
        pass

    @staticmethod
    def hash642(data: np.int16) -> ctypes.c_long:
        pass

    @staticmethod
    def hash643(data: bytes) -> int:
        pass

    @staticmethod
    def hash644(data: bytes, offset: int, length: int) -> int:
        pass

    @staticmethod
    def hash645(data: bytes, offset: int, length: int, seed: int) -> ctypes.c_long:
        pass

    @staticmethod
    def hash1280(data: bytes) -> typing.List[int]:
        pass

    @staticmethod
    def hash128x640(data: bytes) -> np.ndarray:
        pass

    @staticmethod
    def hash1281(data: str) -> np.ndarray:
        pass

    @staticmethod
    def hash1282(data: bytes, offset: int, length: int, seed: int) -> np.ndarray:
        pass

    @staticmethod
    def hash128x641(data: bytes, offset: int, length: int, seed: int) -> np.ndarray:
        pass

    @staticmethod
    def __hash128x64Internal(
        data: bytes, offset: int, length: int, seed: int
    ) -> np.ndarray:
        pass

    @staticmethod
    def __getLittleEndianLong(data: bytes, index: ctypes.c_int) -> int:
        pass

    @staticmethod
    def __getLittleEndianInt(data: bytes, index: int) -> int:
        pass

    @staticmethod
    def __mix32(k: ctypes.c_int, hash_: ctypes.c_int) -> ctypes.c_int:
        pass

    @staticmethod
    def __fmix32(hash_: int) -> int:
        pass

    @staticmethod
    def __fmix64(hash_: ctypes.c_longlong) -> ctypes.c_longlong:
        pass

    # Class Methods End


class IncrementalHash32x86:

    # Class Fields Begin
    __unprocessedLength: int = None
    __totalLen: int = None
    __hash: int = None
    __BLOCK_SIZE: int = None
    __unprocessed: bytes = None
    # Class Fields End

    # Class Methods Begin
    def start(self, seed: int) -> None:
        pass

    def add(self, data: bytes, offset: int, length: int) -> None:
        pass

    def end(self) -> int:
        pass

    def finalise(
        self,
        hash_: ctypes.c_int,
        unprocessedLength: ctypes.c_int,
        unprocessed: bytes,
        totalLen: ctypes.c_int,
    ) -> ctypes.c_int:
        pass

    @staticmethod
    def __orBytes(b1: int, b2: int, b3: ctypes.c_byte, b4: int) -> int:
        pass

    # Class Methods End


class IncrementalHash32(IncrementalHash32x86):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def finalise(
        self,
        hash_: ctypes.c_int,
        unprocessedLength: ctypes.c_int,
        unprocessed: bytes,
        totalLen: ctypes.c_int,
    ) -> ctypes.c_int:
        pass

    # Class Methods End
