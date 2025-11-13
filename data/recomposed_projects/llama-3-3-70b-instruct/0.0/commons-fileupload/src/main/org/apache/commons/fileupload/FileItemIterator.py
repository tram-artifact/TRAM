from __future__ import annotations

# Imports Begin
from abc import ABC

# Imports End


class FileItemIterator(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def hasNext(self) -> bool:
        pass

    def next_(self) -> "FileItemStream":
        pass

    # Class Methods End
