from __future__ import annotations

# Imports Begin
import unittest
import pytest
import ctypes
from typing import Union
from src.test.org.apache.commons.codec.binary.HexTest import HexTest

# Imports End


class AllocateDirectHexTest(HexTest):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def _allocate(self, capacity: ctypes.c_int) -> Union[bytes, bytearray, memoryview]:
        pass

    # Class Methods End
