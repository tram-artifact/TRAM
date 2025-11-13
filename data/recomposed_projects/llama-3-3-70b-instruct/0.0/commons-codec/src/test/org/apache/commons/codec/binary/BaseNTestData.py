from __future__ import annotations

# Imports Begin
import unittest
import pytest
import io
from typing import Union
from io import BytesIO
import typing
import ctypes
import random
import numpy as np

# Imports End


class BaseNTestData:

    # Class Fields Begin
    __SIZE_KEY: int = None
    __LAST_READ_KEY: int = None
    DECODED: bytes = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def streamToBytes0(in_: io.BytesIO) -> bytes:
        pass

    @staticmethod
    def streamToBytes1(in_: io.BytesIO, buf: bytes) -> bytes:
        pass

    @staticmethod
    def __fill(buf: bytes, offset: int, in_: io.BytesIO) -> typing.List[int]:
        pass

    @staticmethod
    def __resizeArray(bytes_: bytes) -> bytes:
        pass

    @staticmethod
    def randomData(codec: "BaseNCodec", size: int) -> list[np.ndarray]:
        pass

    @staticmethod
    def bytesContain(bytes_: bytes, c: int) -> bool:
        pass

    # Class Methods End
