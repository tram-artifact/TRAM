from __future__ import annotations

# Imports Begin
from abc import ABC

# Imports End


class Closeable(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def close(self) -> None:
        pass

    def isClosed(self) -> bool:
        pass

    # Class Methods End
