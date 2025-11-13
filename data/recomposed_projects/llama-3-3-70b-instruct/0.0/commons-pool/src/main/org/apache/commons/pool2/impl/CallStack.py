from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TextIO

# Imports End


class CallStack(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def clear(self) -> None:
        pass

    def fillInStackTrace(self) -> None:
        pass

    def printStackTrace(self, writer: TextIO) -> bool:
        pass

    # Class Methods End
