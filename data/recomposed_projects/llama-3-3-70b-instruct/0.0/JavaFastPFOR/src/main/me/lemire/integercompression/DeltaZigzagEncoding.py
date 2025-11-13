from __future__ import annotations

# Imports Begin
from typing import List
import numpy as np

# Imports End


class DeltaZigzagEncoding:

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    # Class Methods End

    pass


class Context:

    # Class Fields Begin
    contextValue: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, contextValue: int) -> None:
        pass

    def setContextValue(self, contextValue: int) -> None:
        pass

    def getContextValue(self) -> int:
        pass

    # Class Methods End


class Encoder(Context):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def __init__(self, contextValue: int) -> None:
        pass

    def encodeInt(self, value: int) -> int:
        pass

    def encodeArray0(
        self, src: list[int], srcoff: int, length: int, dst: list[int], dstoff: int
    ) -> list[int]:
        pass

    def encodeArray1(
        self, src: List[int], srcoff: int, length: int, dst: List[int]
    ) -> List[int]:
        pass

    def encodeArray2(self, src: list[int], offset: int, length: int) -> list[int]:
        pass

    def encodeArray3(self, src: list[int]) -> list[int]:
        pass

    # Class Methods End


class Decoder(Context):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def __init__(self, contextValue: int) -> None:
        pass

    def decodeInt(self, value: int) -> int:
        pass

    def decodeArray0(
        self, src: list[int], srcoff: np.int32, length: int, dst: list[int], dstoff: int
    ) -> list[int]:
        pass

    def decodeArray1(self, src: list[int], offset: int, length: int) -> list[int]:
        pass

    def decodeArray2(self, src: list[int]) -> list[int]:
        pass

    # Class Methods End
