from __future__ import annotations

# Imports Begin
from datetime import timedelta
import io
from io import StringIO
from typing import Union
from typing import TextIO

# Imports End


class AbandonedConfig:

    # Class Fields Begin
    __DEFAULT_REMOVE_ABANDONED_TIMEOUT_DURATION: timedelta = None
    __removeAbandonedOnBorrow: bool = None
    __removeAbandonedOnMaintenance: bool = None
    __removeAbandonedTimeoutDuration: timedelta = None
    __logAbandoned: bool = None
    __requireFullStackTrace: bool = None
    __logWriter: io.TextIOWrapper = None
    __useUsageTracking: bool = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def copy(abandonedConfig: "AbandonedConfig") -> "AbandonedConfig":
        pass

    def __init__(self, constructorId: int, abandonedConfig: "AbandonedConfig") -> None:
        pass

    def getLogAbandoned(self) -> bool:
        pass

    def getLogWriter(self) -> StringIO:
        pass

    def getRemoveAbandonedOnBorrow(self) -> bool:
        pass

    def getRemoveAbandonedOnMaintenance(self) -> bool:
        pass

    def getRemoveAbandonedTimeout(self) -> int:
        pass

    def getRemoveAbandonedTimeoutDuration(self) -> timedelta:
        pass

    def getRequireFullStackTrace(self) -> bool:
        pass

    def getUseUsageTracking(self) -> bool:
        pass

    def setLogAbandoned(self, logAbandoned: bool) -> None:
        pass

    def setLogWriter(self, logWriter: TextIO) -> None:
        pass

    def setRemoveAbandonedOnBorrow(self, removeAbandonedOnBorrow: bool) -> None:
        pass

    def setRemoveAbandonedOnMaintenance(
        self, removeAbandonedOnMaintenance: bool
    ) -> None:
        pass

    def setRemoveAbandonedTimeout0(self, removeAbandonedTimeout: timedelta) -> None:
        pass

    def setRemoveAbandonedTimeout1(self, removeAbandonedTimeoutSeconds: int) -> None:
        pass

    def setRequireFullStackTrace(self, requireFullStackTrace: bool) -> None:
        pass

    def setUseUsageTracking(self, useUsageTracking: bool) -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
