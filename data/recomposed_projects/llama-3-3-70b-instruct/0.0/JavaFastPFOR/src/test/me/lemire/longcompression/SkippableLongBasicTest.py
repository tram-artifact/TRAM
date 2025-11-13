from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import List
import array
import importlib

# Imports End


class SkippableLongBasicTest(unittest.TestCase):

    # Class Fields Begin
    codecs: List[SkippableLongCODEC] = None
    # Class Fields End

    # Class Methods Begin
    def consistentTest_test0_decomposed(self) -> None:
        pass

    def varyingLengthTest_test0_decomposed(self) -> None:
        pass

    def varyingLengthTest2_test0_decomposed(self) -> None:
        pass

    # Class Methods End
