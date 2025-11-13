from __future__ import annotations

# Imports Begin
from io import IOBase
from typing import IO
from typing import List
from typing import List, Any
from contextlib import closing
from io import IOBase
from typing import Any
import csv
from typing import Iterable
from typing import Iterable, Any
from typing import Any, Iterable, Union

# Imports End


class CSVPrinter:

    # Class Fields Begin
    __appendable: IOBase = None
    __format: "CSVFormat" = None
    __newRecord: bool = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, appendable: IO, format_: "CSVFormat") -> None:
        pass

    def close(self) -> None:
        pass

    def close0(self) -> None:
        pass

    def close1(self, flush: bool) -> None:
        pass

    def flush(self) -> None:
        pass

    def getOut(self) -> IOBase:
        pass

    def print_(self, value: Any) -> None:
        pass

    def printComment(self, comment: str) -> None:
        pass

    def println(self) -> None:
        pass

    def printRecord0(self, values: Iterable[object]) -> None:
        pass

    def printRecord1(self) -> None:
        pass

    def printRecord2(self, values: Iterable[Any]) -> None:
        pass

    def __printRecordObject(self, value: Any) -> None:
        pass

    def printRecords0(self, values: Iterable[object]) -> None:
        pass

    def printRecords1(self) -> None:
        pass

    # Class Methods End
