from __future__ import annotations

# Imports Begin
import ctypes
import struct

# Imports End


class XXHash32:

    # Class Fields Begin
    __BUF_SIZE: int = None
    __ROTATE_BITS: int = None
    __PRIME1: int = None
    __PRIME2: int = None
    __PRIME3: int = None
    __PRIME4: int = None
    __PRIME5: int = None
    __oneByte: bytes = None
    __state: list[int] = None
    __buffer: bytes = None
    __seed: int = None
    __totalLen: int = None
    __pos: int = None
    __stateUpdated: bool = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, seed: int) -> None:
        pass

    @staticmethod
    def XXHash321() -> "XXHash32":
        pass

    def reset(self) -> None:
        pass

    def update0(self, b: ctypes.c_int) -> None:
        pass

    def update1(self, b: bytes, off: int, len_: int) -> None:
        pass

    def getValue(self) -> ctypes.c_long:
        pass

    @staticmethod
    def __getInt(buffer: bytes, idx: int) -> int:
        pass

    def __initializeState(self) -> None:
        pass

    def __process(self, b: bytes, offset: ctypes.c_int) -> None:
        pass

    # Class Methods End
