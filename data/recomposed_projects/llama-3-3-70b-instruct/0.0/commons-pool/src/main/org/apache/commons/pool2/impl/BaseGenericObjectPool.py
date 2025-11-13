from __future__ import annotations

# Imports Begin
from abc import ABC
from datetime import timedelta
import threading
from typing import TypeVar, Callable, Generic
from threading import Lock
from functools import partial
from typing import Dict, TypeVar
from typing import List, TypeVar
from datetime import datetime
import ctypes
from typing import Optional
from typing import Union
import traceback
from io import StringIO
import traceback
from typing import TypeVar, Protocol

T = TypeVar("T")
from typing import TypeVar, Generic
from typing import TypeVar, Any
import importlib
import types
from typing import Type, TypeVar, Any
import importlib.machinery
from typing import List, Any
import builtins
import functools
import sys
import io
from collections import deque
from typing import TypeVar, Generic
from typing import Iterator, TypeVar, Generic
from collections import deque
from typing import Deque, TypeVar, Generic
from typing import Any
from typing import List
import threading
from src.main.org.apache.commons.pool2.BaseObject import BaseObject

# Imports End


class BaseGenericObjectPool(BaseObject, ABC):

    # Class Fields Begin
    MEAN_TIMING_STATS_CACHE_SIZE: int = None
    __EVICTION_POLICY_TYPE_NAME: str = None
    __DEFAULT_REMOVE_ABANDONED_TIMEOUT: timedelta = None
    __maxTotal: int = None
    __blockWhenExhausted: bool = None
    __maxWaitDuration: timedelta = None
    __lifo: bool = None
    __testOnCreate: bool = None
    __testOnBorrow: bool = None
    __testOnReturn: bool = None
    __testWhileIdle: bool = None
    __durationBetweenEvictionRuns: timedelta = None
    __numTestsPerEvictionRun: int = None
    __minEvictableIdleDuration: timedelta = None
    __softMinEvictableIdleDuration: timedelta = None
    __evictionPolicy: Callable[[Generic], None] = None
    __evictorShutdownTimeoutDuration: timedelta = None
    closeLock: object = None
    closed: threading.Event = None
    evictionLock: object = None
    __evictor: "Evictor" = None
    evictionIterator: "EvictionIterator" = None
    __borrowedCount: int = None
    __returnedCount: int = None
    createdCount: int = None
    destroyedCount: int = None
    destroyedByEvictorCount: threading.Lock() and int = None
    destroyedByBorrowValidationCount: threading.Lock() and int = None
    __activeTimes: "StatsStore" = None
    __idleTimes: "StatsStore" = None
    __waitTimes: "StatsStore" = None
    __maxBorrowWaitDuration: object = None
    __swallowedExceptionListener: "SwallowedExceptionListener" = None
    __messageStatistics: threading.Event = None
    _abandonedConfig: "AbandonedConfig" = None
    # Class Fields End

    # Class Methods Begin
    def assertOpen(self) -> None:
        pass

    def close(self) -> None:
        pass

    def createRemoveList(
        self,
        abandonedConfig: "AbandonedConfig",
        allObjects: Dict[IdentityWrapper, PooledObject],
    ) -> List[PooledObject]:
        pass

    def ensureMinIdle(self) -> None:
        pass

    def evict(self) -> None:
        pass

    def getBlockWhenExhausted(self) -> bool:
        pass

    def getBorrowedCount(self) -> ctypes.c_long:
        pass

    def getCreatedCount(self) -> ctypes.c_long:
        pass

    def getDestroyedByBorrowValidationCount(self) -> int:
        pass

    def getDestroyedByEvictorCount(self) -> ctypes.c_long:
        pass

    def getDestroyedCount(self) -> ctypes.c_long:
        pass

    def getEvictionPolicy(self) -> Callable[[Generic], None]:
        pass

    def getEvictionPolicyClassName(self) -> str:
        pass

    def getEvictorShutdownTimeout(self) -> timedelta:
        pass

    def getEvictorShutdownTimeoutDuration(self) -> timedelta:
        pass

    def getEvictorShutdownTimeoutMillis(self) -> int:
        pass

    def getLifo(self) -> bool:
        pass

    def getLogAbandoned(self) -> bool:
        pass

    def getMaxBorrowWaitTimeMillis(self) -> int:
        pass

    def getMaxTotal(self) -> int:
        pass

    def getMaxWaitDuration(self) -> timedelta:
        pass

    def getMaxWaitMillis(self) -> int:
        pass

    def getMeanActiveTimeMillis(self) -> int:
        pass

    def getMeanBorrowWaitTimeMillis(self) -> int:
        pass

    def getMeanIdleTimeMillis(self) -> int:
        pass

    def getMessageStatistics(self) -> bool:
        pass

    def getMinEvictableIdleDuration(self) -> timedelta:
        pass

    def getMinEvictableIdleTime(self) -> timedelta:
        pass

    def getMinEvictableIdleTimeMillis(self) -> int:
        pass

    def getNumIdle(self) -> int:
        pass

    def getNumTestsPerEvictionRun(self) -> int:
        pass

    def getRemoveAbandonedOnBorrow(self) -> bool:
        pass

    def getRemoveAbandonedOnMaintenance(self) -> bool:
        pass

    def getRemoveAbandonedTimeout(self) -> int:
        pass

    def getRemoveAbandonedTimeoutDuration(self) -> timedelta:
        pass

    def getReturnedCount(self) -> ctypes.c_long:
        pass

    def getSoftMinEvictableIdleDuration(self) -> timedelta:
        pass

    def getSoftMinEvictableIdleTime(self) -> timedelta:
        pass

    def getSoftMinEvictableIdleTimeMillis(self) -> int:
        pass

    def __getStackTrace(self, e: "Exception") -> str:
        pass

    def getSwallowedExceptionListener(self) -> "SwallowedExceptionListener":
        pass

    def getTestOnBorrow(self) -> bool:
        pass

    def getTestOnCreate(self) -> bool:
        pass

    def getTestOnReturn(self) -> bool:
        pass

    def getTestWhileIdle(self) -> bool:
        pass

    def getDurationBetweenEvictionRuns(self) -> timedelta:
        pass

    def getTimeBetweenEvictionRuns(self) -> timedelta:
        pass

    def getTimeBetweenEvictionRunsMillis(self) -> int:
        pass

    def isAbandonedConfig(self) -> bool:
        pass

    def isClosed(self) -> bool:
        pass

    def _markReturningState(self, pooledObject: "PooledObject") -> None:
        pass

    def setAbandonedConfig(self, abandonedConfig: "AbandonedConfig") -> None:
        pass

    def setBlockWhenExhausted(self, blockWhenExhausted: bool) -> None:
        pass

    def setEvictionPolicy0(self, evictionPolicy: Protocol) -> None:
        pass

    def __setEvictionPolicy1(
        self, className: str, classLoader: types.ModuleType
    ) -> None:
        pass

    def setEvictionPolicyClassName0(self, evictionPolicyClassName: str) -> None:
        pass

    def setEvictionPolicyClassName1(
        self, evictionPolicyClassName: str, classLoader: types.ModuleType
    ) -> None:
        pass

    def setEvictorShutdownTimeout(self, evictorShutdownTimeout: timedelta) -> None:
        pass

    def setEvictorShutdownTimeoutMillis(
        self, evictorShutdownTimeoutMillis: int
    ) -> None:
        pass

    def setLifo(self, lifo: bool) -> None:
        pass

    def setMaxTotal(self, maxTotal: int) -> None:
        pass

    def setMaxWait(self, maxWaitDuration: timedelta) -> None:
        pass

    def setMaxWaitMillis(self, maxWaitMillis: int) -> None:
        pass

    def setMessagesStatistics(self, messagesDetails: bool) -> None:
        pass

    def setMinEvictableIdle(self, minEvictableIdleTime: timedelta) -> None:
        pass

    def setMinEvictableIdleTime(self, minEvictableIdleTime: timedelta) -> None:
        pass

    def setMinEvictableIdleTimeMillis(self, minEvictableIdleTimeMillis: int) -> None:
        pass

    def setNumTestsPerEvictionRun(self, numTestsPerEvictionRun: int) -> None:
        pass

    def setSoftMinEvictableIdle(self, softMinEvictableIdleTime: timedelta) -> None:
        pass

    def setSoftMinEvictableIdleTime(self, softMinEvictableIdleTime: timedelta) -> None:
        pass

    def setSoftMinEvictableIdleTimeMillis(
        self, softMinEvictableIdleTimeMillis: int
    ) -> None:
        pass

    def setSwallowedExceptionListener(
        self, swallowedExceptionListener: "SwallowedExceptionListener"
    ) -> None:
        pass

    def setTestOnBorrow(self, testOnBorrow: bool) -> None:
        pass

    def setTestOnCreate(self, testOnCreate: bool) -> None:
        pass

    def setTestOnReturn(self, testOnReturn: bool) -> None:
        pass

    def setTestWhileIdle(self, testWhileIdle: bool) -> None:
        pass

    def swallowException(self, swallowException: BaseException) -> None:
        pass

    def _toStringAppendFields(self, builder: io.StringIO) -> None:
        pass

    def updateStatsBorrow(self, p: "PooledObject", waitDuration: timedelta) -> None:
        pass

    def updateStatsReturn(self, activeTime: timedelta) -> None:
        pass

    # Class Methods End


