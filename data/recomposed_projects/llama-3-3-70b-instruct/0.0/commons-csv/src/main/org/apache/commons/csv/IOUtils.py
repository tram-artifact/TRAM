from __future__ import annotations

# Imports Begin
from io import TextIOBase
from io import IOBase
from typing import IO
import io
import csv
from io import TextIOWrapper
from typing import Sequence
from typing import TypeVar
from typing import TypeVar, Any

# Imports End


class IOUtils:

    # Class Fields Begin
    DEFAULT_BUFFER_SIZE: int = None
    __EOF: int = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def copy0(input_: TextIOBase, output: IOBase) -> int:
        pass

    @staticmethod
    def copy1(input_: io.TextIOWrapper, output: IOBase, buffer: io.StringIO) -> int:
        pass

    @staticmethod
    def copyLarge0(input_: io.TextIOWrapper, output: TextIOWrapper) -> int:
        pass

    @staticmethod
    def copyLarge1(
        input_: TextIOWrapper, output: TextIOWrapper, buffer: Sequence[str]
    ) -> int:
        pass

    @staticmethod
    def rethrow(throwable: BaseException) -> "Exception":
        pass

    def __init__(self) -> None:
        pass

    # Class Methods End
