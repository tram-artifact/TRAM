from __future__ import annotations

# Imports Begin
from typing import TypeVar, Generic
from typing import TypeVar, Generic, Dict, Any
from typing import TypeVar, Dict, Any
from typing import Dict, TypeVar
from typing import List, Any
from typing import Iterator, TypeVar
from typing import TypeVar, Any
import threading
import sys
from queue import Queue
from queue import Queue
from threading import Lock
from typing import TypeVar, Protocol, Generic
import ctypes
from typing import Union
from typing import Any
import io
from typing import TypeAlias
from typing import Any, TypeVar
from typing import TypeVar, Generic
import threading

# Imports End


class PoolUtils:

    # Class Fields Begin
    __MSG_FACTOR_NEGATIVE: str = None
    __MSG_MIN_IDLE: str = None
    MSG_NULL_KEY: str = None
    __MSG_NULL_KEYED_POOL: str = None
    MSG_NULL_KEYS: str = None
    __MSG_NULL_POOL: str = None
    # Class Fields End

    # Class Methods Begin
    @staticmethod
    def checkMinIdle0(
        keyedPool: Generic[TypeVar("K"), TypeVar("V")],
        keys: list,
        minIdle: int,
        periodMillis: int,
    ) -> Dict[TypeVar("K"), "TimerTask"]:
        pass

    @staticmethod
    def checkMinIdle1(
        keyedPool: Generic[TypeVar("K"), TypeVar("V")],
        key: Any,
        minIdle: int,
        periodMillis: int,
    ) -> threading.Timer:
        pass

    @staticmethod
    def checkMinIdle2(
        pool: Generic[TypeVar("T")], minIdle: int, periodMillis: int
    ) -> threading.Timer:
        pass

    @staticmethod
    def checkRethrow(t: BaseException) -> None:
        pass

    @staticmethod
    def erodingPool0(
        keyedPool: Generic[TypeVar("K"), TypeVar("V")]
    ) -> Generic[TypeVar("K"), TypeVar("V")]:
        pass

    @staticmethod
    def erodingPool1(
        keyedPool: Generic[TypeVar("K"), TypeVar("V")], factor: float
    ) -> Generic[TypeVar("K"), TypeVar("V")]:
        pass

    @staticmethod
    def erodingPool2(
        keyedPool: Generic[TypeVar("K"), TypeVar("V")], factor: float, perKey: bool
    ) -> Generic[TypeVar("K"), TypeVar("V")]:
        pass

    @staticmethod
    def erodingPool3(pool: Generic[TypeVar("T")]) -> Generic[TypeVar("T")]:
        pass

    @staticmethod
    def erodingPool4(
        pool: Generic[TypeVar("T")], factor: float
    ) -> Generic[TypeVar("T")]:
        pass

    @staticmethod
    def __getMinIdleTimer() -> threading.Timer:
        pass

    @staticmethod
    def prefill0(
        keyedPool: Generic[TypeVar("K"), TypeVar("V")], keys: list, count: int
    ) -> None:
        pass

    @staticmethod
    def prefill1(
        keyedPool: Generic[TypeVar("K"), TypeVar("V")], key: Any, count: int
    ) -> None:
        pass

    @staticmethod
    def prefill2(pool: Generic[TypeVar("T")], count: int) -> None:
        pass

    @staticmethod
    def synchronizedKeyedPooledFactory(
        keyedFactory: Generic[TypeVar("K"), TypeVar("V")]
    ) -> Generic[TypeVar("K"), TypeVar("V")]:
        pass

    @staticmethod
    def synchronizedPool0(
        keyedPool: Generic[TypeVar("K"), TypeVar("V")]
    ) -> Dict[TypeVar("K"), TypeVar("V")]:
        pass

    @staticmethod
    def synchronizedPool1(pool: Generic[TypeVar("T")]) -> Generic[TypeVar("T")]:
        pass

    @staticmethod
    def synchronizedPooledFactory(factory: Protocol) -> Protocol:
        pass

    def __init__(self) -> None:
        pass

    # Class Methods End


class ErodingFactor:

    # Class Fields Begin
    __factor: float = None
    __nextShrinkMillis: ctypes.c_long = None
    __idleHighWaterMark: ctypes.c_int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, factor: float) -> None:
        pass

    def getNextShrink(self) -> int:
        pass

    def toString(self) -> str:
        pass

    def update(self, nowMillis: int, numIdle: int) -> None:
        pass

    # Class Methods End


class ErodingKeyedObjectPool:

    # Class Fields Begin
    __keyedPool: Generic[TypeVar("K"), TypeVar("V")] = None
    __erodingFactor: "ErodingFactor" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        keyedPool: Generic[TypeVar("K"), TypeVar("V")],
        erodingFactor: "ErodingFactor",
    ) -> None:
        pass

    @staticmethod
    def ErodingKeyedObjectPool0(
        keyedPool: "KeyedObjectPool", factor: float
    ) -> "ErodingKeyedObjectPool":
        pass

    def addObject(self, key: Any) -> None:
        pass

    def borrowObject(self, key: Any) -> Any:
        pass

    def clear0(self) -> None:
        pass

    def clear1(self, key: Any) -> None:
        pass

    def close(self) -> None:
        pass

    def _getErodingFactor(self, key: Any) -> "ErodingFactor":
        pass

    def _getKeyedPool(self) -> Generic[TypeVar("K"), TypeVar("V")]:
        pass

    def getNumActive0(self) -> int:
        pass

    def getNumActive1(self, key: Any) -> int:
        pass

    def getNumIdle0(self) -> int:
        pass

    def getNumIdle1(self, key: Any) -> int:
        pass

    def invalidateObject0(self, key: Any, obj: Any) -> None:
        pass

    def returnObject(self, key: Any, obj: Any) -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End


