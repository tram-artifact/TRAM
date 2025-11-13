from __future__ import annotations

# Imports Begin
import unittest
import pytest
import pathlib
import io
from io import TextIOBase
import time
import csv

# Imports End


class PerformanceTest(unittest.TestCase):

    # Class Fields Begin
    __TEST_RESRC: str = None
    __BIG_FILE: pathlib.Path = None
    __max: int = None
    # Class Fields End

    # Class Methods Begin
    def __createBufferedReader(self) -> io.BufferedReader:
        pass

    def __parse(self, reader: TextIOBase, traverseColumns: bool) -> int:
        pass

    def __println(self, s: str) -> None:
        pass

    def __readAll(self, in_: io.TextIOWrapper) -> int:
        pass

    def testParseBigFile(self, traverseColumns: bool) -> int:
        pass

    def testParseBigFileRepeat_test0_decomposed(self) -> None:
        pass

    def testParseBigFileRepeat_test1_decomposed(self) -> None:
        pass

    def testParseBigFileRepeat_test2_decomposed(self) -> None:
        pass

    def testReadBigFile_test0_decomposed(self) -> None:
        pass

    def testReadBigFile_test1_decomposed(self) -> None:
        pass

    def testReadBigFile_test2_decomposed(self) -> None:
        pass

    # Class Methods End
