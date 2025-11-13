from __future__ import annotations

# Imports Begin
from src.main.org.apache.commons.codec.StringEncoder import StringEncoder
from typing import Any
import locale
from abc import ABC
from typing import List

# Imports End


class ColognePhonetic(StringEncoder):

    # Class Fields Begin
    __AEIJOUY: str = None
    __CSZ: tuple[str] = None
    __FPVW: str or list = None
    __GKQ: str = None
    __CKQ: tuple[str] = None
    __AHKLOQRUX: str or list = None
    __SZ: list[str] = None
    __AHKOQUX: str or list = None
    __DTX: tuple[str] = None
    __CHAR_IGNORE: str = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __arrayContains(arr: list, key: str) -> bool:
        pass

    def colognePhonetic(self, text: str) -> str:
        pass

    def encode0(self, object_: Any) -> Any:
        pass

    def encode1(self, text: str) -> str:
        pass

    def isEncodeEqual(self, text1: str, text2: str) -> bool:
        pass

    def __preprocess(self, text: str) -> list[str]:
        pass

    # Class Methods End


class CologneBuffer(ABC):

    # Class Fields Begin
    _data: bytes = None
    _length: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, constructorId: int, data: list[str], buffSize: int) -> None:
        pass

    def _copyData(self, start: int, length: int) -> List[str]:
        pass

    def length(self) -> int:
        pass

    def toString(self) -> str:
        pass

    def isEmpty(self) -> bool:
        pass

    # Class Methods End


class CologneOutputBuffer(CologneBuffer):

    # Class Fields Begin
    __lastCode: str = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, buffSize: int) -> None:
        pass

    def put(self, code: str) -> None:
        pass

    def _copyData(self, start: int, length: int) -> list[str]:
        pass

    # Class Methods End


class CologneInputBuffer(CologneBuffer):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def __init__(self, data: list[str]) -> None:
        pass

    def _copyData(self, start: int, length: int) -> list[str]:
        pass

    def getNextChar(self) -> str:
        pass

    def _getNextPos(self) -> int:
        pass

    def removeNext(self) -> str:
        pass

    # Class Methods End