class ErodingObjectPool:

    # Class Fields Begin
    __pool: Generic[TypeVar("T")] = None
    __factor: "ErodingFactor" = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, pool: Generic[TypeVar("T")], factor: float) -> None:
        pass

    def addObject(self) -> None:
        pass

    def borrowObject(self) -> Any:
        pass

    def clear(self) -> None:
        pass

    def close(self) -> None:
        pass

    def getNumActive(self) -> int:
        pass

    def getNumIdle(self) -> int:
        pass

    def invalidateObject0(self, obj: Any) -> None:
        pass

    def returnObject(self, obj: Any) -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End


class ErodingPerKeyKeyedObjectPool:

    # Class Fields Begin
    __factor: float = None
    __factors: Dict[TypeVar("K"), "ErodingFactor"] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self, keyedPool: Generic[TypeVar("K"), TypeVar("V")], factor: float
    ) -> None:
        pass

    def _getErodingFactor(self, key: Any) -> "ErodingFactor":
        pass

    def toString(self) -> str:
        pass

    # Class Methods End


class KeyedObjectPoolMinIdleTimerTask:

    # Class Fields Begin
    __minIdle: int = None
    __key: Any = None
    __keyedPool: Generic[TypeVar("K"), TypeVar("V")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self, keyedPool: Generic[TypeVar("K"), TypeVar("V")], key: Any, minIdle: int
    ) -> None:
        pass

    def run(self) -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End


class ObjectPoolMinIdleTimerTask:

    # Class Fields Begin
    __minIdle: int = None
    __pool: Generic[TypeVar("T")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, pool: Generic[TypeVar("T")], minIdle: int) -> None:
        pass

    def run(self) -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End


class SynchronizedKeyedObjectPool:

    # Class Fields Begin
    __readWriteLock: object = None
    __keyedPool: Generic[TypeVar("K"), TypeVar("V")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, keyedPool: Generic[TypeVar("K"), TypeVar("V")]) -> None:
        pass

    def addObject(self, key: Any) -> None:
        pass

    def borrowObject(self, key: Any) -> Any:
        pass

    def clear0(self) -> None:
        pass

    def clear1(self, key: Any) -> None:
        pass

    def close(self) -> None:
        pass

    def getNumActive0(self) -> int:
        pass

    def getNumActive1(self, key: Any) -> int:
        pass

    def getNumIdle0(self) -> int:
        pass

    def getNumIdle1(self, key: Any) -> int:
        pass

    def invalidateObject0(self, key: Any, obj: Any) -> None:
        pass

    def returnObject(self, key: Any, obj: Any) -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End


class SynchronizedKeyedPooledObjectFactory:

    # Class Fields Begin
    __writeLock: object = None
    __keyedFactory: Generic[TypeVar("K"), TypeVar("V")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, keyedFactory: Generic[TypeVar("K"), TypeVar("V")]) -> None:
        pass

    def activateObject(self, key: Any, p: "PooledObject") -> None:
        pass

    def destroyObject0(self, key: Any, p: "PooledObject") -> None:
        pass

    def makeObject(self, key: Any) -> "PooledObject":
        pass

    def passivateObject(self, key: Any, p: "PooledObject") -> None:
        pass

    def toString(self) -> str:
        pass

    def validateObject(self, key: Any, p: "PooledObject") -> bool:
        pass

    # Class Methods End


class SynchronizedObjectPool:

    # Class Fields Begin
    __readWriteLock: object = None
    __pool: Generic[TypeVar("T")] = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, pool: Generic[TypeVar("T")]) -> None:
        pass

    def addObject(self) -> None:
        pass

    def borrowObject(self) -> Any:
        pass

    def clear(self) -> None:
        pass

    def close(self) -> None:
        pass

    def getNumActive(self) -> int:
        pass

    def getNumIdle(self) -> int:
        pass

    def invalidateObject0(self, obj: Any) -> None:
        pass

    def returnObject(self, obj: Any) -> None:
        pass

    def toString(self) -> str:
        pass

    # Class Methods End


class SynchronizedPooledObjectFactory:

    # Class Fields Begin
    __writeLock: object = None
    __factory: Protocol = None
    # Class Fields End

    # Class Methods Begin
    def __init__(self, factory: "PooledObjectFactory") -> None:
        pass

    def activateObject(self, p: "PooledObject") -> None:
        pass

    def destroyObject0(self, p: "PooledObject") -> None:
        pass

    def makeObject(self) -> "PooledObject":
        pass

    def passivateObject(self, p: "PooledObject") -> None:
        pass

    def toString(self) -> str:
        pass

    def validateObject(self, p: "PooledObject") -> bool:
        pass

    # Class Methods End


class TimerHolder:

    # Class Fields Begin
    MIN_IDLE_TIMER: threading.Timer = None
    # Class Fields End

    # Class Methods Begin
    # Class Methods End
