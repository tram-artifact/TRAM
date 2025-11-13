from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import List
import io
from typing import Type
from typing import Optional
from abc import ABC

# Imports End


class CharSequenceUtilsTest(unittest.TestCase):

    # Class Fields Begin
    __TEST_DATA: List[TestData] = None
    # Class Fields End

    # Class Methods Begin
    def testRegionMatches_test0_decomposed(self) -> None:
        pass

    def testConstructor_test0_decomposed(self) -> None:
        pass

    # Class Methods End


class TestData:

    # Class Fields Begin
    source: str = None
    ignoreCase: bool = None
    toffset: int = None
    other: str = None
    ooffset: int = None
    len: int = None
    expected: bool = None
    throwable: Type[BaseException] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        constructorId: int,
        expected: bool,
        ooffset: int,
        source: str,
        throwable: Type[Exception],
        toffset: int,
        ignoreCase: bool,
        other: str,
        len_: int,
    ) -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End


class RunTest(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def invoke(self) -> bool:
        pass

    def run(self, data: "TestData", id_: str) -> None:
        pass

    # Class Methods End
