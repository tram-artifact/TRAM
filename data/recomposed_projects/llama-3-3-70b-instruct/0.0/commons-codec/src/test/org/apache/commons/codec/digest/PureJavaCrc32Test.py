from __future__ import annotations

# Imports Begin
import unittest
import pytest
import random
from typing import List
import io
from typing import Type, List, TypeVar
from typing import List, Type, Protocol
from typing import Optional
import sys
from typing import Protocol
import threading
from typing import TypeVar, Callable
import os

# Imports End


class PureJavaCrc32Test(unittest.TestCase):

    # Class Fields Begin
    __theirs: object = None
    __ours: "PureJavaCrc32" = None
    # Class Fields End

    # Class Methods Begin
    def __checkOnBytes(self, bytes_: bytes, print_: bool) -> None:
        pass

    def __checkSame(self) -> None:
        pass

    def testCorrectness_test0_decomposed(self) -> None:
        pass

    def testCorrectness_test1_decomposed(self) -> None:
        pass

    def testCorrectness_test2_decomposed(self) -> None:
        pass

    def testCorrectness_test3_decomposed(self) -> None:
        pass

    def testCorrectness_test4_decomposed(self) -> None:
        pass

    def testCorrectness_test5_decomposed(self) -> None:
        pass

    def testCorrectness_test6_decomposed(self) -> None:
        pass

    def testCorrectness_test7_decomposed(self) -> None:
        pass

    # Class Methods End


class Table:

    # Class Fields Begin
    __tables: List[List[int]] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, nBits: int, nTables: int, polynomial: int) -> None:
        pass

    def toStrings(self, nameformat: List[str]) -> List[str]:
        pass

    def toString(self) -> str:
        pass

    @staticmethod
    def main(args: list[str]) -> None:
        pass

    # Class Methods End


class PerformanceTest:

    # Class Fields Begin
    MAX_LEN: int = None
    BYTES_PER_SIZE: int = None
    zip: List[Type["Checksum"]] = None
    CRCS: List[Type] = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def main(args: str) -> None:
        pass

    @staticmethod
    def __printCell(s: str, width: int, out: io.TextIOWrapper) -> None:
        pass

    @staticmethod
    def __doBench0(crcs: List[Type], out: io.TextIOWrapper) -> None:
        pass

    @staticmethod
    def __doBench1(
        crcs: List[Type], bytes_: bytes, size: int, out: io.TextIOWrapper
    ) -> None:
        pass

    @staticmethod
    def __doBench2(
        clazz: List[Type["Checksum"]], numThreads: int, bytes_: bytes, size: int
    ) -> "BenchResult":
        pass

    @staticmethod
    def __printSystemProperties(out: io.TextIOWrapper) -> None:
        pass

    # Class Methods End


class BenchResult:

    # Class Fields Begin
    value: int = None
    mbps: float = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, value: int, mbps: float) -> None:
        pass

    # Class Methods End
