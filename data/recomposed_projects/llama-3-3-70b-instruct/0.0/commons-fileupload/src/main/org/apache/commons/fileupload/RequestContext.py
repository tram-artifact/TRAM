from __future__ import annotations

# Imports Begin
from abc import ABC
import io

# Imports End


class RequestContext(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def getCharacterEncoding(self) -> str:
        pass

    def getContentType(self) -> str:
        pass

    def getContentLength(self) -> int:
        pass

    def getInputStream(self) -> io.IOBase:
        pass

    # Class Methods End
