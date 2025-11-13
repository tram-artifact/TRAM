from __future__ import annotations

# Imports Begin
from typing import TypeVar, Any
from datetime import datetime
import threading
from datetime import datetime, timedelta
from datetime import timedelta
from io import TextIOWrapper
from typing import Any
import io

# Imports End


class DefaultPooledObject:

    # Class Fields Begin
    __object: Any = None
    __state: "PooledObjectState" = None
    __systemClock: datetime = None
    __createInstant: datetime = None
    __lastBorrowInstant: datetime = None
    __lastUseInstant: datetime = None
    __lastReturnInstant: datetime = None
    __logAbandoned: threading.Event = None
    __borrowedBy: "CallStack" = None
    __usedBy: "CallStack" = None
    __borrowedCount: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, object_: Any) -> None:
        pass

    def allocate(self) -> bool:
        pass

    def compareTo(self, other: "PooledObject") -> int:
        pass

    def deallocate(self) -> bool:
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

    def invalidate(self) -> None:
        pass

    def markAbandoned(self) -> None:
        pass

    def markReturning(self) -> None:
        pass

    def __now(self) -> datetime:
        pass

    def printStackTrace(self, writer: TextIOWrapper) -> None:
        pass

    def setLogAbandoned(self, logAbandoned: bool) -> None:
        pass

    def startEvictionTest(self) -> bool:
        pass

    def toString(self) -> str:
        pass

    def use(self) -> None:
        pass

    # Class Methods End
