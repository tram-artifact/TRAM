from __future__ import annotations

# Imports Begin
import unittest
import pytest
import pathlib
from pathlib import Path
from typing import Iterator
import io
from typing import List
import csv
from urllib.parse import urlparse
from typing import Optional

# Imports End


class CSVFileParserTest:

    # Class Fields Begin
    __BASE_DIR: pathlib.Path = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def generateData() -> Iterator[Path]:
        pass

    def __readTestData(self, reader: io.TextIOWrapper) -> str:
        pass

    def testCSVFile(self, testFile: pathlib.Path) -> None:
        pass

    def testCSVUrl(self, testFile: pathlib.Path) -> None:
        pass

    # Class Methods End
