from __future__ import annotations

# Imports Begin
import unittest
import pytest
import pathlib
import numpy as np
import io
from typing import Any
from io import BytesIO
import pickle
import pickle
from io import BytesIO

# Imports End


class DiskFileItemSerializeTest:

    # Class Fields Begin
    __REPO: pathlib.Path = None
    __textContentType: str = None
    __threshold: int = None
    # Class Fields End

    # Class Methods Begin
    def __compareBytes(self, text: str, origBytes: bytes, newBytes: bytes) -> None:
        pass

    def __createContentBytes(self, size: int) -> bytes:
        pass

    def __serialize(self, target: Any) -> io.BytesIO:
        pass

    def __deserialize(self, baos: io.BytesIO) -> object:
        pass

    # Class Methods End
