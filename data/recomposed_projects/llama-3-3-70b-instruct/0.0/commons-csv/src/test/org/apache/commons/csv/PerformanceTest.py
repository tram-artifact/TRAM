from __future__ import annotations

# Imports Begin
import unittest
import pytest
import numpy as np
import pathlib
import io
import codecs
from typing import Type
from typing import Callable
import typing
from typing import Iterable
import csv
from typing import List
import gzip
import io
import time
from abc import ABC

# Imports End


class PerformanceTest:

    # Class Fields Begin
    __PROPERTY_NAMES: list[str] = None
    __max: int = None
    __num: int = None
    __ELAPSED_TIMES: np.ndarray = None
    __format: "CSVFormat" = None
    __TEST_RESRC: str = None
    __BIG_FILE: pathlib.Path = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __createReader() -> io.TextIOWrapper:
        pass

    @staticmethod
    def __createTestCSVLexer(test: str, input_: "ExtendedBufferedReader") -> "Lexer":
        pass

    @staticmethod
    def __getLexerCtor(
        clazz: str,
    ) -> Callable[[CSVFormat, ExtendedBufferedReader], Lexer]:
        pass

    @staticmethod
    def __iterate(iterable: Iterable[CSVRecord]) -> "Stats":
        pass

    @staticmethod
    def main(args: List[str]) -> None:
        pass

    @staticmethod
    def __readAll(in_: io.TextIOWrapper, split: bool) -> "Stats":
        pass

    @staticmethod
    def __show0() -> None:
        pass

    @staticmethod
    def __show1(msg: str, s: "Stats", start: int) -> None:
        pass

    @staticmethod
    def __testCSVLexer(newToken: bool, test: str) -> None:
        pass

    @staticmethod
    def __testExtendedBuffer(makeString: bool) -> None:
        pass

    @staticmethod
    def __testParseCommonsCSV() -> None:
        pass

    @staticmethod
    def __testParsePath() -> None:
        pass

    @staticmethod
    def __testParsePathDoubleBuffering() -> None:
        pass

    @staticmethod
    def __testParser(msg: str, fac: "CSVParserFactory") -> None:
        pass

    @staticmethod
    def __testParseURL() -> None:
        pass

    @staticmethod
    def __testReadBigFile(split: bool) -> None:
        pass

    # Class Methods End


class CSVParserFactory(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def createParser(self) -> "CSVParser":
        pass

    # Class Methods End


class Stats:

    # Class Fields Begin
    count: int = None
    fields: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, c: int, f: int) -> None:
        pass

    # Class Methods End
