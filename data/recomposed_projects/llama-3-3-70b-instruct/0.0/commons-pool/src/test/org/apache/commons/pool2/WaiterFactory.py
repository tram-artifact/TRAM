from __future__ import annotations

# Imports Begin
import unittest
import pytest
from typing import TypeVar, Dict
from typing import TypeVar, Any
import time
from typing import Iterator, TypeVar

# Imports End


class WaiterFactory:

    # Class Fields Begin
    __activateLatency: int = None
    __destroyLatency: int = None
    __makeLatency: int = None
    __passivateLatency: int = None
    __validateLatency: int = None
    __waiterLatency: int = None
    __passivateInvalidationProbability: float = None
    __activeCount: int = None
    __activeCounts: Dict[TypeVar("K"), int] = None
    __maxActive: int = None
    __maxActivePerKey: int = None
    # Class Fields End

    # Class Methods Begin
    def __init__(
        self,
        activateLatency: int,
        destroyLatency: int,
        makeLatency: int,
        passivateLatency: int,
        validateLatency: int,
        waiterLatency: int,
        maxActive: int,
        maxActivePerKey: int,
        passivateInvalidationProbability: float,
    ) -> None:
        pass

    @staticmethod
    def WaiterFactory1(
        activateLatency: int,
        destroyLatency: int,
        makeLatency: int,
        passivateLatency: int,
        validateLatency: int,
        waiterLatency: int,
        maxActive: int,
    ) -> "WaiterFactory":
        pass

    @staticmethod
    def WaiterFactory2(
        activateLatency: int,
        destroyLatency: int,
        makeLatency: int,
        passivateLatency: int,
        validateLatency: int,
        waiterLatency: int,
    ) -> "WaiterFactory":
        pass

    def activateObject0(self, key: Any, obj: "PooledObject") -> None:
        pass

    def activateObject1(self, obj: "PooledObject") -> None:
        pass

    def destroyObject0(self, key: Any, obj: "PooledObject") -> None:
        pass

    def destroyObject1(self, obj: "PooledObject") -> None:
        pass

    def _doWait(self, latency: int) -> None:
        pass

    def getMaxActive(self) -> int:
        pass

    def passivateObject0(self, key: Any, obj: "PooledObject") -> None:
        pass

    def passivateObject1(self, obj: "PooledObject") -> None:
        pass

    def reset(self) -> None:
        pass

    def validateObject0(self, key: Any, obj: "PooledObject") -> bool:
        pass

    def validateObject1(self, obj: "PooledObject") -> bool:
        pass

    # Class Methods End
