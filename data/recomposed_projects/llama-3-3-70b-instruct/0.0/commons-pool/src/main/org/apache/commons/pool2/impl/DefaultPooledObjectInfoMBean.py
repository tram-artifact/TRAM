from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import Union

# Imports End


class DefaultPooledObjectInfoMBean(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def getBorrowedCount(self) -> int:
        pass

    def getCreateTime(self) -> int:
        pass

    def getCreateTimeFormatted(self) -> str:
        pass

    def getLastBorrowTime(self) -> int:
        pass

    def getLastBorrowTimeFormatted(self) -> str:
        pass

    def getLastBorrowTrace(self) -> str:
        pass

    def getLastReturnTime(self) -> int:
        pass

    def getLastReturnTimeFormatted(self) -> str:
        pass

    def getPooledObjectToString(self) -> str:
        pass

    def getPooledObjectType(self) -> str:
        pass

    # Class Methods End
