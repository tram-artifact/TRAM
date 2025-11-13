from __future__ import annotations

# Imports Begin
from abc import ABC
from datetime import datetime

# Imports End


class TrackedUse(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def getLastUsed(self) -> int:
        pass

    def getLastUsedInstant(self) -> datetime:
        pass

    # Class Methods End
