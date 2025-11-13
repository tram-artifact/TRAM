from __future__ import annotations

# Imports Begin
import unittest
import pytest
from pathlib import Path
from typing import Optional
from urllib.parse import urlparse
from pathlib import Path
import urllib
import os
from typing import List
from typing import List, Tuple
from io import BytesIO
from typing import Union
import io

# Imports End


class XXHash32Test(unittest.TestCase):

    # Class Fields Begin
    __file: Path = None
    __expectedChecksum: str = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, path: str, c: str) -> None:
        pass

    @staticmethod
    def factory() -> List[Tuple[str, str]]:
        pass

    @staticmethod
    def __toByteArray(input_: BytesIO) -> bytes:
        pass

    @staticmethod
    def __copy(input_: io.BytesIO, output: io.BytesIO, buffersize: int) -> int:
        pass

    def verifyChecksum_test0_decomposed(self) -> None:
        pass

    def verifyChecksum_test1_decomposed(self) -> None:
        pass

    def verifyChecksum_test2_decomposed(self) -> None:
        pass

    def verifyChecksum_test3_decomposed(self) -> None:
        pass

    def verifyChecksum_test4_decomposed(self) -> None:
        pass

    def verifyIncrementalChecksum_test0_decomposed(self) -> None:
        pass

    def verifyIncrementalChecksum_test1_decomposed(self) -> None:
        pass

    def verifyIncrementalChecksum_test2_decomposed(self) -> None:
        pass

    def verifyIncrementalChecksum_test3_decomposed(self) -> None:
        pass

    def verifyIncrementalChecksum_test4_decomposed(self) -> None:
        pass

    # Class Methods End
