from __future__ import annotations

# Imports Begin
from datetime import datetime
from typing import Any
from io import StringIO
import io
from src.main.org.apache.commons.pool2.impl.DefaultPooledObjectInfoMBean import (
    DefaultPooledObjectInfoMBean,
)

# Imports End


class DefaultPooledObjectInfo(DefaultPooledObjectInfoMBean):

    # Class Fields Begin
    __PATTERN: str = None
    __pooledObject: Any = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, pooledObject: Any) -> None:
        pass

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

    def __getTimeFormatted(self, millis: int) -> str:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
