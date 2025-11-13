from __future__ import annotations

# Imports Begin
from typing import List
import io
import numpy as np
import enum

# Imports End


class BenchmarkCSV:

    # Class Fields Begin
    codecs: "IntegratedIntegerCODEC" = None
    bcodecs: "IntegratedByteIntegerCODEC" = None
    regcodecs: "IntegerCODEC" = None
    regbcodecs: "ByteIntegerCODEC" = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def __loadIntegers(filename: str, f: "Format") -> List[List[int]]:
        pass

    @staticmethod
    def main(args: List[str]) -> None:
        pass

    @staticmethod
    def __bench(
        postings: List[List[int]], cm: "CompressionMode", verbose: bool
    ) -> None:
        pass

    @staticmethod
    def __bytebench(
        postings: List[List[int]], cm: "CompressionMode", verbose: bool
    ) -> None:
        pass

    # Class Methods End


class Format(enum.Enum):

    # Class Fields Begin
    ONEARRAYPERFILE: object = None
    ONEARRAYPERLINE: object = None
    ONEINTPERLINE: object = None
    # Class Fields End

    # Class Methods Begin
    # Class Methods End


class CompressionMode(enum.Enum):

    # Class Fields Begin
    AS_IS: object = None
    DELTA: object = None
    # Class Fields End

    # Class Methods Begin
    # Class Methods End