class EvictionIterator:

    # Class Fields Begin
    __idleObjects: deque = None
    __idleObjectIterator: Iterator["PooledObject[T]"] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, idleObjects: deque) -> None:
        pass

    def getIdleObjects(self) -> Deque["PooledObject[T]"]:
        pass

    def hasNext(self) -> bool:
        pass

    def next_(self) -> "PooledObject":
        pass

    def remove(self) -> None:
        pass

    # Class Methods End


class Evictor:

    # Class Fields Begin
    __scheduledFuture: Any = None
    # Class Fields End

    # Class Methods Begin
    def cancel(self) -> None:
        pass

    def setScheduledFuture(self, scheduledFuture: Any) -> None:
        pass

    # Class Methods End


class IdentityWrapper:

    # Class Fields Begin
    __instance: Any = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, instance: Any) -> None:
        pass

    def equals(self, other: object) -> bool:
        pass

    def getObject(self) -> Any:
        pass

    def hashCode(self) -> int:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End


class StatsStore:

    # Class Fields Begin
    __NULL: int = None
    __values: list[int] = None
    __size: int = None
    __index: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, size: int) -> None:
        pass

    def add0(self, value: timedelta) -> None:
        pass

    def add1(self, value: int) -> None:
        pass

    def getCurrentValues(self) -> List[threading.Lock]:
        pass

    def getMean(self) -> int:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End
