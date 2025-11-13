from __future__ import annotations

# Imports Begin
from abc import ABC

# Imports End


class FileItemHeadersSupport(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def getHeaders(self) -> "FileItemHeaders":
        pass

    def setHeaders(self, headers: "FileItemHeaders") -> None:
        pass

    # Class Methods End
