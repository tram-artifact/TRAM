from __future__ import annotations

# Imports Begin
import numpy as np
import sys
from typing import Optional
from typing import NoReturn
from typing import Union
import ctypes
import struct
import typing
from typing import List

# Imports End


class Blake3:

    # Class Fields Begin
    __CHUNK_START: int = None
    __CHUNK_END: int = None
    __PARENT: int = None
    __ROOT: int = None
    __KEYED_HASH: int = None
    __DERIVE_KEY_CONTEXT: int = None
    __DERIVE_KEY_MATERIAL: int = None
    __engineState: "EngineState" = None
    __MSG_SCHEDULE: np.ndarray = None
    __INT_BYTES: int = None
    __BLOCK_LEN: int = None
    __BLOCK_INTS: int = None
    __KEY_LEN: int = None
    __KEY_INTS: int = None
    __OUT_LEN: int = None
    __CHUNK_LEN: int = None
    __CHAINING_VALUE_INTS: int = None
    __IV: list[int] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, key: list[int], flags: int) -> None:
        pass

    def reset(self) -> None:
        pass

    def update0(self, in_: bytes) -> None:
        pass

    def update1(self, in_: bytes, offset: int, length: int) -> None:
        pass

    def doFinalize0(self, out: bytes) -> None:
        pass

    def doFinalize1(self, out: bytes, offset: int, length: int) -> None:
        pass

    def doFinalize2(self, nrBytes: int) -> bytes:
        pass

    @staticmethod
    def initHash() -> "Blake3":
        pass

    @staticmethod
    def initKeyedHash(key: bytes) -> "Blake3":
        pass

    @staticmethod
    def initKeyDerivationFunction(kdfContext: bytes) -> "Blake3":
        pass

    @staticmethod
    def hash_(data: bytes) -> bytes:
        pass

    @staticmethod
    def keyedHash(key: bytes, data: bytes) -> bytes:
        pass

    @staticmethod
    def __checkBufferArgs(buffer: bytes, offset: int, length: int) -> None:
        pass

    @staticmethod
    def __packInt(
        value: ctypes.c_int, dst: bytes, off: ctypes.c_int, len_: ctypes.c_int
    ) -> None:
        pass

    @staticmethod
    def __unpackInt(buf: bytes, off: int) -> int:
        pass

    @staticmethod
    def __unpackInts(buf: bytes, nrInts: int) -> list[int]:
        pass

    @staticmethod
    def __g(state: list[int], a: int, b: int, c: int, d: int, mx: int, my: int) -> None:
        pass

    @staticmethod
    def __round_(state: list[int], msg: list[int], schedule: bytes) -> None:
        pass

    @staticmethod
    def __compress(
        chainingValue: np.ndarray,
        blockWords: np.ndarray,
        blockLength: int,
        counter: int,
        flags: int,
    ) -> np.ndarray:
        pass

    @staticmethod
    def __parentOutput(
        leftChildCV: np.ndarray, rightChildCV: np.ndarray, key: np.ndarray, flags: int
    ) -> "Output":
        pass

    @staticmethod
    def __parentChainingValue(
        leftChildCV: list[int], rightChildCV: list[int], key: list[int], flags: int
    ) -> list[int]:
        pass

    # Class Methods End


class Output:

    # Class Fields Begin
    __inputChainingValue: list[int] = None
    __blockWords: list[int] = None
    __counter: int = None
    __blockLength: int = None
    __flags: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        inputChainingValue: List[int],
        blockWords: List[int],
        counter: int,
        blockLength: int,
        flags: int,
    ) -> None:
        pass

    def chainingValue(self) -> List[int]:
        pass

    def rootOutputBytes(self, out: bytes, offset: int, length: int) -> None:
        pass

    # Class Methods End


class ChunkState:

    # Class Fields Begin
    __chainingValue: list[int] = None
    __chunkCounter: int = None
    __flags: int = None
    __block: bytes = None
    __blockLength: int = None
    __blocksCompressed: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, key: list[int], chunkCounter: int, flags: int) -> None:
        pass

    def length(self) -> int:
        pass

    def startFlag(self) -> int:
        pass

    def update(self, input_: bytes, offset: np.int32, length: np.int32) -> None:
        pass

    def output(self) -> "Output":
        pass

    # Class Methods End


class EngineState:

    # Class Fields Begin
    __key: list[int] = None
    __flags: int = None
    __cvStack: List[List[int]] = None
    __stackLen: int = None
    __state: "ChunkState" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, key: List[int], flags: int) -> None:
        pass

    def inputData(self, in_: bytes, offset: int, length: int) -> None:
        pass

    def outputHash(self, out: bytes, offset: int, length: int) -> None:
        pass

    def reset(self) -> None:
        pass

    def __addChunkCV(self, firstCV: list[int], totalChunks: int) -> None:
        pass

    def __pushCV(self, cv: List[int]) -> None:
        pass

    def __popCV(self) -> list[int]:
        pass

    # Class Methods End
