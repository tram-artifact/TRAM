from __future__ import annotations

# Imports Begin
from abc import ABC
from typing import TypeVar, Generic
from collections import deque
from typing import TypeVar, Deque, Generic, Type
from typing import Deque, TypeVar, Generic
from typing import Any
from datetime import datetime, timedelta
from datetime import timedelta
from typing import TypeVar, Any
from io import TextIOWrapper
from typing import IO

# Imports End


class PooledObject(ABC):

    # Class Fields Begin
    # Class Fields End

    # Class Methods Begin
    def allocate(self) -> bool:
        pass

    def compareTo(self, other: "PooledObject") -> int:
        pass

    def deallocate(self) -> bool:
        pass

    def endEvictionTest(self, idleQueue: deque) -> bool:
        pass

    def equals(self, obj: Any) -> bool:
        pass

    def getActiveDuration(self) -> timedelta:
        pass

    def getActiveTime(self) -> timedelta:
        pass

    def getActiveTimeMillis(self) -> int:
        pass

    def getBorrowedCount(self) -> int:
        pass

    def getCreateInstant(self) -> datetime:
        pass

    def getCreateTime(self) -> int:
        pass

    def getIdleDuration(self) -> timedelta:
        pass

    def getIdleTime(self) -> timedelta:
        pass

    def getIdleTimeMillis(self) -> int:
        pass

    def getLastBorrowInstant(self) -> datetime:
        pass

    def getLastBorrowTime(self) -> int:
        pass

    def getLastReturnInstant(self) -> datetime:
        pass

    def getLastReturnTime(self) -> int:
        pass

    def getLastUsedInstant(self) -> datetime:
        pass

    def getLastUsedTime(self) -> int:
        pass

    def getObject(self) -> Any:
        pass

    def getState(self) -> "PooledObjectState":
        pass

    def hashCode(self) -> int:
        pass

    def invalidate(self) -> None:
        pass

    def markAbandoned(self) -> None:
        pass

    def markReturning(self) -> None:
        pass

    def printStackTrace(self, writer: TextIOWrapper) -> None:
        pass

    def setLogAbandoned(self, logAbandoned: bool) -> None:
        pass

    def setRequireFullStackTrace(self, requireFullStackTrace: bool) -> None:
        pass

    def startEvictionTest(self) -> bool:
        pass

    def toString(self) -> str:
        pass

    def use(self) -> None:
        pass

    # Class Methods End
