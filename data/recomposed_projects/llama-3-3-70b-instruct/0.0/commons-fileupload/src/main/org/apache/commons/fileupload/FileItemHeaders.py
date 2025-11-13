from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import Iterator

# Imports End


class FileItemHeaders(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def getHeader(self, name: str) -> str:
        pass

    def getHeaders(self, name: Iterator[str]) -> Iterator[str]:
        pass

    def getHeaderNames(self) -> Iterator[str]:
        pass

    # Class Methods End
