from __future__ import annotations

# Imports Begin
import unittest
import pytest
import io
import gzip
import io
from io import StringIO
from typing import Any
import csv
import re
from typing import Union
from typing import List
from io import TextIOWrapper
from csv import reader
from typing import Iterator

# Imports End


class CSVBenchmark:

    # Class Fields Begin
    __data: str = None
    # Class Fields End

    # Class Methods Begin
    def init(self) -> None:
        pass

    def __getReader(self) -> StringIO:
        pass

    def read(self, bh: Any) -> int:
        pass

    def scan(self, bh: Any) -> int:
        pass

    def split(self, bh: Any) -> int:
        pass

    def parseCommonsCSV(self, bh: Any) -> int:
        pass

    def parseGenJavaCSV(self, bh: Any) -> int:
        pass

    def parseJavaCSV(self, bh: Any) -> int:
        pass

    def parseOpenCSV(self, bh: Any) -> int:
        pass

    def parseSkifeCSV(self, bh: Any) -> int:
        pass

    def parseSuperCSV(self, bh: Any) -> int:
        pass

    # Class Methods End


class CountingReaderCallback:

    # Class Fields Begin
    count: int = None
    # Class Fields End

    # Class Methods Begin
    def onRow(self, fields: List[str]) -> None:
        pass

    # Class Methods End
